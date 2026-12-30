#!/usr/bin/env python3
"""Ofertas de camiseta de tiendas con feed aprobado -> fichas que ya existen, por EAN o código de fabricante.

2026-12-29: la minería por título ponía cada tienda donde la reconocía y dejaba fuera ~900 ofertas cuyo
código es EXACTAMENTE el de una ficha nuestra (Futbol Factory 232, adidas ES 124, Foot-Store 107,
PlanetFoot 100, ForumSport 99...). Esto las cuelga con las reglas de attach() (attach_nocommission.py: un
código, una ficha, misma marca, mismo equipo, misma prenda), sin borrar nada y sin crear fichas. Va ANTES de
refresh_offers.py, que pone el precio, el envío, el stock y las tallas definitivos de la noche.

Fuera: camisetas con dorsal (comparten código con la lisa), precios que no cuadran con el resto de la
ficha (RATIO) y tallas de niño en ficha de adulto o al revés. Futbol Factory saca las tallas de
futbolfactory_feed.py. Futbol Emotion tiene su propio programa.

Entrenamiento y prepartido (2026-12-30): el código que no está en ninguna ficha CREA la suya (newcomers()), con
todas las tiendas que lo venden, y se apunta en offerMpns.json para que mañana ya se reconozca. Solo camisetas
con código de color, temporada escrita y marca que cuadre con la del equipo; lo dudoso se cuenta y se deja.
Reemplaza a attach_by_code.py (2026-12-26), que solo miraba adulto y equipaciones de partido.

Uso: python3 scripts/catalog-mining/attach_feeds.py [--apply] [-v] [--only "Tienda,Tienda"] [--sure "CÓDIGO,CÓDIGO"] [--test]
"""
import csv, json, os, re, statistics, sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor

import attach_nocommission as nc
import futbolfactory_feed as ff
from extract import JERSEY_RE, WOMEN_SIGNAL_RE, club_listing_for_national, is_other_sport, match_team, national_teams, team_re_all, type_re_all
from fix_adidas_gender import audience
from manual_exclusions import is_manually_excluded
from mine_futbolemotion_jerseys import BRANDS, SEASON_TOKEN, fld, slug_of, team_colors, team_keys, variant
from refresh import split_blocks
from refresh_offers import FEED_DIR, FEEDS, SIZE_COL, ff_sizes, num, size_of, tt_key, ued_key
from split_picks import explicit_season, season_end_year, seasons_equivalent
from update_gtins import GTIN_COL, strip_size

STORES = ["AdidasES", "AdidasPT", "AdidasCL", "AdidasMX", "AdidasCO", "ForumSport", "PlanetFoot", "FootStoreES", "FootStoreFR",
          "SportIsGoodES", "SportIsGoodFR", "BSTNIT", "BSTNUK", "Futbol Factory"]
SIZE_IN_CODE = {"PlanetFoot", "BSTNIT", "BSTNUK"}  # "KB5772S": la talla pegada al código, que así no coincidía con ninguna ficha (2026-12-30)
TYPES, TEAMS = type_re_all(), team_re_all()
BRANDS = {**BRANDS, "nike acg": "nike", "castore": "other"}  # Castore no está en el tipo Brand: la web lo lee del título
KIDS_TITLE = re.compile(r"ni[ñn][oa]s?\b|infantil|enfant|junior|crian|\bkid|adolesc|ragazz", re.I)
RATIO = 1.7  # más caro que esto respecto a la mediana de la ficha: estampada, versión jugador o lote
PRINTED = re.compile(r"\bN&N\b|dorsal|parche|flock|personali[sz]|floc?age|\bnom\b|\bname\b|\bnúmero\b", re.I)
# Lo que puede seguir a la temporada en Futbol Factory sin ser el nombre de un jugador.
TAIL_OK = re.compile(r"^(?:\s|authentic|match|pre-?match|stadium|training|tr|strike|academy|tiro|travel|portero|manga|larga|corta|pro|vapor|elite|ucl|mujer)*$", re.I)


