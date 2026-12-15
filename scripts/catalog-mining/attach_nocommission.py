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
  - Sin foto de la tienda (sus fotos tienen derechos): la ficha usa la de
    las tiendas con feed aprobado.

Uso: python3 scripts/catalog-mining/attach_nocommission.py [--apply] [-v] [--test]
"""
import datetime, json, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from extract import match_team, team_re_all
from mine_futbolemotion_jerseys import variant
from refresh import split_blocks
from refresh_offers import PRODUCTS_TS, js_ok, load_json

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


# tienda -> (snapshot, moneda, envío(precio))
STORES = {
    "Futbolmania": ("FUTBOLMANIA.json", "EUR", futbolmania_shipping),
    # Argentina (vtex_ar_feed.py): envío sin medir -> 0 y la web dice "a
    # calcular en la tienda" (no están en SHIPPING_KNOWN_FOR de offerMoney.ts).
    "Newsport": ("NEWSPORT_AR.json", "ARS", lambda p: 0.0),
    "Tienda River": ("TIENDARIVER_AR.json", "ARS", lambda p: 0.0),
    "Boca Shop": ("BOCASHOP_AR.json", "ARS", lambda p: 0.0),
}


def jersey_sizes(sizes):
    """Solo tallas de camiseta que la web entiende (adulto o niño 'N-M')."""
    out = []
    for s in sizes:
        s = SIZE_MAP.get(s.upper().strip(), s.upper().strip())
        m = re.match(r"^(\d{1,2})\s*-\s*(\d{1,2})(?:\s*A(?:(?:Ñ|N)OS)?)?$", s)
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
    stats, add = defaultdict(int), defaultdict(dict)
    for store, items in snaps.items():
        _, cur, ship = STORES[store]
        for code, it in items.items():
            idx = fichas.get(code, set())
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


def _test():
    assert jersey_sizes(["XS", "2XL", "40 EU", "9-10", "7-8 años", "13-14A"]) == ["XS", "XXL", "9-10", "7-8", "13-14"]
    assert clean_title("Camiseta adidas España 26 JN4390", "JN4390") == "Camiseta adidas España 26"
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
    assert st["Futbolmania: ficha sin otra oferta en stock"] == 1, st
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        _test()
    else:
        sys.exit(main(sys.argv[1:]))
