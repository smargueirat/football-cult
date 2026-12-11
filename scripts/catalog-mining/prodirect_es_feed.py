#!/usr/bin/env python3
"""Pro:Direct España (prodirectsport.es) -> CSV con la forma de un feed de Awin.

Por qué existe (2026-09-29): Pro:Direct no tiene feed de afiliados que podamos
bajar, pero es una tienda Shopify abierta, y el enlace directo lo monetiza
Skimlinks al clic. Se integró a mano el 29-09 (142 ofertas, la opción oficial
más barata en 34 fichas); esto lo deja semanal para que no se quede viejo.

Tres trampas de Shopify, todas medidas ese día:
- /products.json corta en page*limit <= 25.000 y ordena por título con las
  mayúsculas primero: todo lo que empieza con "adidas" queda FUERA. Por eso se
  parte del sitemap (sitemap_products_N.xml), que lista los 31.500 productos.
- /products/<handle>.json no dice qué talle hay en stock; .js sí (precio en
  céntimos).
- Algunas "Segunda equipación" son de calentamiento según la DESCRIPCIÓN
  (Argelia): se descartan si la descripción dice prepartido y el título no.

Envío: 3,62 EUR estándar a ES/IT/FR/DE, medido con el estimador de Shopify.
Diario desde 2026-12-11 (antes semanal): ~2 min, ver main().

Uso: python3 -u prodirect_es_feed.py /tmp/feeds/PRODIRECT_ES.csv
     python3 -u prodirect_es_feed.py --uk /tmp/feeds/PRODIRECT_UK.csv
Después va por el camino de siempre: pick.py -> split_picks.py -> refresh.py /
gen_new_teams.py con tienda "Pro:Direct ES" y moneda EUR (o, con --uk,
"Pro:Direct Soccer" y GBP).

--uk (2026-09-30): la web de Reino Unido (prodirectsport.com) es OTRA tienda,
en libras, y no envía ni a la UE ni a EE.UU.: sirve para los visitantes de
Reino Unido. Envío estándar a Reino Unido 4,99 GBP. Los títulos vienen en
inglés, que pick.py ya entiende.
"""
import csv, os, re, shutil, sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import extract
import shopify_feed_to_csv as shop
from shopify_feed_to_csv import parse_size

SITES = {"es": ("www.prodirectsport.es", "3.62"), "uk": ("www.prodirectsport.com", "4.99")}
DOM, SHIP = SITES["es"]
KIT = re.compile(r"\b(shirt|jersey|camiseta)\b")
BAD = re.compile(r"\b(t shirt|tee|training|pre match|prematch|warm up|gk|goalkeeper|polo|base layer|baselayer|"
                 r"rugby|cricket|tennis|running|baby|infant|kids|junior|youth|womens|women|ls)\b")
# Temporada actual y la que viene, en las formas que usan los handles.
CURRENT = re.compile(r"2025-26|2026-27|25-26|26-27|-2026-|-26-")
PREMATCH = re.compile(r"pre.?partido|pre.?match")


STATE_DIR = os.path.expanduser("~/.local/state/fc-feeds")  # fuera de /tmp (tmpfs, se vacía al reiniciar)


def main(out_path):
    """Desde 2026-12-11 sale de la colección football-kits por products.json
    (~50 pedidos de 250, con caché compartido con refresh_offers.py) en vez de
    un .js por camiseta (~820 pedidos): desde noviembre Pro:Direct cortaba con
    429 a los ~100 .js y el CSV semanal no se renovaba (ES 02-12, UK 29-11)."""
    teams = extract.team_re_all()
    cat = shop.catalog(DOM, "football-kits", cache_h=20)
    if cat is None or len(cat) < 1000:
        sys.exit(f"football-kits: {'falló' if cat is None else f'solo {len(cat)} productos'}: no piso {out_path}")
    keep = [p for p in cat
            if KIT.search(p["handle"].replace("-", " ")) and not BAD.search(p["handle"].replace("-", " "))
            and CURRENT.search(p["handle"]) and extract.match_team(p["handle"].replace("-", " "), teams)]
    print(f"football-kits: {len(cat)} productos, {len(keep)} camisetas de adulto de temporada actual de equipos nuestros", flush=True)

    tmp = out_path + ".tmp"  # se publica con os.replace al final: nunca queda un CSV a medias
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["product_name", "price", "delivery_cost", "custom_1",
                                          "aw_deep_link", "aw_image_url", "brand"])
        w.writeheader()
        ok = rows = 0
        for p in keep:
            desc = re.sub(r"<[^>]+>", " ", p.get("body_html") or "").lower()
            if PREMATCH.search(desc) and not PREMATCH.search(p["title"].lower()):
                continue
            img = (p.get("images") or [{}])[0].get("src", "")
            if img.startswith("//"):
                img = "https:" + img
            url = f"https://{DOM}/products/{p['handle']}"
            for v in p.get("variants", []):
                if v.get("available"):
                    w.writerow({"product_name": p["title"], "price": f"{float(v['price']):.2f}",
                                "delivery_cost": SHIP, "custom_1": parse_size(v.get("option1")),
                                "aw_deep_link": url, "aw_image_url": img, "brand": p.get("vendor", "")})
                    rows += 1
            ok += 1
    if rows < 50:
        os.remove(tmp)
        sys.exit(f"solo {rows} filas en stock: no piso {out_path}")
    os.replace(tmp, out_path)
    os.makedirs(STATE_DIR, exist_ok=True)
    shutil.copy2(out_path, STATE_DIR)  # download_feeds.py lo restaura si /tmp se vacía
    print(f"listo: {ok} productos, {rows} filas en stock -> {out_path}", flush=True)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--uk"]
    if "--uk" in sys.argv:
        DOM, SHIP = SITES["uk"]
    main(args[0] if args else f"/tmp/feeds/PRODIRECT_{'UK' if '--uk' in sys.argv else 'ES'}.csv")
