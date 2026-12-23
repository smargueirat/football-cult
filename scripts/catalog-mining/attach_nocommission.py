#!/usr/bin/env python3
"""Ofertas de tiendas SIN comisión -> fichas de camiseta que ya existen (products.ts).

Decisión del dueño (2026-12-15): tiendas grandes que no nos pagan se muestran
SIEMPRE, solo para comparar, marcadas "sin comisión" en la web (ver
isNoCommissionStore en src/lib/commissionRates.ts).

Reglas:
  - Cada noche se borran TODAS las ofertas de estas tiendas y se vuelven a
    poner desde su snapshot (futbolmania_feed.py y compañía). Así el precio,
    las tallas y las retiradas se actualizan sin un segundo refresco.
  - Snapshot que falta o con más de MAX_DAYS días -> esa tienda no pone
    ofertas (caducan por edad; un bloqueo nunca se lee como "agotado").
  - Solo se cuelgan de una ficha existente, por código de fabricante
    (offerMpns.json) que apunte a UNA sola ficha, con la misma marca, y si la
    ficha tiene otra oferta en stock: nunca crean fichas ni quedan solas.
  - Tienda River y Boca Shop venden un solo club: si el código no está, la
    ficha sale del título (titular 26/27, mujer, niños...), ver club_kit().
  - Sin foto de la tienda (sus fotos tienen derechos): la ficha usa la de
    las tiendas con feed aprobado.

Botas y guantes (2026-12-16): con --gear cuelga Futbolmania y Unisport de
boots.ts y gloves.ts, con la foto de la propia ficha (ver attach_gear).

Uso: python3 scripts/catalog-mining/attach_nocommission.py [--gear] [--apply] [-v] [--test]
"""
import datetime, json, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from extract import match_team, team_re_all
from mine_futbolemotion_jerseys import variant
from refresh import split_blocks
from refresh_offers import PRODUCTS_TS, js_ok, load_json
from vtex_ar_feed import adidas_photo_codes

MPNS = os.path.join(HERE, "..", "..", "src", "data", "offerMpns.json")
FEEDS = os.path.expanduser("~/fc-data/feeds")
MAX_DAYS = 3
SIZE_MAP = {"2XL": "XXL", "XXXL": "3XL", "XXXXL": "4XL"}
TEAMS = team_re_all()
ADULT = {"XS", "S", "M", "L", "XL", "XXL", "3XL", "4XL"}


def futbolmania_shipping(price):
    # futbolmania.zendesk.com, art. 4.1/4.2 (leído 2026-12-15): 5,99 EUR a la
    # península, gratis desde 100 EUR. Solo envía con coste medido a España.
    return 0.0 if price >= 100 else 5.99


def unisport_shipping(price):
    # unisportstore.es, ficha de producto (leído 2026-12-16): "El envío
    # estándar cuesta 4,99 EUR y es gratuito para pedidos superiores a 69 EUR".
    return 0.0 if price > 69 else 4.99


def newsport_shipping(price):
    # newsport.com.ar/preguntas-frecuentes (leído 2026-12-21): gratis en compras
    # mayores a $149.000; si no, $10.900 al resto del país ($9.900 CABA/Córdoba,
    # Tierra del Fuego $12.000 siempre). Se toma la tarifa general.
    return 0.0 if price > 149000 else 10900.0


# tienda -> (snapshot, moneda, envío(precio))
STORES = {
    "Futbolmania": ("FUTBOLMANIA.json", "EUR", futbolmania_shipping),
    "Unisport": ("UNISPORT.json", "EUR", unisport_shipping),  # unisport_feed.py
    "Newsport": ("NEWSPORT_AR.json", "ARS", newsport_shipping),  # vtex_ar_feed.py
    # River y Boca no publican el coste (2026-12-21): 0 y la web dice "a
    # calcular en la tienda" (SHIPPING_KNOWN_FOR vacío en offerMoney.ts).
    "Tienda River": ("TIENDARIVER_AR.json", "ARS", lambda p: 0.0),
    "Boca Shop": ("BOCASHOP_AR.json", "ARS", lambda p: 0.0),
}


