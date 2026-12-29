#!/usr/bin/env python3
"""Camisetas de Futbol Factory (TradeTracker, 3,5 %) -> fichas que ya existen, por código de fabricante.

2026-12-29: solo 78 de sus ~440 camisetas de club y selección estaban puestas (a mano, por título).
Mismas reglas que las tiendas sin comisión (attach() de attach_nocommission.py: un código, una ficha, misma
marca, mismo equipo), pero sin borrar nada: el precio, el stock y las tallas de cada noche los pone
refresh_offers.py. Las tallas salen de futbolfactory_feed.py; sin ellas no se cuelga.
Las camisetas con dorsal comparten el código con la lisa: fuera si algo sigue a la temporada.

Uso: python3 scripts/catalog-mining/attach_futbolfactory.py [--apply] [-v]
"""
import json, os, re, sys

import futbolfactory_feed as ff
import attach_nocommission as nc
from mine_futbolemotion_jerseys import SEASON_TOKEN
from refresh_offers import size_of, tt_key

STORE = "Futbol Factory"
CATS = {"Camisetas de clubs", "Camisetas de selecciones", "Camiseta de entrenamiento", "Camiseta para porteros"}
TAIL_OK = re.compile(r"^(?:\s|authentic|match|pre-?match|stadium|training|tr|strike|academy|tiro|travel|portero|manga|larga|corta|pro|vapor|elite|ucl|mujer)*$", re.I)


def plain(name):
    """False si después de la temporada va un nombre ("... 2026/2027 Lookman")."""
    m = list(SEASON_TOKEN.finditer(name))
    return bool(m) and bool(TAIL_OK.match(re.sub(r"^\s*/?\s*", "", name[m[-1].end():])))


def items(src):
    have = {tt_key(u) for u in re.findall(r'store: "Futbol Factory".*?url: "([^"]+)"', src)}
    snap, out, skipped = ff.load(), {}, 0
    for r in ff.rows() if snap else ():
        s = snap.get(r["sku"])
        if r["categories"] not in CATS or not s or tt_key(r["productURL"]) in have:
            continue
        if not plain(r["name"]):
            skipped += 1
            continue
        sizes = [x for a, eq, _ in s["sizes"] if (x := ff.ages(eq) or size_of(a))]
        code = nc.norm(r["MPN"])
        it = dict(name=r["name"].strip(), brand=r["brand"], price=ff.price_of(r), url=r["productURL"], sizes=sizes, inStock=bool(sizes), mpn=r["MPN"])
        if code not in out or it["price"] < out[code]["price"]:
            out[code] = it
    print(f"attach_futbolfactory: {len(out)} camisetas lisas, {skipped} con dorsal o texto raro")
    return out


def main(argv):
    src = open(nc.PRODUCTS_TS, encoding="utf-8").read()
    nc.STORES[STORE] = (None, "EUR", lambda p: float(ff.shipping(p)))
    out, stats = nc.attach(src, nc.load_json(nc.MPNS, {}), {STORE: items(src)}, "-v" in argv, wipe=False)
    print("attach_futbolfactory:", json.dumps(stats, ensure_ascii=False))
    if "--apply" not in argv or out == src:
        return 0
    ok, msg = nc.js_ok(out)
    if not ok:
        print(f"ERROR: products.ts quedaría roto, no se escribe: {msg}")
        return 1
    open(nc.PRODUCTS_TS + ".tmp", "w", encoding="utf-8").write(out)
    os.replace(nc.PRODUCTS_TS + ".tmp", nc.PRODUCTS_TS)
    print(f"products.ts escrito ({msg} fichas)")
    return 0


if __name__ == "__main__":
    assert plain("Camiseta 2ª Ajax 2026/2027") and plain("Camiseta 1ª FC Barcelona 2026/2027 Match") and not plain("Camiseta 1ª Atlético de Madrid 2026/2027 Lookman")
    sys.exit(main(sys.argv[1:]))
