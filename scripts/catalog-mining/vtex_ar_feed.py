#!/usr/bin/env python3
"""Tiendas VTEX de Argentina SIN comisión -> snapshot por código de fabricante.

Newsport, Tienda River y Boca Shop (2026-12-15, decisión del dueño: se
muestran siempre, solo para comparar, marcadas "sin comisión"). Su API
pública de búsqueda (/api/catalog_system/pub/products/search, permitida por
robots.txt) acepta varios `fq=alternateIds_RefId:<código>` en un pedido y los
une con O; el RefId es el código del fabricante (adidas "JM5900"). A Newsport
se le preguntan solo NUESTROS códigos (offerMpns.json + los que adidas pone en
el nombre de sus fotos), BATCH por pedido. Tienda River y Boca Shop son de un
solo club: se lista entero lo que responde a "camiseta" (2-3 pedidos). Hasta el
2026-12-23 también se preguntaba por código y salía 1 camiseta de cada una de
~70: la titular 26/27 tiene otro código en Argentina.

Misma guarda que futbolmania_feed.py: 403/429 o >10 % de fallos -> esa
tienda no escribe y queda su snapshot anterior (attach_nocommission.py lo
caduca por edad).

Uso: python3 -u vtex_ar_feed.py [--only Newsport] [--limit N] [--test]
"""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
MPNS = os.path.join(HERE, "..", "..", "src", "data", "offerMpns.json")
PRODUCTS_TS = os.path.join(HERE, "..", "..", "src", "data", "products.ts")
CLUB_STORES = {"Tienda River", "Boca Shop"}
FEEDS = os.path.expanduser("~/fc-data/feeds")
UA = "Mozilla/5.0 (compatible; price-check/1.0; +https://football-cult.com)"
DELAY = float(os.environ.get("VTEX_DELAY", "2"))
BATCH = 40
STORES = {"Newsport": "www.newsport.com.ar", "Tienda River": "www.tiendariver.com", "Boca Shop": "www.bocashop.com.ar"}
SNAPSHOT = {"Newsport": "NEWSPORT_AR.json", "Tienda River": "TIENDARIVER_AR.json", "Boca Shop": "BOCASHOP_AR.json"}
KIT_BRANDS = {"adidas", "nike", "puma", "kappa", "umbro", "joma", "macron", "hummel", "newbalance", "underarmour", "lecoqsportif"}


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def parse(p):
    """Producto VTEX -> dict del snapshot (mismo formato que Futbolmania)."""
    sizes, prices = [], []
    for it in p.get("items", []):
        o = (it.get("sellers") or [{}])[0].get("commertialOffer") or {}
        if (o.get("AvailableQuantity") or 0) > 0 and (o.get("Price") or 0) > 0:
            sizes.append((it.get("name") or "").split()[-1] if it.get("name") else "")
            prices.append(o["Price"])
    brand = "".join(c for c in (p.get("brand") or "").lower() if c.isalpha())
    return dict(mpn=(p.get("productReference") or "").strip().upper(), brand=brand if brand in KIT_BRANDS else "",
                name=(p.get("productName") or "").strip(), price=float(min(prices)) if prices else 0.0,
                inStock=bool(prices), url=p.get("link") or "", sizes=[s for s in sizes if s])


def fetch_store(dom, codes):
    items, fails = {}, 0
    batches = [codes[i:i + BATCH] for i in range(0, len(codes), BATCH)]
    for n, b in enumerate(batches):
        time.sleep(DELAY)
        q = "&".join("fq=" + urllib.parse.quote(f"alternateIds_RefId:{c}") for c in b)
        try:
            data = get_json(f"https://{dom}/api/catalog_system/pub/products/search?{q}&_from=0&_to=49")
        except urllib.error.HTTPError as e:
            if e.code in (403, 429, 503):
                raise RuntimeError(f"BLOQUEADO {e.code}")
            fails += 1
            continue
        except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError):
            fails += 1
            if fails > max(3, len(batches) // 10):
                raise RuntimeError("demasiados fallos de red")
            continue
        for p in data:
            d = parse(p)
            if d["mpn"] in b:
                items[d["mpn"]] = d
        if n % 50 == 0:
            print(f"  {dom}: {n}/{len(batches)} pedidos, {len(items)} productos")
    return items


def fetch_club_store(dom, limit=500):
    """Todo lo que la tienda del club encuentra con "camiseta", de a 50."""
    items = {}
    for a in range(0, limit, 50):
        time.sleep(DELAY)
        try:
            data = get_json(f"https://{dom}/api/catalog_system/pub/products/search?ft=camiseta&_from={a}&_to={a + 49}")
        except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError) as e:  # HTTPError incluido
            raise RuntimeError(f"falló la página {a // 50 + 1}: {e}")
        for p in data:
            d = parse(p)
            if d["mpn"]:
                items[d["mpn"]] = d
        if len(data) < 50:
            break
    if not items:
        raise RuntimeError("respuesta vacía")
    return items


def adidas_photo_codes(src):
    """adidas CL/MX/CO/ES mandan un código interno en el feed; el de fabricante va en la foto ("..._KD1519_21_model.jpg")."""
    return set(re.findall(r"assets\.adidas\.com[^\"\s]*?_([A-Z]{2}\d{4})_", src))


def main(argv):
    only = argv[argv.index("--only") + 1] if "--only" in argv else None
    limit = int(argv[argv.index("--limit") + 1]) if "--limit" in argv else None
    codes = sorted({c.strip().upper() for c in json.load(open(MPNS)).values() if c and len(c.strip()) >= 5}
                   | adidas_photo_codes(open(PRODUCTS_TS, encoding="utf-8").read()))[:limit]
    rc = 0
    for store, dom in STORES.items():
        if only and store != only:
            continue
        try:
            items = fetch_club_store(dom) if store in CLUB_STORES else fetch_store(dom, codes)
        except RuntimeError as e:
            print(f"vtex_ar_feed: {store} {e}, no se escribe; queda el snapshot anterior")
            rc = 1
            continue
        out = os.path.join(FEEDS, SNAPSHOT[store])
        os.makedirs(FEEDS, exist_ok=True)
        json.dump({"fetched_at": time.strftime("%Y-%m-%d"), "items": items}, open(out + ".tmp", "w"), ensure_ascii=False)
        os.replace(out + ".tmp", out)
        print(f"vtex_ar_feed: {store} {len(items)} productos ({sum(i['inStock'] for i in items.values())} en stock) -> {out}")
    return rc


def _test():
    p = {"productReference": "jm5900", "brand": "ADIDAS", "productName": "Camiseta", "link": "L",
         "items": [{"name": "Camiseta XL", "sellers": [{"commertialOffer": {"AvailableQuantity": 5, "Price": 100.0}}]},
                   {"name": "Camiseta S", "sellers": [{"commertialOffer": {"AvailableQuantity": 0, "Price": 90.0}}]}]}
    d = parse(p)
    assert d == dict(mpn="JM5900", brand="adidas", name="Camiseta", price=100.0, inStock=True, url="L", sizes=["XL"]), d
    assert parse({**p, "brand": "River Plate"})["brand"] == ""
    assert adidas_photo_codes('x assets.adidas.com%2Fa%2FCamiseta_Visitante_KD1519_21_model.jpg&k "') == {"KD1519"}
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        _test()
    else:
        sys.exit(main(sys.argv[1:]))
