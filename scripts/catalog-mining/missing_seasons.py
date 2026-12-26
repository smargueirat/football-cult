#!/usr/bin/env python3
"""Camisetas de los feeds cuyo equipo + equipación + temporada NO tiene ficha.

pick.py se queda con un solo título por equipo|equipación y tienda, así que la
26/27 queda tapada si la tienda aún vende la 25/26 (y al revés). El 2026-12-26
salieron así Clermont, ES Tunis, Ipswich, Santos, Internacional y Tigres 26/27.
Solo LISTA: cada fila se revisa por foto antes de crear la ficha. Ruido
conocido: Subside titula "2026-2027" las selecciones que aquí son "2026".

Uso: python3 missing_seasons.py
"""
import csv, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from extract import SIZE_MAP, analyze
from refresh import split_blocks
from split_picks import explicit_season, season_end_year

csv.field_size_limit(10**9)
FEED_DIR = os.environ.get("FEED_DIR", "/tmp/feeds")
GOOGLE = ("title", "size", "image_link")
AWIN = ("product_name", "custom_1", "aw_image_url")
FASHION = ("product_name", "Fashion:size", "aw_image_url")
FEEDS = {
    "FOOTSTORE_ES": AWIN, "SPORTISGOOD_ES": AWIN, "FOOTSTORE_FR": GOOGLE, "SPORTISGOOD_FR": GOOGLE,
    "PLANETFOOT": GOOGLE, "UMBRO_UK": GOOGLE, "FORUMSPORT_jerseys": FASHION, "ADIDAS_ES": FASHION,
    "ADIDAS_PT": FASHION, "ADIDAS_CL": FASHION, "ADIDAS_MX": FASHION, "ADIDAS_CO": FASHION,
    "SUBSIDE_DE": ("product_name", None, "merchant_image_url"),
    **{f"RAKUTEN_{n}": AWIN for n in ("INTER", "SANTOS", "CRUZEIRO", "PST", "TIMAO")},
}


def on_file():
    src = open(os.path.join(HERE, "..", "..", "src", "data", "products.ts"), encoding="utf-8").read()
    have = set()
    for b in split_blocks(src)[1]:
        if "ageGroup:" in b:
            continue
        team, kit, season = (re.search(rf'{f}: "([^"]+)"', b).group(1) for f in ("teamKey", "typeKey", "season"))
        if kit == "retro":
            m = re.search(r'id: "[^"]*-retro-\d+-([a-z]+)', b)
            kit = m.group(1) if m else ""
        have.add((team, kit, season_end_year(season)))
    return have


def main():
    have, out = on_file(), {}
    for feed, (title_col, size_col, image_col) in FEEDS.items():
        path = os.path.join(FEED_DIR, feed + ".csv")
        if not os.path.exists(path):
            print(f"{feed}: sin feed"); continue
        google = title_col == "title"
        cands, _ = analyze(path, "sale_price" if google else "search_price", encoding="utf-8-sig",
                           link_col="aw_deep_link", image_col=image_col, title_col=title_col)
        for (team, kit), items in cands.items():
            if kit in ("training", "prematch"):
                continue
            for title, r, old, _ in items:
                season = explicit_season(title)
                if old or not season or (team, kit, season_end_year(season)) in have:
                    continue
                if r.get("in_stock") == "0" or r.get("availability") == "out_of_stock":
                    continue
                if re.match(r"muj|mul|wom|fem", r.get("Fashion:suitable_for") or "", re.I):
                    continue
                if feed in ("ADIDAS_ES", "ADIDAS_PT") and not re.search(r"tbol|utebol", r.get("custom_2") or "tbol", re.I):
                    continue  # rugby/balonmano de la misma selección
                size = SIZE_MAP.get((r.get(size_col) or "").upper().strip(" .")) if size_col else "?"
                if size:
                    price = (r.get("sale_price") or r.get("price")) if google else r["search_price"]
                    out.setdefault((team, kit, season, feed, title), [price, r[image_col], set()])[2].add(size)
    for (team, kit, season, feed, title), (price, image, sizes) in sorted(out.items()):
        print(f"{team}|{kit}|{season} {feed} {price} {','.join(sorted(sizes))} | {title} | {image}")


if __name__ == "__main__":
    main()
