#!/usr/bin/env python3
"""Tiendas de Argentina SIN comisión -> snapshot por código de fabricante.

Se muestran siempre, solo para comparar, marcadas "sin comisión" (decisión del
dueño, 2026-12-15). Todo con UA honesto, robots.txt respetado y una pausa entre
pedidos. Se LISTA lo que la tienda vende (camisetas, botines, guantes de arquero, pelotas)
en vez de preguntar código por código: ~20 pedidos en lugar de ~200.

  - Newsport, Tienda River, Boca Shop (VTEX): API pública de búsqueda
    /api/catalog_system/pub/products/search, permitida por robots.txt.
  - Sportotal (VTEX, 2026-12-29): igual, pero su robots.txt prohíbe "O=" (sin orden
    fijo) y el código va al principio de la referencia ("IH5863-1074-FTWWHT-...").
  - Open Sports (Magento, 2026-12-28): /search/?q=..., cada resultado trae ya el
    precio y las tallas en stock. El código es el final de la URL.
  - Dexter y Stock Center (Salesforce, mismo grupo, 2026-12-28): categorías con
    ?start=; el listado no trae tallas, así que se abre la página SOLO de los
    códigos que ya tenemos. robots.txt prohíbe /on/demandware.store: no se usa.
  - Sporting (VTEX, 2026-12-29): robots.txt prohíbe /api/ y /busca, así que NO va
    con las otras VTEX. Sitemap + página de producto (JSON-LD con precio y tallas),
    y solo las que llevan en la URL un código nuestro (~200).

Los códigos se guardan sin guiones ("HQ7017-101" = "HQ7017101"): Newsport no los
pone, y por eso hasta 2026-12-28 ninguna Nike ni Puma suya coincidía. Las tallas
de calzado van como las publica la tienda (escala argentina): las pasa a EU
attach_nocommission.py.

Misma guarda que futbolmania_feed.py: 403/429 o un fallo de red -> esa tienda no
escribe y queda su snapshot anterior (attach_nocommission.py lo caduca por edad).

Uso: python3 -u vtex_ar_feed.py [--only Newsport] [--limit N] [--test]
"""
import concurrent.futures as cf
import gzip, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
MPNS = os.path.join(HERE, "..", "..", "src", "data", "offerMpns.json")
GEAR_MPNS = os.path.join(HERE, "..", "gear-mining", "gear_mpns.json")  # ropa y entrenamiento
DATA = os.path.join(HERE, "..", "..", "src", "data")
PRODUCTS_TS = os.path.join(DATA, "products.ts")
FEEDS = os.path.expanduser("~/fc-data/feeds")
UA = "Mozilla/5.0 (compatible; price-check/1.0; +https://football-cult.com)"
DELAY = float(os.environ.get("VTEX_DELAY", "2"))
# tienda -> (dominio, lo que se lista, snapshot)
VTEX = {"Newsport": ("www.newsport.com.ar", ["camiseta", "botines", "guantes arquero", "pelota"], "NEWSPORT_AR.json"),
        "Tienda River": ("www.tiendariver.com", ["camiseta"], "TIENDARIVER_AR.json"),
        "Boca Shop": ("www.bocashop.com.ar", ["camiseta"], "BOCASHOP_AR.json"),
        "Sportotal": ("www.sportotal.com.ar", ["botines", "camiseta futbol", "guantes arquero", "pelota futbol"], "SPORTOTAL_AR.json")}
NO_ORDER = {"www.sportotal.com.ar"}
DABRA = {"Dexter": ("www.dexter.com.ar", "DEXTER_AR.json"), "Stock Center": ("www.stockcenter.com.ar", "STOCKCENTER_AR.json")}
DABRA_BRANDS = {"AD": "adidas", "NI": "nike", "PU": "puma"}  # prefijo de su id: "ADJS0425"
KIT_BRANDS = {"adidas", "nike", "puma", "kappa", "umbro", "joma", "macron", "hummel", "newbalance", "underarmour", "lecoqsportif", "mizuno", "topper", "lotto", "reebok"}


def norm(code):
    return re.sub(r"[^A-Z0-9]", "", (code or "").upper())


def get_text(url, accept="*/*"):
    """Un 5xx o un corte se reintenta dos veces; un bloqueo (403/429) nunca."""
    url = urllib.parse.quote(url, safe=":/?&=%+")  # Sporting tiene un "™" en una URL
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "es-AR", "Accept": accept})
    for wait in (10, 30, None):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                b = r.read()  # Sporting manda gzip aunque no se pida
                return (gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b).decode("utf-8", "replace")
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if wait is None or getattr(e, "code", 500) < 500:
                raise
            time.sleep(wait)


