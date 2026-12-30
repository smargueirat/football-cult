#!/usr/bin/env python3
"""Mapa URL de oferta -> EAN/GTIN real, leido de los feeds cacheados.

Por que un archivo aparte y no un campo en la oferta: products.ts esta al
borde del limite de complejidad de tipos de TypeScript, y sumarle un campo
opcional mas a las ofertas lo revienta con "Expression produces a union type
that is too complex to represent" (probado el 2026-09-28). Mismo motivo y
mismo patron que las bajadas de precio en src/lib/priceDrops.ts.

Para que sirve el GTIN: Google Merchant Center prioriza los articulos que lo
traen -- es como empareja el mismo producto entre comercios -- y a nosotros nos
da la unica forma FIABLE de saber que dos tiendas venden exactamente la misma
camiseta, sin depender del titulo ni de la foto.

Se apoya en que la URL guardada en products.ts es el mismo aw_deep_link que
publica el feed, asi que el cruce es exacto y no hay heuristica ninguna.

Uso: python3 update_gtins.py [dir_de_feeds]     (por defecto /tmp/feeds)
"""
import csv, json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "boots-mining"))
from refresh_boots import soicos_style

csv.field_size_limit(10**9)
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "src", "data")
# Camisetas, botas, guantes y balones. Ropa y entrenamiento quedan fuera a
# proposito: son casi 40.000 ofertas por talla de Foot-Store que triplicarian
# estos JSON (11 MB) y se cargan en cada ruta de servidor que arma JSON-LD.
CATALOGS = ["products", "boots", "gloves", "balls"]
# Solo para cruzar con tiendas sin comisión: van a GEAR_MPN, que la web no importa.
GEAR_CATALOGS = ["apparel", "training"]
GEAR_MPN = os.path.join(HERE, "..", "gear-mining", "gear_mpns.json")
OUT = os.path.join(HERE, "..", "..", "src", "data", "offerGtins.json")
OUT_MPN = os.path.join(HERE, "..", "..", "src", "data", "offerMpns.json")

# Codigo del fabricante (MPN): "KC3993", "784273-03", "100447.040". A
# diferencia del EAN, NO depende de la talla, que es lo que necesitamos: una
# ficha nuestra agrupa todas las tallas, y el EAN es de UNA sola. Algunos
# feeds (PlanetFoot) pegan la talla al final ("HR4607XS"); se le saca.
SIZE_TAIL = re.compile(r"(?<=[0-9A-Z])(XXS|XS|XXL|XL|2XL|3XL|4XL|S|M|L)$")


def strip_size(code):
    """"786214-22XL" es la 22 en XL, no la 2 en 2XL (2026-12-30)."""
    m = re.match(r"(\d{6}-?\d\d)(?:XXS|XS|XXL|XL|2XL|3XL|4XL|S|M|L)$", code)
    return m[1] if m else SIZE_TAIL.sub("", code)


# adidas manda en "mpn" un código interno ("GE758"); el de fabricante, el que
# sale en la etiqueta y en las demás tiendas ("KB2050"), va en el id del
# artículo ("KB2050-0003_S") y en la foto. Con el interno, adidas no coincidía
# con ninguna otra tienda y ese código salía en los títulos (2026-12-23).
ADIDAS_REAL = re.compile(r"^[A-Z]{2}\d{4}$")
VALID_MPN = re.compile(r"^[A-Z0-9][A-Z0-9.\-]{3,19}$")

# Nombre de la columna del GTIN por feed: NO se llama igual en todos.
# Verificado leyendo la cabecera real de cada CSV el 2026-09-28.
GTIN_COL = {
    "FANSJERSEYHUB": "gtin", "FOOTSTORE_ES": "ean", "FOOTSTORE_FR": "gtin",
    "SPORTISGOOD_ES": "ean", "SPORTISGOOD_FR": "gtin", "ADIDAS_ES": "ean",
    "ADIDAS_PT": "ean", "PLANETFOOT": "gtin", "FORUMSPORT_jerseys": "product_GTIN",
    "FORUMSPORT": "product_GTIN", "DECATHLONIE": "ean", "COMOFC": "gtin",
    "BSTN_IT": "ean", "BSTN_UK": "ean", "DEPORTEOUTLET": "ean",
    "GIGASPORT_DE": "ean", "GIGASPORT_CH": "ean", "GIGASPORT_FR": "ean",
    "CLOVIS_BR": "gtin", "PROSOCCER": "gtin",
    # Botas de adidas Chile y Reebok Alemania (cabecera verificada 2026-10-19).
    "ADIDAS_CL": "product_GTIN", "ADIDAS_MX": "product_GTIN", "ADIDAS_CO": "product_GTIN", "REEBOK_DE": "product_GTIN",
    "REEBOK_UK": "product_GTIN",  # misma cabecera que DE (2026-10-25)
    "futbolemotion_feed": "GTIN",  # TradeTracker: separado por ";", código en "MPN" (2026-12-28)
    "SUBSIDE_DE": "ean",  # casi siempre vacío en camisetas; el mpn sí viene (2026-12-03)
}
LINK_COLS = ["aw_deep_link", "aw_product_link", "link", "productURL"]
# Un EAN/GTIN valido es numerico de 8, 12, 13 o 14 digitos. Los feeds meten de
# todo en esa columna (SKUs internos, cadenas vacias, "0"), y mandarle a Google
# un identificador invalido es peor que no mandar ninguno.
VALID = re.compile(r"^\d{8}$|^\d{12,14}$")


