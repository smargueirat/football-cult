#!/usr/bin/env python3
"""Convierte un feed TradeTracker (';'-delimited, esquema propio) a un CSV
estandar (','-delimited) para que extract.py/pick.py/pick_no_size.py (que
asumen csv.DictReader por defecto, sin parametro de delimitador) lo lean
sin cambios -- mismo espiritu que rakuten_convert.py para el feed FTP de
Rakuten. No inventa columnas: solo re-escribe el delimitador.

Uso: python3 tradetracker_convert.py <in.csv ';'-delim> <out.csv ','-delim>
"""
import csv, re, sys

csv.field_size_limit(10**9)

def convert(src, dst):
    with open(src, newline="", encoding="utf-8", errors="replace") as f_in:
        rows = list(csv.DictReader(f_in, delimiter=";"))
    for r in rows:
        # Futbol Factory titula igual la de adulto y la de niño ("Camiseta Arsenal FC 2026/2027"):
        # solo la URL lo dice. 30 de niño estaban en fichas de adulto (2026-12-30).
        if re.search(r"-(nino|nina|bebe|junior)-", r.get("productURL") or "") and not re.search(r"ni[ñn]|\bjr\b|junior|beb", r.get("name") or "", re.I):
            r["name"] += " Niño"
    with open(dst, "w", newline="", encoding="utf-8") as f_out:
        w = csv.DictWriter(f_out, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    return len(rows)

if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    n = convert(src, dst)
    print(f"{n} rows -> {dst}")
