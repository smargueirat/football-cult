#!/usr/bin/env python3
"""Futbolmania (futbolmania.com, España) -> snapshot de precios por código de fabricante.

Tienda SIN comisión (2026-12-15, decisión del dueño): se muestra solo para
comparar, siempre, marcada "sin comisión". Solo se consultan los códigos que
YA tenemos en el catálogo (offerMpns.json) y que Futbolmania tiene en su
sitemap de productos: la URL de cada producto es /es/<código>.

Por producto: JSON-LD (mpn, marca, nombre, precio, disponibilidad, foto) y
las tallas del selector (spConfig). Un pedido cada DELAY s, UA honesto,
robots.txt permite /es/<código>.

GUARDA (la lección de Pro:Direct, 10-24): un 403/429 o más de un 10 % de
fallos de red corta la corrida y NO escribe: queda el snapshot anterior con su
fecha, y quien lo lee lo caduca por edad. Un fallo nunca cuenta como agotado.

Uso: python3 -u futbolmania_feed.py [--limit N] [--test] [salida.json]
"""
import html, json, os, re, sys, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
MPNS = os.path.join(HERE, "..", "..", "src", "data", "offerMpns.json")
GEAR_MPNS = os.path.join(HERE, "..", "gear-mining", "gear_mpns.json")  # ropa y entrenamiento
DATA = os.path.join(HERE, "..", "..", "src", "data")
# Camisetas, botas y guantes (desde 2026-12-16); pelotas, ropa y entrenamiento (2026-12-28).
CATALOGS = ["products.ts", "boots.ts", "gloves.ts", "balls.ts", "apparel.ts", "training.ts"]
OUT = os.path.expanduser("~/fc-data/feeds/FUTBOLMANIA.json")
UA = "Mozilla/5.0 (compatible; price-check/1.0; +https://football-cult.com)"
SITEMAP = "https://www.futbolmania.com/sitemap/site_map_productos.xml"
DELAY = float(os.environ.get("FM_DELAY", "1.5"))
# El cron corta a los 210 min: antes de eso se escribe lo leído y lo demás queda con su
# fecha ("seen"; attach_nocommission la caduca). La próxima corrida empieza por lo más viejo.
BUDGET = 190 * 60


class Blocked(Exception):
    pass


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "es-ES"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        if e.code in (403, 429, 503):
            raise Blocked(f"{e.code} en {url}")
        return e.code, ""


def parse(page):
    """dict con mpn, brand, name, price, inStock, image, sizes; None si no es un producto."""
    ld = next((d for d in (json.loads(m) for m in re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', page, re.S) if '"Product"' in m)), None)
    if not ld:
        return None
    off = ld.get("offers") or {}
    cfg = re.search(r"new Product\.Config\((\{.*?\})\);", page, re.S)
    sizes = []
    if cfg:
        attrs = json.loads(cfg.group(1))["attributes"]
        for a in (attrs.values() if isinstance(attrs, dict) else attrs):  # [] si no tiene tallas
            sizes += [html.unescape(o["label"]).strip() for o in a["options"] if o.get("products")]
    return dict(mpn=(ld.get("mpn") or ld.get("sku") or "").strip().upper(),
                brand=((ld.get("brand") or {}).get("name") or "").strip().lower(),
                name=html.unescape(ld.get("name") or "").strip(), price=float(off.get("price") or 0),
                inStock=str(off.get("availability", "")).endswith("InStock"),
                image=ld.get("image") or "", url=ld.get("url") or "", sizes=sizes)


def main(argv):
    limit = int(argv[argv.index("--limit") + 1]) if "--limit" in argv else None
    out = next((a for a in argv if a.endswith(".json")), OUT)
    urls = {u for f in CATALOGS for u in re.findall(r'url: "([^"]+)"', open(os.path.join(DATA, f), encoding="utf-8").read())}
    codes = {**json.load(open(MPNS)), **json.load(open(GEAR_MPNS))}
    ours = {c.strip().upper() for u, c in codes.items() if u in urls and c and len(c.strip()) >= 5}
    st, sm = get(SITEMAP)
    theirs = {m.upper(): m for m in re.findall(r"<loc>https://www\.futbolmania\.com/es/([^<]+)</loc>", sm)}
    if st != 200 or len(theirs) < 5000:
        print(f"futbolmania_feed: sitemap raro ({st}, {len(theirs)} productos), no se escribe")
        return 1
    prev = json.load(open(out)) if os.path.exists(out) else {"items": {}}
    old = {c: {"seen": prev["fetched_at"], **it} for c, it in prev["items"].items()}
    todo = sorted(ours & set(theirs), key=lambda c: (old.get(c, {}).get("seen", ""), c))[:limit]
    print(f"futbolmania_feed: {len(theirs)} en su sitemap, {len(ours)} códigos nuestros, {len(todo)} a consultar")
    items, fails, asked, t0, today = {}, 0, set(), time.monotonic(), time.strftime("%Y-%m-%d")
    try:
        for n, code in enumerate(todo):
            if time.monotonic() - t0 > BUDGET:
                print(f"  sin tiempo: {n} de {len(todo)} leídos, el resto queda con su fecha")
                break
            time.sleep(DELAY)
            try:
                st, page = get(f"https://www.futbolmania.com/es/{theirs[code]}")
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                fails += 1
                print(f"  fallo de red {code}: {e}")
                if fails > max(5, len(todo) // 10):
                    print("futbolmania_feed: demasiados fallos de red, no se escribe")
                    return 1
                continue
            asked.add(code)
            p = parse(page) if st == 200 else None
            if p and p["mpn"] == code:
                items[code] = {**p, "seen": today}
            if n % 200 == 0:
                print(f"  {n}/{len(todo)} ({len(items)} productos)")
    except Blocked as e:
        print(f"futbolmania_feed: BLOQUEADO ({e}), no se escribe; queda el snapshot anterior")
        return 1
    if len(items) < len(asked) * 0.5 or not items:
        print(f"futbolmania_feed: solo {len(items)} de {len(asked)} leídos, no se escribe")
        return 1
    items = {**{c: it for c, it in old.items() if c in ours and c not in asked}, **items}
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump({"fetched_at": today, "items": items}, open(out + ".tmp", "w"), ensure_ascii=False)
    os.replace(out + ".tmp", out)
    print(f"futbolmania_feed: {len(items)} productos -> {out}")
    return 0


def _test():
    p = parse('<script type="application/ld+json">{"@type":"Product","mpn":"jn4390","name":"Camiseta","brand":{"name":"adidas"},'
              '"offers":{"price":"50.00","availability":"https://schema.org/InStock"},"url":"u","image":"i"}</script>'
              'var spConfig = new Product.Config({"attributes":{"1":{"options":[{"label":"XS","products":["1"]},'
              '{"label":"S","products":["2"]},{"label":"M","products":[]}]}}});')
    assert p["mpn"] == "JN4390" and p["brand"] == "adidas" and p["price"] == 50.0 and p["inStock"], p
    assert p["sizes"] == ["XS", "S"], p["sizes"]
    assert parse("<html>no</html>") is None
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        _test()
    else:
        sys.exit(main(sys.argv[1:]))