# Mirados por foto (2026-12-30): la tienda dice "camiseta" y es una chaqueta (JV5322, JV5351), una sudadera
# (HM4280084) o una sin mangas que titula "manga larga" (78641610, 78641612).
NOT_SHIRT_CODES = {"JV5322", "JV5351", "HM4280084", "78641610", "78641612"}
# Entrenamiento/prepartido que no es la camiseta: otra prenda, otra línea o colección con licencia.
TRAIN = re.compile("|".join(TYPES[k].pattern for k in ("training", "prematch")), re.I)
PRE = re.compile(r"pr[eé]-?\s?match|pre-?partido|pr[eé]-?\s?jogo|avant-match|calentamiento|aquecimento|[eé]chauffement|warm", re.I)
LONG = re.compile(r"\bhaut\b|\btop\b|parte superior", re.I)  # adidas en Foot-Store FR: "Haut" es la de manga larga y "Maillot" la corta (en Nike no se cumple)
NOT_SHIRT = re.compile(r"pantal|\bshorts?\b|sudadera|chaqueta|casaco|cal[çc]as|\bfato\b|ch[aá]ndal|\bpants?\b|bottoms|hoodie|jacket|veste|surv[eê]t|medias|calcet|terrace|"
                       r"originals|\bicons?\b|\brug[b]?y\b|all blacks|\bset\b|\bkit\b|anthem|\bpolo\b|sweat|jogg|bermuda|calza|tirantes|sin manga|sleeveless|sans manches|tracksuit|"
                       r"\bcrew\b|chaleco|\bvest\b|conjunto|ensemble|avengers|wonder woman|\bretro\b|cultural story|algod[oó]n|cotton|\btravel\b", re.I)
COLORS = [("crema", "beige|crema|cream|cr[eè]me|[eé]cru|off.?white"), ("negro", "negr|black|noir|pret|nero"), ("blanco", "blanc|white|branc|bianc"), ("granate", "granate|bordeaux|burgund|maroon|vinho"), ("celeste", "celeste|light blue|sky|bleu ciel"),
          ("azul-oscuro", "navy|marin|azul oscuro"), ("azul", "azul|blue|bleu|\\bblu\\b"), ("rojo", "roj|\\bred\\b|rouge|vermelh|ross"), ("verde", "verde|green|\\bvert"), ("rosa", "rosa|pink|\\brose"),
          ("naranja", "naranj|orange|laranja"), ("amarillo", "amarill|yellow|jaune|amarel"), ("gris", "gris|gr[ea]y|cinz"), ("purpura", "p[uú]rpura|purple|violet|morad|rox"), ("marron", "marr[oó]n|brown|caf[eé]|castanh"),
          ("turquesa", "turques|turquois|teal|aqua")]


def color_of(names):
    """Color para el id: el primero que nombra cada tienda, por votos."""
    votes = Counter()
    for n in names:
        hits = [(m.start(), c) for c, p in COLORS if (m := re.search(p, n, re.I))]
        if hits:
            votes[min(hits)[1]] += 1
    return votes.most_common(1)[0][0] if votes else ""


def plain(name):
    """False si después de la temporada va un nombre ("... 2026/2027 Lookman")."""
    m = list(SEASON_TOKEN.finditer(name))
    return bool(m) and bool(TAIL_OK.match(re.sub(r"^\s*/?\s*", "", name[m[-1].end():])))


def clean(title):
    """'Maillot Liverpool Enfant 2026/27 - XL / 15-16 ans' -> sin la talla del final."""
    if m := re.match(r"adidas (.+?) \1", title):  # adidas CL/MX/CO repite el título, con la talla
        return m[1]
    head, sep, tail = title.rpartition(" - ")
    return head if sep and (size_of(tail) or re.search(r"\bans\b", tail)) else title