def jersey_sizes(sizes):
    """Solo tallas de camiseta que la web entiende (adulto o niño 'N-M')."""
    out = []
    for s in sizes:
        s = SIZE_MAP.get(s.upper().strip(), s.upper().strip())
        m = re.match(r"^(\d{1,2})\s*[-/]\s*(\d{1,2})(?:\s*(?:A(?:(?:Ñ|N)OS)?|Y))?$", s)
        if s in ADULT:
            out.append(s)
        elif m:
            out.append(f"{m.group(1)}-{m.group(2)}")
    return out


def load_snapshot(fname, today):
    d = load_json(os.path.join(FEEDS, fname), None)
    if not d:
        return None, "falta el snapshot"
    age = (today - datetime.date.fromisoformat(d["fetched_at"])).days
    if age > MAX_DAYS:
        return None, f"snapshot de hace {age} días"
    return d["items"], None


def clean_title(name, code):
    return re.sub(rf"\s+{re.escape(code)}\s*$", "", name, flags=re.I).strip()


def brand_key(s):
    return re.sub(r"[^a-z]", "", (s or "").lower())


def fld(block, key):
    m = re.search(rf'\n    {key}: "([^"]*)"', block)
    return m.group(1) if m else None


# Ficha de equipación (home/away/...) y la tienda dice otra prenda: el código
# llegó a esa ficha por una oferta mal archivada (Barça "entrenamiento Strike"
# en la segunda, 2026-12-15) -- no sumar otra encima.
OTHER_GARMENT = re.compile(r"entrenamiento|training|pre-?match|prepartido|warm|calentamiento|\bpark\b|strike|academy", re.I)
KIT_TYPES = {"home", "away", "third", "fourth"}


CLUB_STORES = {"Tienda River": "riverplate", "Boca Shop": "boca"}
# Lo que venden esas tiendas y no es la camiseta de partido del club.
NOT_KIT = re.compile(r"b[aá]squet|entrenamiento|pre-? ?partido|precalentamiento|estampa|remera|musculosa|sin mangas|\bcorta\b|\bcrop\b|"
                     r"winterized|buzo|stadium|aniversario|termo|short|\btiro\b", re.I)


def club_kit(name):
    """'Camiseta Titular River Plate 26/27 Niños' -> ('home', '2026/27', 'kids'); None si no es una equipación clara."""
    if NOT_KIT.search(name):
        return None
    y = re.search(r"\b(\d\d)/(\d\d)\b", name)
    kit = ("goalkeeper" if re.search(r"arquero", name, re.I) else "third" if re.search(r"\btercera?\b", name, re.I)
           else "home" if re.search(r"\btitular\b", name, re.I) else "away" if re.search(r"\balternativa\b", name, re.I) else None)
    if not y or not kit or int(y[2]) != int(y[1]) + 1:
        return None
    age = "kids" if re.search(r"\bni[ñn]os?\b|\bjunior\b", name, re.I) else "women" if re.search(r"\bmujer\b", name, re.I) else "men"
    return kit, f"20{y[1]}/{y[2]}", age


def block_kit(b):
    """Equipación de una ficha; las retro la llevan al final del id ("...-202425-home")."""
    t = fld(b, "typeKey")
    return re.sub(r"-mens$", "", fld(b, "id") or "").split("-")[-1] if t == "retro" else t


def offer_line(store, cur, price, ship, url, title, sizes):
    esc = lambda s: s.replace("\\", "\\\\").replace('"', '\\"')
    return (f'      {{ store: "{store}", price: {price}, shipping: {ship}, currency: "{cur}", url: "{esc(url)}", '
            f'title: "{esc(title)}", inStock: true, sizes: [{", ".join(chr(34) + s + chr(34) for s in sizes)}] }},\n')


