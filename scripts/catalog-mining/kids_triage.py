#!/usr/bin/env python3
"""Pasada de NIÑO de todas las tiendas con feed: corre mine_kids_awin.py en cada una y dice qué falta.

Solo lista (no escribe products.ts). Tres grupos:
  HIT  el código de fabricante de la foto ya está en UNA ficha de niño y a esa ficha le falta la tienda
       -> oferta segura.
  MIRAR el equipo y tipo tienen ficha de niño, pero no con ese código: suele ser otro color u otra
       temporada -> comparar foto (ficha nueva o descartar).
  NEW  no hay ficha de niño de ese equipo y tipo.
Descartar a ojo (visto 2026-12-28): sudaderas de medio cierre de entrenamiento, "Camiseta corta" (es el
short), "France 2026/27" de adidas con Caisse d'Épargne (balonmano), y local/visitante cambiados
(Sudáfrica KY2221 amarilla es la LOCAL aunque FootStore diga "Segunda").

Uso: python3 kids_triage.py <dir_salida> [--season=2025]     # escribe <dir>/<tienda>.json y <dir>/triage.json
"""
import collections, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from manual_exclusions import is_manually_excluded
from refresh import split_blocks

STORES = {"FootStoreES": ("FOOTSTORE_ES", "custom_1"), "FootStoreFR": ("FOOTSTORE_FR", None),
          "SportIsGoodES": ("SPORTISGOOD_ES", "custom_1"), "SportIsGoodFR": ("SPORTISGOOD_FR", None),
          "ForumSport": ("FORUMSPORT_jerseys", None), "AdidasES": ("ADIDAS_ES", None), "AdidasPT": ("ADIDAS_PT", None),
          "AdidasCL": ("ADIDAS_CL", None), "AdidasMX": ("ADIDAS_MX", None), "AdidasCO": ("ADIDAS_CO", None),
          "Umbro UK": ("UMBRO_UK", None)}
BRAND_CODE = re.compile(r"(?:adidas|nike|puma|kappa|macron|hummel|jordan|castore|mizuno|joma|errea|new-balance)"
                        r"[-_]([a-z0-9]+(?:-\d{2,4})?)(?=[-_.])")


def code(img):
    u = img.lower().replace("%2f", "/")
    m = BRAND_CODE.search(u.split("/")[-1]) or re.search(r"_([a-z]{2}\d{4})_", u)
    return m[1] if m and re.search(r"\d", m[1]) and len(m[1]) >= 6 else ""


def main(out, *flags):
    os.makedirs(out, exist_ok=True)
    src = open(os.path.join(HERE, "../../src/data/products.ts"), encoding="utf-8").read()
    field = lambda n, b: re.search(n + r': "([^"]+)"', b)[1]
    kids = collections.defaultdict(dict)
    for b in split_blocks(src)[1]:
        if 'ageGroup: "kids"' in b:
            kids[field("teamKey", b), field("typeKey", b)][field("id", b)] = b
    res = []
    for store, (feed, size) in STORES.items():
        path = os.path.join(out, store + ".json")
        subprocess.run([sys.executable, os.path.join(HERE, "mine_kids_awin.py"), f"/tmp/feeds/{feed}.csv", path,
                        *([size] if size else []), *flags], check=True)
        for key, d in json.load(open(path, encoding="utf-8")).items():
            if d["link"] in src or is_manually_excluded(d["link"], d["image"]):
                continue
            fichas, c = kids.get(tuple(key.split("|")), {}), code(d["image"])
            hit = [i for i, b in fichas.items() if c and c in b.lower()]
            if any(f'store: "{store}"' in fichas[i] for i in (hit or fichas)):
                continue
            group = "NEW" if not fichas else "HIT" if len(hit) == 1 else "MIRAR"
            res.append({"group": group, "store": store, "key": key, "code": c, "fichas": hit or list(fichas), "d": d})
    for r in sorted(res, key=lambda r: (r["group"], r["key"])):
        d = r["d"]
        print(r["group"], r["key"], r["store"], r["code"], d["price"], ",".join(d["sizes"]), "|", d["title"][:80], "|", *r["fichas"])
    json.dump(res, open(os.path.join(out, "triage.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:])