def feed_products(store):
    """{producto: [dict(ean, code, title, brand, image, price, ship, link, size)]} con stock hoy."""
    fname, fmt = FEEDS[store]
    path, out, ean_col = os.path.join(FEED_DIR, f"{fname}.csv"), defaultdict(list), GTIN_COL.get(fname, "")
    if not os.path.exists(path):
        return {}
    if store == "Futbol Factory":
        snap = ff.load()
        for r in ff.rows():
            for s in ff_sizes(r["productURL"], snap) or ():
                if plain(r["name"]):
                    out[r["sku"]].append(dict(ean="", code=r["MPN"], title=r["name"].strip(), brand=r["brand"], image=r["imageURL"], price=ff.price_of(r), color=r["color"], who=None, other=False,
                                              ship=ff.shipping(ff.price_of(r)), link=r["productURL"], size=s))
        return out
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
        for r in csv.DictReader(f):
            g = lambda *ks: next((v.strip() for k in ks if (v := r.get(k)) and v.strip()), "")
            stock = g("in_stock", "stock_status", "availability").lower()
            if stock not in ("", "1", "yes", "true", "y", "in_stock", "in stock"):
                continue
            title, link = g("product_name", "title"), g("aw_deep_link")
            price = num(g("sale_price")) or num(g("search_price", "price"))
            size = size_of(g(SIZE_COL.get(fname, "Fashion:size"), "size"), title)
            if not price or not size or not link or PRINTED.search(title):
                continue
            code = g("merchant_product_id").split("-")[0].split("_")[0] if store.startswith("Adidas") else g("mpn")
            if store in SIZE_IN_CODE:
                code = strip_size(code.upper())
            m = re.search(r"([\d.]+)\s*[A-Z]{3}", g("shipping"))
            out[g("parent_product_id", "item_group_id", "link", "merchant_deep_link").split("?")[0] + "|" + code].append(
                dict(color=g("colour", "color"), who=audience(r) if "Fashion:suitable_for" in r else None, other=bool(TRAIN.search(title)) and is_other_sport(r), ean=g(ean_col), code=code, title=clean(title), brand=g("brand_name", "brand"), image=g("aw_image_url", "image_link"), price=price,
                     ship=(num(g("delivery_cost")) if fmt == "awin" else float(m[1]) if m else 0) or 0.0, link=link, size=size))
    return out


def useful(store, keys):
    """Solo lo que puede colgarse o crear ficha: los feeds enteros son ~600.000 productos en memoria."""
    return {k: rs for k, rs in feed_products(store).items()
            if any(nc.norm(r["code"]) in keys or r["link"] in keys or r["ean"] and "EAN" + r["ean"].lstrip("0") in keys for r in rs) or any(TRAIN.search(r["title"]) for r in rs)}


def ficha_index(blocks, mpn_of, gtin_of):
    by = defaultdict(set)
    for i, b in enumerate(blocks):
        for u in re.findall(r'url: "([^"]+)"', b):
            if mpn_of.get(u):
                by[nc.norm(mpn_of[u])].add(i)
            if gtin_of.get(u):
                by["EAN" + gtin_of[u].lstrip("0")].add(i)
        for c in nc.adidas_photo_codes(b):
            by.setdefault(c, set()).add(i)
    return by