def attach(src, mpn_of, snaps, verbose=False):
    head, blocks, tail = split_blocks(src)
    # 1) fuera todas las ofertas de estas tiendas
    pat = re.compile(r'^      \{ store: "(' + "|".join(map(re.escape, STORES)) + r')".*\n', re.M)
    blocks = [pat.sub("", b) for b in blocks]
    # 2) código -> ficha (solo si apunta a una sola)
    url_ficha = {u: i for i, b in enumerate(blocks) for u in re.findall(r'url: "([^"]+)"', b)}
    fichas = defaultdict(set)
    for u, c in mpn_of.items():
        if u in url_ficha and c:
            fichas[c.strip().upper()].add(url_ficha[u])
    # Código de la foto de adidas: solo si el de los feeds no lo conoce (una foto
    # prestada entre fichas hermanas volvía ambiguos 25 códigos que estaban bien).
    photo = defaultdict(set)
    for i, b in enumerate(blocks):
        for c in adidas_photo_codes(b):
            photo[c].add(i)
    by_kit = defaultdict(set)
    for i, b in enumerate(blocks):
        if fld(b, "teamKey") in CLUB_STORES.values():
            by_kit[(fld(b, "teamKey"), block_kit(b), fld(b, "season"), fld(b, "ageGroup") or "men")].add(i)
    stats, add = defaultdict(int), defaultdict(dict)
    for store, items in snaps.items():
        _, cur, ship = STORES[store]
        for code, it in items.items():
            idx = fichas.get(code) or photo.get(code, set())
            if not idx and store in CLUB_STORES and (kit := club_kit(it["name"])):
                idx = by_kit.get((CLUB_STORES[store], *kit), set())
            if not idx:
                continue  # código de bota/guante/balón: no es de products.ts
            st = f"{store}: "
            if len(idx) != 1:
                stats[st + "código en varias fichas"] += 1
                continue
            i = next(iter(idx))
            b = blocks[i]
            sizes = jersey_sizes(it["sizes"])
            if not it["inStock"] or it["price"] <= 0:
                stats[st + "agotada"] += 1
                continue
            if not sizes:
                stats[st + "sin tallas reconocibles"] += 1
                continue
            if fld(b, "brand") not in (None, "other") and it["brand"] and brand_key(fld(b, "brand")) != brand_key(it["brand"]):
                stats[st + "otra marca"] += 1
                continue
            hit = match_team(it["name"], TEAMS)
            # Solo si nombra a OTRO equipo: el reconocedor no entiende "Atlético",
            # "Inter" o "Copenhague" a secas, y ahí el código ya basta.
            if hit and hit[0] != fld(b, "teamKey"):
                stats[st + "el título nombra a otro equipo"] += 1
                continue
            if fld(b, "typeKey") in KIT_TYPES and OTHER_GARMENT.search(it["name"]):
                stats[st + "otra prenda (entrenamiento/pre-match)"] += 1
                continue
            if re.match(r"(buzo|campera|short|pantal[oó]n)\b", it["name"], re.I):
                stats[st + "no es una camiseta"] += 1
                continue
            if "inStock: true" not in b:
                stats[st + "ficha sin otra oferta en stock"] += 1
                continue
            # Una oferta por tienda y variante (jugador/manga) en cada ficha: dos
            # códigos de la misma prenda (otra talla de niño, otro dorsal) se
            # quedan en la más barata. La web identifica las filas por tienda.
            k = (store, variant(it["name"]))
            prev = add[i].get(k)
            if prev:
                stats[st + "dudosa (misma tienda y variante en la ficha)"] += 1
                if prev[0] <= it["price"]:
                    continue
            else:
                stats[st + "añadidas"] += 1
            add[i][k] = (it["price"], offer_line(store, cur, it["price"], ship(it["price"]), it["url"],
                                                 clean_title(it["name"], code), sizes))
            if verbose:
                print(f"  + {fld(b, 'id'):40} {it['price']:>7} {it['name']}")
    for i, by_key in add.items():
        cut = blocks[i].rindex("    ],\n")
        blocks[i] = blocks[i][:cut] + "".join(line for _, line in by_key.values()) + blocks[i][cut:]
    return head + "".join(blocks) + tail, dict(stats)