def brand_in(text):
    t = re.sub(r"[^a-z]", "", text.lower())
    return next((b for b in sorted(KIT_BRANDS) if b in t), "")


def get_json(url):
    return json.loads(get_text(url, "application/json"))


def parse(p):
    """Producto VTEX -> dict del snapshot (mismo formato que Futbolmania)."""
    sizes, prices = [], []
    for it in p.get("items", []):
        o = (it.get("sellers") or [{}])[0].get("commertialOffer") or {}
        if (o.get("AvailableQuantity") or 0) > 0 and (o.get("Price") or 0) > 0:
            sizes.append((it.get("name") or "").split()[-1] if it.get("name") else "")
            prices.append(o["Price"])
    brand = "".join(c for c in (p.get("brand") or "").lower() if c.isalpha())
    return dict(mpn=norm(p.get("productReference")), brand=brand if brand in KIT_BRANDS else "",
                name=(p.get("productName") or "").strip(), price=float(min(prices)) if prices else 0.0,
                inStock=bool(prices), url=p.get("link") or "", sizes=[s for s in sizes if s])


def fetch_vtex(dom, queries, ours=()):
    """Todo lo que la tienda encuentra con cada búsqueda, de a 50."""
    items = {}
    for q in queries:
        for a in range(0, 2500, 50):  # VTEX no pagina más allá de 2.500
            time.sleep(DELAY)
            # O=: sin orden fijo las páginas se pisan y se pierden productos.
            data = get_json(f"https://{dom}/api/catalog_system/pub/products/search?ft={urllib.parse.quote(q)}"
                            f"{'' if dom in NO_ORDER else '&O=OrderByNameASC'}&_from={a}&_to={a + 49}")
            for p in data:
                d = parse(p)
                if dom in NO_ORDER:
                    ref = (p.get("productReference") or "").split("-")
                    # Nike sin color en la referencia ("IB4482"): el color va en la URL ("...-ib4482-100-...")
                    full = re.search(re.escape(ref[0]) + r"-\d{3}\b", d["url"], re.I) if ref[0] else None
                    d["mpn"] = next((c for c in (norm(full[0] if full else ""), norm("".join(ref[:2])), norm(ref[0])) if c in ours), "")
                if d["mpn"]:
                    items[d["mpn"]] = d
            if len(data) < 50:
                break
    return items


def parse_opensports(page):
    out = {}
    for li in re.split(r'<li class="item product', page)[1:]:
        a = re.search(r'product-item-link" href="([^"]+)"[^>]*>\s*([^<]+?)\s*<', li)
        price = re.search(r'data-price-amount="([\d.]+)" data-price-type="finalPrice"', li)
        # ".../botines-puma-x-108900-01.html" -> 10890001; ".../botines-adidas-y-ki3743.html" -> KI3743
        code = a and re.search(r"-(\d{6}-\d{2}|[a-z]{2}\d{4}-\d{3}|[a-z]*\d[a-z0-9]{4,}(?:-[a-z0-9]{1,4})?|[a-z]+\d[a-z0-9]{3,})\.html", a[1])
        if not code or not price:
            continue
        sizes = [l for l, p in re.findall(r'"label":"([^"]+)","products":\[([^\]]*)\]', li) if p]
        name = html.unescape(a[2])
        out[norm(code[1])] = dict(mpn=norm(code[1]), brand=brand_in(name), name=name, price=float(price[1]),
                                  inStock=bool(sizes), url=a[1], sizes=sizes)
    return out


def fetch_opensports():
    items = {}
    for q in ("botines", "camiseta futbol", "guantes arquero", "pelota futbol"):
        for p in range(1, 60):
            time.sleep(DELAY)
            new = parse_opensports(get_text(f"https://www.opensports.com.ar/search/?q={urllib.parse.quote_plus(q)}&p={p}"))
            if not set(new) - set(items):  # página vacía o repetida: se acabó
                break
            items.update(new)
    return items


def parse_dabra_list(page, dom):
    out = {}
    for t in re.split(r'<div class="product" data-pid="', page)[1:]:
        pid = t[:t.index('"')]
        a = re.search(r'class="link" href="([^"]+)"[^>]*>([^<]+)', t)
        price = re.search(r'<span class="sales">\s*<span class="value" content="([\d.]+)"', t)
        if a and price and pid[:2] in DABRA_BRANDS:
            out[norm(pid[2:])] = dict(mpn=norm(pid[2:]), brand=DABRA_BRANDS[pid[:2]], name=html.unescape(a[2]).strip(),
                                      price=float(price[1]), inStock=True, url=f"https://{dom}{a[1]}", sizes=[])
    return out