def candidates(products, store, blocks, by, have):
    """{clave: item de attach()}, {clave: ficha} y cuántas se descartan por qué."""
    items, where, why = {}, {}, defaultdict(int)
    for n, rows in enumerate(products.values()):
        ids = {i for r in rows if r["ean"] for i in by.get("EAN" + r["ean"].lstrip("0"), ())} or \
              {i for r in rows if len(nc.norm(r["code"])) > 5 for i in by.get(nc.norm(r["code"]), ())}
        if not ids:
            continue
        rep = min(rows, key=lambda r: r["price"])
        if len(ids) > 1:
            why["código en varias fichas"] += 1
            continue
        i = next(iter(ids))
        b = blocks[i]
        keys = {r["link"] for r in rows} | {tt_key(r["link"]) or ued_key(r["link"]) for r in rows} - {""}
        if keys & have:
            continue
        if is_manually_excluded(rep["link"], rep["image"], *keys):
            why["excluida a mano"] += 1
            continue
        kids = fld(b, "ageGroup") == "kids"
        sizes = [r["size"] for r in rows if ("-" in r["size"]) == kids or kids and KIDS_TITLE.search(rep["title"])]  # Nike y Castore: niño en S/M/L
        cur = nc.STORES[store][1]
        others = [float(p) for p in re.findall(rf'price: ([\d.]+), shipping: [\d.]+, currency: "{cur}"', b)]
        season, said = fld(b, "season") or "", explicit_season(rep["title"])
        kit = next((k for k, p in TYPES.items() if p.search(rep["title"])), None)
        if said and season and said != season[:4] and not seasons_equivalent(said, season):
            why["el título dice otra temporada"] += 1
        elif {kit, fld(b, "typeKey")} <= nc.KIT_TYPES and kit != fld(b, "typeKey"):
            why["el título dice otra equipación"] += 1
        elif not match_team(rep["title"], TEAMS):
            why["el título no nombra al equipo"] += 1  # "Maillot Nike Academy Pro 24": la lisa, sin escudo, con el código de la del club
        elif not kids and KIDS_TITLE.search(rep["title"]):
            why["título de niño en ficha de adulto"] += 1
        elif not sizes:
            why["tallas de otro público"] += 1
        elif others and not 1 / 3 < rep["price"] / statistics.median(others) < RATIO:
            why["precio que no cuadra"] += 1
        else:
            k = f"FEED{n}"
            where[k] = i
            items[k] = dict(name=rep["title"], brand=rep["brand"], price=rep["price"], ship=rep["ship"], url=rep["link"], image=rep["image"],
                            sizes=list(dict.fromkeys(sizes)), inStock=True)
    return items, where, why


def full_code(code, brand):
    """El código dice también el color. ForumSport manda "II6829" (Nike) o "784789" (Puma): todos los colores del modelo."""
    n = {"adidas": r"[A-Z]{2}\d{4}", "nike": r"[A-Z0-9]{6}\d{3}", "puma": r"\d{8}"}.get(brand, r"[A-Z0-9]{8,}")
    return bool(re.fullmatch(n, code))


