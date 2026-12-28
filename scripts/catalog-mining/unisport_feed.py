#!/usr/bin/env python3
"""Unisport ES (unisportstore.es) -> snapshot de precios por código de fabricante.

Tienda SIN comisión (decisión del dueño 2026-12-15, Unisport sumada 12-16):
se muestra siempre, solo para comparar. Mismo formato de snapshot que
futbolmania_feed.py, así que attach_nocommission.py la cuelga igual.

La URL de Unisport no lleva el código (/botas-de-futbol/<slug>/<id>/), así
que se guarda un mapa url -> código (UNISPORT_MAP.json) que se aprende una
vez: cada noche solo se piden las URL cuyo código tenemos en el catálogo y
las nuevas del sitemap. Por producto: JSON-LD (mpn, marca, nombre,
AggregateOffer low/high, tallas en stock). robots.txt solo prohíbe
/products/ y /search/; estas son páginas de producto normales.

GUARDA igual que Futbolmania: 403/429/503 o >10 % de fallos de red corta y
NO escribe; quien lee caduca el snapshot por edad.

Uso: python3 -u unisport_feed.py [--limit N] [--test] [salida.json]
"""
import gzip, html, json, os, re, sys, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
MPNS = os.path.join(HERE, "..", "..", "src", "data", "offerMpns.json")
GEAR_MPNS = os.path.join(HERE, "..", "gear-mining", "gear_mpns.json")  # ropa y entrenamiento
DATA = os.path.join(HERE, "..", "..", "src", "data")
CATALOGS = ["products.ts", "boots.ts", "gloves.ts", "balls.ts", "apparel.ts", "training.ts"]
OUT = os.path.expanduser("~/fc-data/feeds/UNISPORT.json")
MAP = os.path.expanduser("~/fc-data/feeds/UNISPORT_MAP.json")
UA = "Mozilla/5.0 (compatible; price-check/1.0; +https://football-cult.com)"
SITEMAP = "https://www.unisportstore.es/sitemap-products.xml"
CATS = ("botas-de-futbol", "calzado-de-interior", "camisetas-de-futbol", "guantes-de-portero",
        # Ropa, medias, espinilleras y pelotas (2026-12-28)
        "camisetas", "camiseta", "camisetas-de-entrenamiento", "pantalones-de-entrenamiento", "pantalones-cortos-de-futbol",
        "pantalones-cortos", "pantalones-cortos-de-entrenamiento", "pantalones-de-chandal", "track-pants", "calcetines-de-futbol",
        "sudaderas", "sudaderas-con-capucha", "chaquetas-de-entrenamiento", "chaquetas", "chandal", "camisas-polo",
        "capa-base", "espinilleras", "balones-de-futbol", "equipo-de-portero")
DELAY = float(os.environ.get("US_DELAY", "1.5"))
# El cron corta a las 3 h: primero lo nuestro, después lo que falta aprender; lo que no entre, otra noche.
BUDGET = 170 * 60
FRAC = {"⅓": " 1/3", "⅔": " 2/3", "½": ".5"}
ADULT = {"X-SMALL": "XS", "SMALL": "S", "MEDIUM": "M", "LARGE": "L", "X-LARGE": "XL",
         "XX-LARGE": "XXL", "XXX-LARGE": "3XL", "3XL": "3XL", "4XL": "4XL"}


class Blocked(Exception):
    pass


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "es-ES", "Accept-Encoding": "gzip"})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            body = r.read()
            if r.headers.get("Content-Encoding") == "gzip":
                body = gzip.decompress(body)
            return r.status, body.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        if e.code in (403, 429, 503):
            raise Blocked(f"{e.code} en {url}")
        return e.code, ""


# Talla de niño de Unisport -> la escala en años que ya usa el catálogo.
KID_CM = {"116 cm": "5-6", "128 cm": "7-8", "140 cm": "9-10", "152 cm": "11-12",
          "164 cm": "13-14", "176 cm": "15-16",  # adidas/Puma (talla = altura)
          "XS": "6-7", "S": "8-9", "M": "10-12", "L": "12-13", "XL": "13-15"}  # Nike


def norm_size(s):
    """'EU 38⅔/UK 5½' -> '38 2/3' (botas), '7½' -> '7.5' (guantes),
    'X-Large' -> 'XL' (camisetas), '128 cm' -> '7-8' y 'XS: 122-128 cm' ->
    '6-7' (niño, tablas de adidas/Puma y de Nike). Lo demás tal cual: quien
    cuelga la oferta descarta lo que no entiende."""
    s = s.strip()
    if s.endswith("cm"):
        return KID_CM.get(s.split(":")[0].strip() if ":" in s else s, s)
    m = re.match(r"EU\s*([^/]+)", s)
    if m:
        s = m.group(1).strip()
    for k, v in FRAC.items():
        s = s.replace(k, v)
    return ADULT.get(s.upper(), s)


def parse(page, pid):
    """Producto de la página cuyo sku es el id de la URL; None si no está."""
    for m in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', page, re.S):
        try:
            g = json.loads(m)
        except ValueError:
            continue
        for x in g.get("@graph", [g]) if isinstance(g, dict) else g:
            if x.get("@type") != "Product" or str(x.get("sku")) != pid:
                continue
            off = x.get("offers") or {}
            off = off[0] if isinstance(off, list) else off
            low = float(off.get("lowPrice") or off.get("price") or 0)
            img = x.get("image")
            return dict(mpn=(x.get("mpn") or "").strip().upper(),
                        brand=((x.get("brand") or {}).get("name") or "").strip().lower(),
                        name=html.unescape(x.get("name") or "").strip(), price=low,
                        priceMax=float(off.get("highPrice") or low),
                        inStock=str(off.get("availability", "")).endswith("InStock"),
                        image=(img[0] if isinstance(img, list) and img else img) or "",
                        sizes=[norm_size(s) for s in (x.get("size") or [])])
    return None