def dabra_sizes(page):
    t = html.unescape(page)
    m = re.search(r'"attributeId":"size".*?"values":(\[.*?\}\])', t, re.S)
    return [v["displayValue"] for v in json.loads(m[1]) if v.get("selectable")] if m else []


def fetch_dabra(dom, ours, limit=None):
    items = {}
    for cat in ("calzado/botines", "indumentaria/camisetas", "accesorios/pelotas"):
        for start in range(0, 2000, 36):
            time.sleep(DELAY)
            new = parse_dabra_list(get_text(f"https://{dom}/{cat}?start={start}&sz=36"), dom)
            fresh = set(new) - set(items)
            items.update(new)
            if not fresh and start:
                break
    mine = {c: d for c, d in items.items() if c in ours}
    print(f"  {dom}: {len(items)} en el listado, {len(mine)} nuestros")
    for d in list(mine.values())[:limit]:
        time.sleep(DELAY)
        try:
            d["sizes"] = dabra_sizes(get_text(d["url"]))
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
        d["inStock"] = bool(d["sizes"])
    return mine


def sporting_code(url, ours):
    """'.../camiseta-boca-6jj4281-000/p' -> JJ4281; '...-10871305-000/p' -> 10871305 (Puma con color)."""
    parts = url.split("/")[3].upper().split("-")
    for i, p in enumerate(parts):
        for c in ("".join(parts[i:i + 2]), p, p[1:]):
            if c in ours and (re.fullmatch(r"[A-Z]{1,2}\d{4,}\d*", c) or re.fullmatch(r"\d{8}", c)):
                return c
    return ""


def parse_sporting(page, code):
    for x in re.findall(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", page, re.S):
        d = json.loads(x)
        if d.get("@type") == "ProductGroup":
            live = [v for v in d.get("hasVariant", []) if v["offers"]["availability"].endswith("/InStock") and v["offers"]["price"] > 0]
            return dict(mpn=code, brand=brand_in(d["brand"]["name"]), name=d["name"].strip(), inStock=bool(live), url=d["@id"],
                        price=float(min((v["offers"]["price"] for v in live), default=0)), sizes=[v["size"] for v in live if v.get("size")])
    return None


def fetch_sporting(ours, limit=None):
    base, items = "https://www.sporting.com.ar/", {}
    maps = re.findall(r"<loc>([^<]*/product-\d+\.xml)", get_text(base + "sitemap.xml"))
    urls = [u for m in maps for u in (time.sleep(DELAY), re.findall(r"<loc>([^<]+/p)</loc>", get_text(m)))[1]]
    mine = [(u, c) for u in urls if (c := sporting_code(u, ours))]
    print(f"  Sporting: {len(urls)} en el sitemap, {len(mine)} nuestros")
    for u, c in mine[:limit]:
        time.sleep(DELAY)
        try:
            d = parse_sporting(get_text(u), c)
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            continue
        if d and (d["inStock"] or c not in items):
            items[c] = d
    return items


def our_codes():
    """Códigos de fabricante de todo lo nuestro, sin guiones."""
    codes = {norm(c) for f in (MPNS, GEAR_MPNS) for c in json.load(open(f)).values() if c}
    codes |= adidas_photo_codes(open(PRODUCTS_TS, encoding="utf-8").read())
    codes |= {norm(c) for c in re.findall(r"\b(?:[A-Z]{2}\d{4}(?:-\d{3})?|\d{6}-\d{2})\b", open(os.path.join(DATA, "boots.ts"), encoding="utf-8").read())}
    return {c for c in codes if len(c) >= 5}


def adidas_photo_codes(src):
    """adidas CL/MX/CO/ES mandan un código interno en el feed; el de fabricante va en la foto ("..._KD1519_21_model.jpg")."""
    return set(re.findall(r"assets\.adidas\.com[^\"\s]*?_([A-Z]{2}\d{4})_", src))


def main(argv):
    only = argv[argv.index("--only") + 1] if "--only" in argv else None
    limit = int(argv[argv.index("--limit") + 1]) if "--limit" in argv else None
    ours = our_codes()
    jobs = {s: (snap, lambda dom=dom, qs=qs: fetch_vtex(dom, qs, ours)) for s, (dom, qs, snap) in VTEX.items()}
    jobs["Open Sports"] = ("OPENSPORTS_AR.json", fetch_opensports)
    jobs["Sporting"] = ("SPORTING_AR.json", lambda: fetch_sporting(ours, limit))
    jobs |= {s: (snap, lambda dom=dom: fetch_dabra(dom, ours, limit)) for s, (dom, snap) in DABRA.items()}

    def run(store):
        snap, fetch = jobs[store]
        try:
            items = fetch()
            if not items:
                raise ValueError("respuesta vacía")
        except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError) as e:  # HTTPError incluido
            print(f"vtex_ar_feed: {store} falló ({e}), no se escribe; queda el snapshot anterior")
            return 1
        out = os.path.join(FEEDS, snap)
        os.makedirs(FEEDS, exist_ok=True)
        json.dump({"fetched_at": time.strftime("%Y-%m-%d"), "items": items}, open(out + ".tmp", "w"), ensure_ascii=False)
        os.replace(out + ".tmp", out)
        print(f"vtex_ar_feed: {store} {len(items)} productos ({sum(i['inStock'] for i in items.values())} en stock) -> {out}")
        return 0

    # Cada tienda es otro servidor: a la vez, cada una con su propia pausa.
    with cf.ThreadPoolExecutor(len(jobs)) as ex:
        return max(ex.map(run, [s for s in jobs if not only or s == only]))