def check_digit_ok(g):
    """Digito de control GS1: pesos 3,1,3,1... desde la derecha (sin el control)."""
    t = sum(int(c) * (3 if i % 2 == 0 else 1) for i, c in enumerate(reversed(g[:-1])))
    return (10 - t % 10) % 10 == int(g[-1])


def main(feed_dir="/tmp/feeds"):
    wanted = set()
    for name in CATALOGS:
        with open(os.path.join(DATA, name + ".ts"), encoding="utf-8") as fh:
            wanted |= set(re.findall(r'url: "([^"]+)"', fh.read()))
    print(f"URLs de oferta en el catalogo: {len(wanted)}")
    gear = set()
    for name in GEAR_CATALOGS:
        with open(os.path.join(DATA, name + ".ts"), encoding="utf-8") as fh:
            gear |= set(re.findall(r'url: "([^"]+)"', fh.read()))

    out, rejected = {}, 0
    mpns = {}
    for name, col in sorted(GTIN_COL.items()):
        path = os.path.join(feed_dir, f"{name}.csv")
        if not os.path.exists(path):
            continue
        hit = 0
        with open(path, encoding="utf-8-sig", errors="replace") as fh:
            rd = csv.DictReader(fh, delimiter=";" if name == "futbolemotion_feed" else ",")
            if not rd.fieldnames or col not in rd.fieldnames:
                print(f"{name:20} sin columna {col!r}, se saltea")
                continue
            link_col = next((c for c in LINK_COLS if c in rd.fieldnames), None)
            if not link_col:
                print(f"{name:20} sin columna de enlace, se saltea")
                continue
            for r in rd:
                url = (r.get(link_col) or "").strip()
                if url not in wanted and url not in gear:
                    continue
                mpn = (r.get("mpn") or r.get("MPN") or "").strip().upper()
                if name.startswith("ADIDAS_"):
                    real = (r.get("merchant_product_id") or r.get("id") or "").upper().split("-")[0]
                    mpn = real if ADIDAS_REAL.match(real) else ""
                mpn = strip_size(mpn)
                if VALID_MPN.match(mpn):
                    mpns[url] = mpn
                if url not in wanted:
                    continue
                g = (r.get(col) or "").strip().lstrip("'")
                if not g:
                    continue
                if not (VALID.match(g) and check_digit_ok(g)):
                    rejected += 1
                    continue
                out[url] = g
                hit += 1
        print(f"{name:20} {hit:6} ofertas del catalogo con GTIN")

    prev = {}
    if os.path.exists(OUT):
        prev = json.load(open(OUT, encoding="utf-8"))
    # Se conserva lo anterior: un producto que hoy no esta en el feed (agotado,
    # delistado) no deberia perder su identificador, es del fabricante y no
    # cambia. Solo desaparece si la oferta se borra del catalogo.
    merged = {k: v for k, v in {**prev, **out}.items() if k in wanted}
    json.dump(dict(sorted(merged.items())), open(OUT, "w", encoding="utf-8"),
              ensure_ascii=False, indent=0)
    print(f"\nofertas con GTIN: {len(merged)} de {len(wanted)} "
          f"({100*len(merged)/max(1,len(wanted)):.1f}%)  descartados por formato: {rejected}")
    print(f"-> {OUT}")

    prev_m = json.load(open(OUT_MPN, encoding="utf-8")) if os.path.exists(OUT_MPN) else {}
    merged_m = {k: v for k, v in {**prev_m, **mpns}.items() if k in wanted}
    # Nike CL/AR y Puma AR (sin feed) llevan el código en la propia URL.
    merged_m.update({u: c for u in wanted if "ad.soicos.com" in u and (c := soicos_style(u))})
    # Ofertas de adidas que ya no están en el feed y guardan el código interno: el de la foto, o ninguno.
    for name in CATALOGS:
        with open(os.path.join(DATA, name + ".ts"), encoding="utf-8") as fh:
            for url, rest in re.findall(r'store: "Adidas[A-Z]{2}",(?:(?!store: ).)*?url: "([^"]+)"((?:(?!store: ).)*)', fh.read(), re.S):
                if url in merged_m and not ADIDAS_REAL.match(merged_m[url]):
                    photo = re.search(r"assets\.adidas\.com[^\"\s]*?_([A-Z]{2}\d{4})_", rest)
                    if photo:
                        merged_m[url] = photo[1]
                    else:
                        del merged_m[url]
    json.dump(dict(sorted(merged_m.items())), open(OUT_MPN, "w", encoding="utf-8"),
              ensure_ascii=False, indent=0)
    print(f"ofertas con codigo del fabricante: {len(merged_m)} -> {OUT_MPN}")
    prev_g = json.load(open(GEAR_MPN, encoding="utf-8")) if os.path.exists(GEAR_MPN) else {}
    merged_g = {k: v for k, v in {**prev_g, **mpns}.items() if k in gear}
    json.dump(dict(sorted(merged_g.items())), open(GEAR_MPN, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"ropa y entrenamiento con codigo: {len(merged_g)} de {len(gear)} -> {GEAR_MPN}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/feeds")