# ---- Botas y guantes (2026-12-16): Futbolmania y Unisport. boots.ts y
# gloves.ts los reconstruyen refresh_boots.py / refresh_gear.py cada noche (sin
# estas ofertas), así que esto corre DESPUÉS de ellos (daily_refresh.sh).
GEAR_STORES = ["Futbolmania", "Unisport"]
SUP = {"¹´³": " 1/3", "²´³": " 2/3", "½": ".5"}


def boot_sizes(sizes):
    """'40 EU' -> '40', '40²´³ EU' -> '40 2/3', '42,5 EU' -> '42.5'. Solo tallas EU."""
    out = []
    for s in sizes:
        if re.search(r"\b(UK|US)\b", s, re.I):
            continue
        s = re.sub(r"\s*EU\s*$", "", s.strip(), flags=re.I).replace(",", ".")
        for k, v in SUP.items():
            s = s.replace(k, v)
        if re.fullmatch(r"\d{2}(\.5| 1/3| 2/3)?", s):
            out.append(s)
    return out


def glove_sizes(sizes):
    out = []
    for s in sizes:
        s = re.sub(r"^talla\s*", "", s.strip(), flags=re.I).replace(",", ".")
        if re.fullmatch(r"\d{1,2}(\.5)?", s):
            out.append(s)
    return out


GEAR = {"boots.ts": ("botas", boot_sizes), "gloves.ts": ("guantes", glove_sizes)}
def gear_offer(store, it, image, sizes):
    q, price = json.dumps, it["price"]
    pmax = f"        priceMax: {it['priceMax']},\n" if it.get("priceMax", price) > price else ""
    return (f'\n      {{\n        store: "{store}",\n        price: {price},\n{pmax}        shipping: {STORES[store][2](price)},\n'
            f'        currency: "EUR",\n        url: {q(it["url"])},\n        imageUrl: {q(image)},\n'
            f'        sizes: [{", ".join(q(x) for x in sizes)}],\n      }},')


# Gama del modelo. El mismo código con otra gama en el nombre (ficha "King
# Pro" de una tienda, "King Match" en otra) es un código mal cargado en uno
# de los dos feeds: no se cuelga. Unisport traduce "Pro" como "Profesional".
GAMAS = {"elite", "pro", "match", "club", "league", "academy", "play", "ultimate", "training"}


def gamas(t):
    return {"pro" if w == "profesional" else w for w in re.findall(r"[a-z]+", t.lower())} & GAMAS


def attach_gear(src, mpn_of, items, label, size_fn, store="Futbolmania", verbose=False):
    """Una oferta de la tienda por ficha, por código de fabricante. Foto: la
    de la propia ficha (tienda con feed aprobado), nunca la de la tienda."""
    src = re.sub(r'\n( +)\{\n\1  store: "' + re.escape(store) + r'",.*?\n\1\},', "", src, flags=re.S)
    starts = [m.start() for m in re.finditer(r'\n  \{\n    id: "', src)]
    spans = list(zip(starts, starts[1:] + [len(src)]))
    url_ficha = {u: i for i, (a, b) in enumerate(spans) for u in re.findall(r'url: "([^"]+)"', src[a:b])}
    fichas = defaultdict(set)
    for u, c in mpn_of.items():
        if u in url_ficha and c:
            fichas[c.strip().upper()].add(url_ficha[u])
    stats, best = defaultdict(int), {}
    st = f"{store} {label}: "
    for code, it in items.items():
        idx = fichas.get(code, set())
        if not idx:
            continue
        if len(idx) != 1:
            stats[st + "código en varias fichas"] += 1
            continue
        i = next(iter(idx))
        a, b = spans[i]
        blk = src[a:b]
        sizes = size_fn(it["sizes"])
        brand = re.search(r'\n    brand: "([^"]*)"', blk)
        model = re.search(r'\n    model: "([^"]*)"', blk)
        g1, g2 = gamas(model.group(1) if model else ""), gamas(it["name"])
        image = re.search(r'imageUrl: ("(?:[^"\\]|\\.)*")', blk)
        if not it["inStock"] or it["price"] <= 0:
            stats[st + "agotada"] += 1
        elif not sizes:
            stats[st + "sin tallas reconocibles"] += 1
        elif brand and it["brand"] and brand.group(1).lower() != "other" and brand_key(brand.group(1)) != brand_key(it["brand"]):
            stats[st + "otra marca"] += 1
        elif g1 and g2 and not g1 & g2:
            stats[st + "otra gama en el nombre"] += 1
        elif not image or image.group(1) == '""':
            stats[st + "ficha sin foto"] += 1
        elif i in best and best[i][0] <= it["price"]:
            stats[st + "dudosa (dos códigos en la ficha)"] += 1
        else:
            if i in best:
                stats[st + "dudosa (dos códigos en la ficha)"] += 1
            else:
                stats[st + "añadidas"] += 1
            best[i] = (it["price"], gear_offer(store, it, json.loads(image.group(1)), sizes))
            if verbose:
                print(f"  + {label} {re.search(r'id: \"([^\"]+)', blk).group(1):45} {it['price']:>7} {it['name']}")
    for i in sorted(best, reverse=True):
        a, b = spans[i]
        cut = src.index("\n    ],", src.index("    offers: [", a))
        assert cut < b
        src = src[:cut] + best[i][1] + src[cut:]
    return src, dict(stats)


