#!/usr/bin/env python3
"""Aplica un refresco de Nike CL / Nike AR / Puma AR (Soicos) hecho en Chrome.

Por qué (2026-12-11): esas tres tiendas cortan cualquier descarga automática
(Cloudflare en nike.cl / nike.com.ar, Akamai en ar.puma.com), así que el scan
headless se las salteaba todas las noches desde agosto ("Soicos skipped") y
141 ofertas quedaron con precio/stock de agosto. Además ar.puma.com empezó a
exigir ?color=XX en la URL: sin él da 502, o sea que los 47 enlaces de Puma
llevaban al visitante a una página de error.

Cómo se juntan los datos (sesión con claude-in-chrome, ~5 min, ver README
"Soicos"): en una pestaña de nike.cl / nike.com.ar se llama, desde la propia
página, /api/catalog_system/pub/products/search/<slug>/p (VTEX) por cada
oferta, y si no aparece /api/catalog_system/pub/products/search?ft=<código>
(la URL cambió); en ar.puma.com se pide /pd/x/<id>.html?color=<cc> y se lee
el JSON-LD (precio, URL canónica) y los variants "orderable" de ese color.
Se guarda en un JSON:
    {"NikeCL": {"<código>": 0 | [nueva_ruta|0, "T1|T2", precio]},
     "NikeAR": {...igual...},
     "PumaAR": {"<id>": 0 | [ruta_canónica, precio, "T1|T2"]}}
(0 = agotado o retirado; tallas vacías = agotado).

Qué hace: camisetas (products.ts) -> precio/tallas/stock/URL; botas
(browserMinedBootProducts en boots.ts, sin campo de stock) -> precio/URL, y
saca la oferta si está agotada (y la ficha si se queda sin ofertas). Escribe
SOICOS_VERIFIED con la fecha de hoy en cada tienda leída entera: refresh_offers.py pone inStock:false a
las camisetas y boots.ts deja de publicar estas botas si pasan más de
SOICOS_MAX_DAYS sin un refresco así.

Uso: python3 soicos_apply.py datos.json [--apply]
"""
import datetime, json, os, re, sys
from urllib.parse import quote, unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refresh_offers import ADULT_MAP, LINE_RE, apply_new, sort_sizes

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PRODUCTS_TS = os.path.join(REPO, "src", "data", "products.ts")
BOOTS_TS = os.path.join(REPO, "src", "data", "boots.ts")
DOM = {"NikeCL": "https://www.nike.cl", "NikeAR": "https://www.nike.com.ar", "PumaAR": "https://ar.puma.com"}
PID = {"NikeCL": 14271, "NikeAR": 14661, "PumaAR": 14084}
TODAY = datetime.date.today().isoformat()


def target(url):
    return unquote(re.search(r"dl=([^&\"]+)", url).group(1)) if "dl=" in url else url


def key_of(store, dest):
    if store == "PumaAR":
        return re.search(r"/(\d+)\.html", dest).group(1)
    return re.search(r"([a-z]{2}\d{4}-\d{3})", dest.lower()).group(1)


def resolve(data, store, dest, image):
    """-> None (sin dato), {"stock": "false"} o {"stock": "true", price, sizes, url}."""
    r = data.get(store, {}).get(key_of(store, dest))
    if r is None:
        return None
    if not r:
        return {"stock": "false"}
    if store == "PumaAR":
        path, price, sizes = r
        color = re.search(r"/global/\d+/(\d+)/", image or "")
        new_dest = f"{DOM[store]}{path}?color={color.group(1) if color else '01'}"
    else:
        moved, sizes, price = r
        new_dest = f"{DOM[store]}{moved}" if moved else dest
    sizes = [s for s in sizes.split("|") if s]
    if not sizes:
        return {"stock": "false"}
    url = f"https://ad.soicos.com/sclick?aid=56058&pid={PID[store]}&dl={quote(new_dest, safe='')}"
    return {"stock": "true", "price": float(price), "sizes": sizes, "url": url}


def jerseys(data, stats):
    lines = open(PRODUCTS_TS, encoding="utf-8").read().split("\n")
    for i, ln in enumerate(lines):
        m = LINE_RE.match(ln)
        if not m or m["store"] not in DOM:
            continue
        image = re.search(r'imageUrl: "([^"]*)"', ln).group(1)
        new = resolve(data, m["store"], target(m["url"]), image)
        if new is None:
            stats[f"sin_dato_{m['store']}"] += 1
            continue
        if new.get("sizes"):
            new["sizes"] = sort_sizes([ADULT_MAP.get(s.upper(), s) for s in new["sizes"]])
        lines[i] = apply_new(m, new)
        stats["camisetas_en_stock" if new["stock"] == "true" else "camisetas_agotadas"] += 1
    return "\n".join(lines)


OFFER_RE = re.compile(r'      \{\n        store: "(NikeCL|NikeAR|PumaAR)",\n.*?\n      \},\n', re.S)
PRODUCT_RE = re.compile(r"  \{\n    id: .*?\n  \},\n", re.S)


def boots(data, stats):
    src = open(BOOTS_TS, encoding="utf-8").read()
    a = src.index("const browserMinedBootProducts: BootProduct[] = [\n")
    b = src.index("\n];\n", a) + 1
    head, sec, tail = src[:a], src[a:b], src[b:]

    def fix_offer(m):
        block, store = m.group(0), m.group(1)
        url = re.search(r'url: "([^"]+)"', block).group(1)
        image = (re.search(r'imageUrl: "([^"]*)"', block) or [None, ""])[1]
        new = resolve(data, store, target(url), image)
        if new is None:
            stats[f"sin_dato_{store}"] += 1
            return block
        if new["stock"] == "false":
            stats["botas_retiradas"] += 1
            return ""
        stats["botas_en_stock"] += 1
        block = re.sub(r"price: [\d.]+,", f"price: {new['price']:.1f},", block, count=1)
        return block.replace(f'url: "{url}"', f'url: "{new["url"]}"')

    def fix_product(m):
        p = OFFER_RE.sub(fix_offer, m.group(0))
        if "store:" not in p:
            stats["fichas_botas_quitadas"] += 1
            return ""
        return p

    sec = PRODUCT_RE.sub(fix_product, sec)
    # Solo sella la tienda leída entera: con una oferta sin dato, su fecha no se mueve.
    for s in data:
        if not stats[f"sin_dato_{s}"]:
            head, n = re.subn(rf'(SOICOS_VERIFIED: .*?\b{s}: )"[\d-]+"', rf'\g<1>"{TODAY}"', head)
            assert n == 1, s
    return head + sec + tail


def main(path, do_apply):
    data = json.load(open(path))
    stats = dict(camisetas_en_stock=0, camisetas_agotadas=0, botas_en_stock=0, botas_retiradas=0,
                 fichas_botas_quitadas=0, **{f"sin_dato_{s}": 0 for s in DOM})
    p, b = jerseys(data, stats), boots(data, stats)
    print(json.dumps(stats, ensure_ascii=False))
    if do_apply:
        open(PRODUCTS_TS, "w", encoding="utf-8").write(p)
        open(BOOTS_TS, "w", encoding="utf-8").write(b)
    else:
        print("(ensayo: --apply para escribir)")


if __name__ == "__main__":
    main(sys.argv[1], "--apply" in sys.argv)