def our_code(mpn, ours):
    """'109123 03' -> '109123-03' o '10912303', la forma que tengamos."""
    cands = [mpn, mpn.replace(" ", "-"), mpn.replace(" ", "")]
    return next((c for c in cands if c in ours), cands[1])


def save_map(known):
    json.dump(known, open(MAP + ".tmp", "w"), ensure_ascii=False)
    os.replace(MAP + ".tmp", MAP)


def main(argv):
    limit = int(argv[argv.index("--limit") + 1]) if "--limit" in argv else None
    out = next((a for a in argv if a.endswith(".json")), OUT)
    urls = {u for f in CATALOGS for u in re.findall(r'url: "([^"]+)"', open(os.path.join(DATA, f), encoding="utf-8").read())}
    codes = {**json.load(open(MPNS)), **json.load(open(GEAR_MPNS))}
    ours = {c.strip().upper() for u, c in codes.items() if u in urls and c and len(c.strip()) >= 5}
    st, sm = get(SITEMAP)
    locs = re.findall(r"<loc>(https://www\.unisportstore\.es/([^/<]+)/[^<]+/(\d+)/)</loc>", sm)
    if st != 200 or len(locs) < 3000:
        print(f"unisport_feed: sitemap raro ({st}, {len(locs)} productos), no se escribe")
        return 1
    known = json.load(open(MAP)) if os.path.exists(MAP) else {}
    mine = [(u, pid) for u, cat, pid in locs if cat in CATS]
    todo = [(u, pid) for u, pid in mine if u not in known or our_code(known[u], ours) in ours]
    todo = sorted(todo, key=lambda x: x[0] not in known)[:limit]
    ours_n = sum(u in known for u, _ in todo)
    print(f"unisport_feed: {len(locs)} en su sitemap, {len(mine)} de fútbol, "
          f"{len(known)} en el mapa, {len(todo)} a consultar")
    items, fails, t0 = {}, 0, time.monotonic()
    try:
        for n, (u, pid) in enumerate(todo):
            if time.monotonic() - t0 > BUDGET:
                print(f"  sin tiempo: {n} de {len(todo)} leídos")
                if n < ours_n:
                    print("unisport_feed: no llegó a leer todo lo nuestro, no se escribe")
                    return 1
                break
            time.sleep(DELAY)
            try:
                st, page = get(u)
            except (urllib.error.URLError, TimeoutError, ConnectionError, EOFError) as e:
                fails += 1
                print(f"  fallo de red {u}: {e}")
                if fails > max(5, len(todo) // 10):
                    print("unisport_feed: demasiados fallos de red, no se escribe")
                    return 1
                continue
            p = parse(page, pid) if st == 200 else None
            if p and p["mpn"]:
                known[u] = p["mpn"]
                code = our_code(p["mpn"], ours)
                old = items.get(code)
                if code in ours and (not old or (p["inStock"], -p["price"]) > (old["inStock"], -old["price"])):
                    items[code] = {**p, "mpn": code, "url": u}
            if n % 200 == 0:
                print(f"  {n}/{len(todo)} ({len(items)} productos nuestros)")
                save_map(known)  # si el cron la corta, lo aprendido queda
    except Blocked as e:
        print(f"unisport_feed: BLOQUEADO ({e}), no se escribe; queda el snapshot anterior")
        return 1
    finally:
        save_map(known)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump({"fetched_at": time.strftime("%Y-%m-%d"), "items": items}, open(out + ".tmp", "w"), ensure_ascii=False)
    os.replace(out + ".tmp", out)
    print(f"unisport_feed: {len(items)} productos -> {out}")
    return 0


def _test():
    assert norm_size("EU 38⅔/UK 5½") == "38 2/3" and norm_size("EU 28½/UK 10½K") == "28.5"
    assert norm_size("EU 42/US 8½") == "42" and norm_size("7½") == "7.5" and norm_size("X-Large") == "XL"
    assert norm_size("128 cm") == "7-8" and norm_size("XS: 122-128 cm") == "6-7" and norm_size("90 cm") == "90 cm"
    assert our_code("109123 03", {"109123-03"}) == "109123-03" and our_code("109123 03", {"10912303"}) == "10912303"
    page = ('<script type="application/ld+json">{"@graph":[{"@type":"Product","sku":"9","mpn":"X"},'
            '{"@type":"Product","sku":"1","mpn":"ji1164","name":"a","brand":{"name":"adidas"},'
            '"offers":{"@type":"AggregateOffer","lowPrice":"29.95","highPrice":"31.95",'
            '"availability":"https://schema.org/InStock"},"size":["EU 44/UK 9½"],"image":["i.jpg"]}]}</script>')
    p = parse(page, "1")
    assert p["mpn"] == "JI1164" and p["price"] == 29.95 and p["priceMax"] == 31.95 and p["inStock"], p
    assert p["sizes"] == ["44"] and p["image"] == "i.jpg" and parse(page, "2") is None
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        _test()
    else:
        sys.exit(main(sys.argv[1:]))