def main(argv):
    today = datetime.date.today()
    snaps = {}
    for store, (fname, _, _) in STORES.items():
        items, why = load_snapshot(fname, today)
        if items is None:
            print(f"attach_nocommission: {store} sin ofertas hoy ({why})")
            items = {}
        snaps[store] = items
    src = open(PRODUCTS_TS, encoding="utf-8").read()
    out, stats = attach(src, load_json(MPNS, {}), snaps, "-v" in argv)
    print("attach_nocommission:", json.dumps(stats, ensure_ascii=False))
    if "--apply" not in argv or out == src:
        return 0
    ok, msg = js_ok(out)
    if not ok:
        print(f"ERROR: products.ts quedaría roto, no se escribe: {msg}")
        return 1
    open(PRODUCTS_TS + ".tmp", "w", encoding="utf-8").write(out)
    os.replace(PRODUCTS_TS + ".tmp", PRODUCTS_TS)
    print(f"products.ts escrito ({msg} fichas)")
    return 0


def main_gear(argv):
    snaps = {}
    for store in GEAR_STORES:
        snaps[store], why = load_snapshot(STORES[store][0], datetime.date.today())
        if snaps[store] is None:
            print(f"attach_nocommission --gear: {store} sin ofertas hoy ({why})")
            snaps[store] = {}
    mpn_of = load_json(MPNS, {})
    for fname, (label, size_fn) in GEAR.items():
        path = os.path.join(os.path.dirname(PRODUCTS_TS), fname)
        src = out = open(path, encoding="utf-8").read()
        for store, items in snaps.items():
            out, stats = attach_gear(out, mpn_of, items, label, size_fn, store, "-v" in argv)
            print("attach_nocommission:", json.dumps(stats, ensure_ascii=False))
        if "--apply" in argv and out != src:
            open(path + ".tmp", "w", encoding="utf-8").write(out)
            os.replace(path + ".tmp", path)
            print(f"{fname} escrito")
    return 0


