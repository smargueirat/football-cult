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
Reemplaza a attach_by_code.py (2026-12-26), que solo miraba adulto y equipaciones de partido.

Uso: python3 scripts/catalog-mining/attach_feeds.py [--apply] [-v] [--only "Tienda,Tienda"] [--test]
"""
import csv, json, os, re, statistics, sys
from collections import defaultdict

import attach_nocommission as nc
import futbolfactory_feed as ff
from extract import match_team, team_re_all, type_re_all
from manual_exclusions import is_manually_excluded
from mine_futbolemotion_jerseys import SEASON_TOKEN, fld
from refresh import split_blocks
from refresh_offers import FEED_DIR, FEEDS, SIZE_COL, ff_sizes, num, size_of, tt_key, ued_key
from split_picks import explicit_season, seasons_equivalent
from update_gtins import GTIN_COL

STORES = ["AdidasES", "AdidasPT", "AdidasCL", "AdidasMX", "AdidasCO", "ForumSport", "PlanetFoot", "FootStoreES", "FootStoreFR",
          "SportIsGoodES", "SportIsGoodFR", "BSTNIT", "BSTNUK", "Futbol Factory"]
TYPES, TEAMS = type_re_all(), team_re_all()
KIDS_TITLE = re.compile(r"ni[ñn][oa]s?\b|infantil|enfant|junior|crian|\bkid|adolesc|ragazz", re.I)
RATIO = 1.7  # más caro que esto respecto a la mediana de la ficha: estampada, versión jugador o lote
PRINTED = re.compile(r"\bN&N\b|dorsal|parche|flock|personali[sz]|floc?age|\bnom\b|\bname\b|\bnúmero\b", re.I)
# Lo que puede seguir a la temporada en Futbol Factory sin ser el nombre de un jugador.
TAIL_OK = re.compile(r"^(?:\s|authentic|match|pre-?match|stadium|training|tr|strike|academy|tiro|travel|portero|manga|larga|corta|pro|vapor|elite|ucl|mujer)*$", re.I)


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
                    out[r["sku"]].append(dict(ean="", code=r["MPN"], title=r["name"].strip(), brand=r["brand"], image=r["imageURL"], price=ff.price_of(r),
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
            m = re.search(r"([\d.]+)\s*[A-Z]{3}", g("shipping"))
            out[g("parent_product_id", "item_group_id", "link", "merchant_deep_link").split("?")[0] + "|" + code].append(
                dict(ean=g(ean_col), code=code, title=clean(title), brand=g("brand_name", "brand"), image=g("aw_image_url", "image_link"), price=price,
                     ship=(num(g("delivery_cost")) if fmt == "awin" else float(m[1]) if m else 0) or 0.0, link=link, size=size))
    return out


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
        sizes = [r["size"] for r in rows if ("-" in r["size"]) == kids]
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


def main(argv):
    src = open(nc.PRODUCTS_TS, encoding="utf-8").read()
    start = src
    mpn_of, gtin_of = nc.load_json(nc.MPNS, {}), nc.load_json(nc.MPNS.replace("offerMpns", "offerGtins"), {})
    only = argv[argv.index("--only") + 1].split(",") if "--only" in argv else STORES
    by = ficha_index(split_blocks(src)[1], mpn_of, gtin_of)
    for store in only:
        _, blocks, _ = split_blocks(src)
        cur = re.search(rf'store: "{re.escape(store)}", price: [\d.]+, shipping: [\d.]+, currency: "(\w+)"', src)
        nc.STORES[store] = (None, cur[1] if cur else "EUR", None)
        urls = re.findall(rf'store: "{re.escape(store)}".*?url: "([^"]+)"', src)
        have = set(urls) | {tt_key(u) or ued_key(u) for u in urls} - {""}
        items, where, why = candidates(feed_products(store), store, blocks, by, have)
        src, stats = nc.attach(src, {}, {store: items}, "-v" in argv, where=where)
        print(f"attach_feeds {store}:", json.dumps({**{k.split(': ', 1)[1]: v for k, v in stats.items()}, **why}, ensure_ascii=False))
    if "--apply" not in argv or src == start:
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