def newcomers(feeds, blocks, mpn_of, gtin_of, taken, colors, teams_known, sure=()):
    """([(bloque nuevo, {url: código})], motivos) para los códigos de entrenamiento/prepartido sin ficha.
    sure: códigos ya mirados por foto (--sure "A,B"): ni les falta el color ni son otra ficha."""
    codes = [{nc.norm(mpn_of[u]) for u in re.findall(r'url: "([^"]+)"', b) if mpn_of.get(u)} | nc.adidas_photo_codes(b) for b in blocks]
    known = {c for cs in codes for c in cs if len(c) > 5}
    eans = {gtin_of[u].lstrip("0") for b in blocks for u in re.findall(r'url: "([^"]+)"', b) if gtin_of.get(u)}
    groups, out, why = defaultdict(list), [], Counter()
    for store, products in feeds.items():
        for rows in products.values():
            if len(c := nc.norm(rows[0]["code"])) > 5:
                groups[c].append((store, rows))
    for c, group in sorted(groups.items()):
        titles = [rs[0]["title"] for _, rs in group]
        if not any(TRAIN.search(t) for t in titles) or not any(JERSEY_RE.search(t) for t in titles):
            continue
        brand = next((b for _, rs in group if (b := BRANDS.get(rs[0]["brand"].strip().lower()))), None)
        if c in known or any(r["ean"] and r["ean"].lstrip("0") in eans for _, rs in group for r in rs):
            continue
        season = next((s for t in titles if (s := explicit_season(t)) and (season_end_year(s) or 0) >= 2026), None)
        teams = {h[0] for t in titles if (h := match_team(t, TEAMS))}
        if not season and teams & national_teams() and any(re.search(r"\b26\b", t) for t in titles):
            season = "2026"
        if not season:
            continue  # temporada vieja o que ninguna tienda escribe
        team = next(iter(teams)) if len(teams) == 1 else None
        if c in NOT_SHIRT_CODES or any(NOT_SHIRT.search(t) for t in titles) or any(r["other"] for _, rs in group for r in rs):
            why["otra prenda o deporte"] += 1
        elif not team or team not in teams_known or team not in colors or any(club_listing_for_national(t, team, TEAMS) for t in titles):
            why["sin equipo claro"] += 1
        elif not brand or c not in sure and not full_code(c, brand):
            why["código sin color o marca desconocida"] += 1
        elif c not in sure and any(k.startswith(c) or c.startswith(k) for k in known):
            why["código parecido a otro que ya está"] += 1
        elif team not in national_teams() and "/" not in season:
            why["club con año suelto"] += 1
        else:
            typ = "prematch" if any(PRE.search(t) for t in titles) else "training"
            who = Counter(r["who"] for _, rs in group for r in rs if r["who"]).most_common(1)
            dashed = [("-" in r["size"]) for _, rs in group for r in rs]
            small = all(dashed) or all(KIDS_TITLE.search(t) for t in titles)
            age = "kids" if small else "women" if any(WOMEN_SIGNAL_RE.search(t) for t in titles) or who and who[0][0] == "women" else None
            peers = [i for i, b in enumerate(blocks) if fld(b, "teamKey") == team and fld(b, "typeKey") != "retro" and seasons_equivalent(fld(b, "season") or "", season)]
            brands = {fld(blocks[i], "brand") for i in peers} - {None, "other"}
            if not small and any(dashed) or (age != "kids" and any(KIDS_TITLE.search(t) for t in titles)):
                why["tallas o título de niño y adulto a la vez"] += 1
                continue
            if brands and brand not in brands:
                why["otra marca que la del equipo"] += 1
                continue
            if c not in sure and any(fld(blocks[i], "typeKey") == typ and fld(blocks[i], "ageGroup") == age and not codes[i] for i in peers):
                why["hay una ficha sin código que puede ser la misma"] += 1
                continue
            offers = {}
            mid = {cur: statistics.median(ps) for cur in {nc.STORES[s][1] for s, _ in group}
                   if (ps := [min(r["price"] for r in rs) for s, rs in group if nc.STORES[s][1] == cur])}
            for store, rows in group:
                rep, cur = min(rows, key=lambda r: r["price"]), nc.STORES[store][1]
                sizes = nc.jersey_sizes(list(dict.fromkeys(r["size"] for r in rows)))
                if not sizes or not rep["image"] or not 1 / RATIO < rep["price"] / mid[cur] < RATIO or is_manually_excluded(rep["link"], rep["image"]):
                    continue
                if store not in offers or rep["price"] < offers[store][0]:
                    offers[store] = (rep["price"], rep["link"], nc.offer_line(store, cur, rep["price"], rep["ship"], rep["link"], rep["title"], sizes, rep["image"]))
            if not offers:
                why["sin foto o sin tallas"] += 1
                continue
            kit = next((k for k in ("away", "third") if any(TYPES[k].search(t) for t in titles)), "")
            sleeve = "manga-larga" if any(variant(t)[1] == "long" or brand == "adidas" and LONG.search(t) for t in titles) else ""
            color = color_of([rs[0]["color"] or rs[0]["title"] for _, rs in group])
            slug = season.replace("/", "")
            tries = ["-".join(filter(None, (team, typ, *x, slug, age))) for x in ((sleeve,), (kit, sleeve), (color, sleeve), (color, sleeve, c.lower()))]
            pid = next(p for p in tries if p not in taken)
            taken.add(pid)
            c1, c2 = colors[team]
            out.append((f'  {{\n    id: "{pid}",\n    teamKey: "{team}",\n    season: "{season}",\n    typeKey: "{typ}",\n    colorHex: "{c1}",\n    colorHexSecondary: "{c2}",\n'
                        f'    jerseyPattern: "solid",\n' + (f'    ageGroup: "{age}",\n' if age else "") + f'    brand: "{brand}",\n    offers: [\n'
                        + "".join(line for _, _, line in offers.values()) + "    ],\n  },\n", {u: group[0][1][0]["code"].upper() for _, u, _ in offers.values()}))
    return out, why