def _test():
    p = {"productReference": "jm5900", "brand": "ADIDAS", "productName": "Camiseta", "link": "L",
         "items": [{"name": "Camiseta XL", "sellers": [{"commertialOffer": {"AvailableQuantity": 5, "Price": 100.0}}]},
                   {"name": "Camiseta S", "sellers": [{"commertialOffer": {"AvailableQuantity": 0, "Price": 90.0}}]}]}
    d = parse(p)
    assert d == dict(mpn="JM5900", brand="adidas", name="Camiseta", price=100.0, inStock=True, url="L", sizes=["XL"]), d
    assert parse({**p, "brand": "River Plate"})["brand"] == ""
    assert adidas_photo_codes('x assets.adidas.com%2Fa%2FCamiseta_Visitante_KD1519_21_model.jpg&k "') == {"KD1519"}
    assert norm("HQ7017-101") == norm("hq7017101")
    li = ('<li class="item product product-item"><a class="product-item-link" href="https://x/botines-puma-ultra-108900-01.html"> Botines Puma Ultra </a>'
          '<span data-price-amount="150000" data-price-type="finalPrice"></span>"options":[{"id":"1","label":"41,5","products":["9"]},{"id":"2","label":"42","products":[]}]')
    assert parse_opensports(li)["10890001"] == dict(mpn="10890001", brand="puma", name="Botines Puma Ultra", price=150000.0,
                                                    inStock=True, url="https://x/botines-puma-ultra-108900-01.html", sizes=["41,5"])
    assert "KI3743" in parse_opensports(li.replace("puma-ultra-108900-01", "adidas-adipower-4-ki3743"))
    tile = '<div class="product" data-pid="NIHJ4564-600">\n<a class="link" href="/b/NIHJ4564-600.html" title="B">Botines &aacute;</a><span class="sales">\n<span class="value" content="99999.00" />'
    assert parse_dabra_list(tile, "d")["HJ4564600"]["url"] == "https://d/b/NIHJ4564-600.html"
    assert dabra_sizes('"attributeId":"size","values":[{"displayValue":"39","selectable":false},{"displayValue":"41.5","selectable":true}]') == ["41.5"]
    assert sporting_code("https://x/camiseta-boca-6jj4281-000/p", {"JJ4281"}) == "JJ4281"
    assert sporting_code("https://x/botin-10871305-000/p", {"10871305"}) == "10871305"
    assert not sporting_code("https://x/jibbitz-c109361-c99/p", {"109361"})
    v = lambda s, st: {"size": s, "offers": {"price": 9, "availability": "https://schema.org/" + st}}
    pg = '<script type="application/ld+json">%s</script>' % json.dumps({"@type": "ProductGroup", "@id": "U", "name": "B ", "brand": {"name": "ADIDAS"}, "hasVariant": [v("40", "OutOfStock"), v("41", "InStock")]})
    assert parse_sporting(pg, "JJ4281") == dict(mpn="JJ4281", brand="adidas", name="B", inStock=True, url="U", price=9.0, sizes=["41"])
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        _test()
    else:
        sys.exit(main(sys.argv[1:]))