def _test():
    assert jersey_sizes(["XS", "2XL", "40 EU", "9-10", "7-8 años", "13-14A"]) == ["XS", "XXL", "9-10", "7-8", "13-14"]
    assert clean_title("Camiseta adidas España 26 JN4390", "JN4390") == "Camiseta adidas España 26"
    assert jersey_sizes(["7-8Y", "9/10A", "41/8.5UK", "2XS"]) == ["7-8", "9-10"]
    assert club_kit("Camiseta Titular River Plate 26/27 Niños") == ("home", "2026/27", "kids")
    assert club_kit("Tercera Camiseta Authentic Boca Jrs 25/26") == ("third", "2025/26", "men")
    assert club_kit("Camiseta Arquero Alternativa River Plate 26/27") == ("goalkeeper", "2026/27", "men")
    for bad in ("Camiseta de Básquet Titular River Plate 26/27", "Camiseta Titular Corta River Plate 26/27", "Camiseta River Plate 26/27 Prepartido", "Tercera Camiseta Boca Juniors 2026 Mujer"):
        assert club_kit(bad) is None, bad
    src = ("x\nconst productsData = [\n"
           '  {\n    id: "a",\n    teamKey: "boca",\n    typeKey: "home",\n    brand: "adidas",\n    offers: [\n'
           '      { store: "X", price: 90, url: "u1", inStock: true },\n      { store: "Y", price: 95, url: "u1b", inStock: true },\n'
           '      { store: "Futbolmania", price: 1, url: "old", inStock: true, sizes: [] },\n    ],\n  },\n'
           '  {\n    id: "b",\n    teamKey: "boca",\n    offers: [\n      { store: "X", price: 90, url: "u2", inStock: false },\n    ],\n  },\n'
           "];\n")
    it = dict(inStock=True, sizes=["M"], price=80.0, brand="adidas", url="fm", name="Cam Boca Juniors JN1")
    out, st = attach(src, {"u1": "JN1", "u2": "JN2", "u1b": "JN3"}, {"Futbolmania": {"JN1": it, "JN2": it, "JN3": {**it, "price": 70.0}}})
    assert 'url: "old"' not in out and out.count('store: "Futbolmania"') == 1, out
    assert 'price: 70.0, shipping: 5.99' in out and out.count('store: "Futbolmania"') == 1, out
    assert clean_title("Cam Boca Juniors JN1", "JN1") == "Cam Boca Juniors"
    assert newsport_shipping(149000) == 10900.0 and newsport_shipping(149999) == 0.0
    assert st["Futbolmania: ficha sin otra oferta en stock"] == 1, st
    assert boot_sizes(["40 EU", "40²´³ EU", "47¹´³ EU", "42,5 EU", "8 UK", "XL"]) == ["40", "40 2/3", "47 1/3", "42.5"]
    assert glove_sizes(["8,5", "Talla 9", "10", "M"]) == ["8.5", "9", "10"]
    g = ('x\nconst a = [\n  {\n    id: "b1",\n    brand: "adidas",\n    offers: [\n      {\n        store: "X",\n        price: 90,\n'
         '        url: "ub",\n        imageUrl: "img",\n        sizes: ["40"],\n      },\n'
         '      {\n        store: "Futbolmania",\n        price: 1,\n        url: "old",\n        imageUrl: "img",\n        sizes: [],\n      },\n    ],\n  },\n'
         '  {\n    id: "b2",\n    brand: "nike",\n    offers: [\n      {\n        store: "X",\n        price: 50,\n        url: "ub2",\n        imageUrl: "img2",\n        sizes: ["40"],\n      },\n    ],\n  },\n];\n')
    bi = dict(inStock=True, sizes=["41 EU"], price=120.0, brand="adidas", url="fmb", name="adidas X")
    out, st = attach_gear(g, {"ub": "C1", "ub2": "C2"}, {"C1": bi, "C2": bi}, "botas", boot_sizes)
    assert 'url: "old"' not in out and out.count('store: "Futbolmania"') == 1, out
    assert 'price: 120.0,\n        shipping: 0.0' in out and 'imageUrl: "img",\n        sizes: ["41"]' in out, out
    assert st == {"Futbolmania botas: añadidas": 1, "Futbolmania botas: otra marca": 1}, st
    assert out.index('store: "Futbolmania"') < out.index('id: "b2"')
    ui = dict(bi, price=59.95, priceMax=64.95, sizes=["40 2/3", "28.5"], url="us")
    out2, st = attach_gear(out, {"ub": "C1"}, {"C1": ui}, "botas", boot_sizes, "Unisport")
    assert out2.count('store: "Futbolmania"') == 1 and out2.count('store: "Unisport"') == 1, out2
    assert 'price: 59.95,\n        priceMax: 64.95,\n        shipping: 4.99' in out2 and 'sizes: ["40 2/3", "28.5"]' in out2, out2
    assert attach_gear(out2, {"ub": "C1"}, {"C1": ui}, "botas", boot_sizes, "Unisport")[0] == out2
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        _test()
    else:
        sys.exit(main_gear(sys.argv[1:]) if "--gear" in sys.argv else main(sys.argv[1:]))