def main(argv):
    src = open(nc.PRODUCTS_TS, encoding="utf-8").read()
    start = src
    mpn_of, gtin_of = nc.load_json(nc.MPNS, {}), nc.load_json(nc.MPNS.replace("offerMpns", "offerGtins"), {})
    only = argv[argv.index("--only") + 1].split(",") if "--only" in argv else STORES
    sure = argv[argv.index("--sure") + 1].split(",") if "--sure" in argv else ()
    links = set(re.findall(r'url: "([^"]+)"', src))
    with ProcessPoolExecutor(4) as ex:
        feeds = dict(zip(only, ex.map(useful, only, [set(ficha_index(split_blocks(src)[1], mpn_of, gtin_of)) | links] * len(only))))
    # update_gtins.py no lee Futbol Factory: sus ofertas quedaban sin código y su ficha parecía "sin código".
    codes = {r["link"]: r["code"].upper() for r in (r for ps in feeds.values() for rs in ps.values() for r in rs)
             if r["link"] in links and not mpn_of.get(r["link"]) and len(nc.norm(r["code"])) > 5}
    mpn_of |= codes
    by = ficha_index(split_blocks(src)[1], mpn_of, gtin_of)
    print("attach_feeds ofertas que ya estaban y ahora tienen código:", len(codes))
    for store in only:
        _, blocks, _ = split_blocks(src)
        cur = re.search(rf'store: "{re.escape(store)}", price: [\d.]+, shipping: [\d.]+, currency: "(\w+)"', src)
        nc.STORES[store] = (None, cur[1] if cur else "EUR", None)
        urls = re.findall(rf'store: "{re.escape(store)}".*?url: "([^"]+)"', src)
        have = set(urls) | {tt_key(u) or ued_key(u) for u in urls} - {""}
        items, where, why = candidates(feeds[store], store, blocks, by, have)
        src, stats = nc.attach(src, {}, {store: items}, "-v" in argv, where=where)
        print(f"attach_feeds {store}:", json.dumps({**{k.split(': ', 1)[1]: v for k, v in stats.items()}, **why}, ensure_ascii=False))
    head, blocks, tail = split_blocks(src)
    aliases = open(os.path.join(os.path.dirname(nc.PRODUCTS_TS), "productAliases.ts"), encoding="utf-8").read()
    taken = {fld(b, "id") for b in blocks} | set(re.findall(r'^  "([^"]+)":', aliases, re.M))
    fresh, why = newcomers(feeds, blocks, mpn_of, gtin_of, taken, team_colors(), team_keys(src), sure)
    print("attach_feeds fichas nuevas:", json.dumps({"creadas": len(fresh), **why}, ensure_ascii=False))
    if "-v" in argv:
        for b, _ in fresh:
            print(f"  NUEVA {fld(b, 'id'):50}", " | ".join(re.findall(r'title: "([^"]*)"', b)))
    src = head + "".join(blocks) + "".join(b for b, _ in fresh) + tail
    if "--apply" not in argv:
        return 0
    if fresh or codes:  # mismo formato que update_gtins.py
        mpn_of |= {u: c for _, urls in fresh for u, c in urls.items()}
        json.dump(dict(sorted(mpn_of.items())), open(nc.MPNS, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    if src == start:
        return 0
    ok, msg = nc.js_ok(src)
    if not ok:
        print(f"ERROR: products.ts quedaría roto, no se escribe: {msg}")
        return 1
    open(nc.PRODUCTS_TS + ".tmp", "w", encoding="utf-8").write(src)
    os.replace(nc.PRODUCTS_TS + ".tmp", nc.PRODUCTS_TS)
    print(f"products.ts escrito ({msg} fichas)")
    return 0


def _test():
    assert full_code("KB5772", "adidas") and full_code("78621420", "puma") and not full_code("II6829", "nike") and not full_code("784789", "puma")
    assert color_of(["Bleu / Rouge", "Azul", "Rojo"]) == "azul" and color_of(["Homme Beige"]) == "crema" and strip_size("KB5772S") == "KB5772" and strip_size("786214-22XL") == strip_size("786214-222XL") == "786214-22"
    assert PRE.search("Maillot Pré-Match Extérieur") and NOT_SHIRT.search("Pantalón de entrenamiento") and not NOT_SHIRT.search("Camiseta de entrenamiento Tiro")
    row = dict(ean="", code="KC0003", title="Camiseta de entrenamiento Arsenal 2026/27", brand="Adidas", image="img", price=55.0, ship=0.0, link="n1", size="M", color="Naranja", who=None, other=False)
    nc.STORES["ForumSport"] = (None, "EUR", None)
    run = lambda blocks, mpn, r=row: newcomers({"ForumSport": {"k": [r]}}, blocks, mpn, {}, {"arsenal-training-202627"}, {"arsenal": ("#fff", "#000")}, {"arsenal"})[0]
    (b, urls), = run([], {})
    assert 'id: "arsenal-training-naranja-202627"' in b and urls == {"n1": "KC0003"}, b
    assert not run([b], urls) and not run([], {}, {**row, "code": "II6829", "brand": "Nike"}) and not run([], {}, {**row, "title": "Pantalón de entrenamiento Arsenal 2026/27"})
    assert plain("Camiseta 2ª Ajax 2026/2027") and plain("Camiseta 1ª FC Barcelona 2026/2027 Match") and not plain("Camiseta 1ª Atlético de Madrid 2026/2027 Lookman")
    assert clean("adidas Camiseta Local Chile Camiseta Local Chile Hombre XS - Hombre Fútbol XS") == "Camiseta Local Chile"
    assert clean("Maillot Liverpool Enfant 2026/27 - XL / 15-16 ans") == "Maillot Liverpool Enfant 2026/27" and clean("Maillot PSG - Away") == "Maillot PSG - Away"
    src = ('x\nconst productsData = [\n  {\n    id: "a",\n    teamKey: "boca",\n    typeKey: "home",\n    brand: "adidas",\n    offers: [\n'
           '      { store: "X", price: 90, url: "u1", title: "t", inStock: false },\n    ],\n  },\n];\n')
    it = dict(inStock=True, sizes=["M"], price=80.0, ship=4.99, brand="Adidas", url="n1", image="img", name="Camiseta Boca Juniors 26/27")
    nc.STORES["ForumSport"] = (None, "EUR", None)
    out, st = nc.attach(src, {}, {"ForumSport": {"K": it}}, where={"K": 0})
    assert 'store: "ForumSport", price: 80.0, shipping: 4.99' in out and 'sizes: ["M"], imageUrl: "img" },' in out and 'store: "X"' in out, out
    again, st = nc.attach(out, {}, {"ForumSport": {"K": it}}, where={"K": 0})
    assert again == out and st == {"ForumSport: ya está en la ficha": 1}, st
    print("ok")


if __name__ == "__main__":
    sys.exit(_test() if "--test" in sys.argv else main(sys.argv[1:]))
