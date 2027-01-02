#!/usr/bin/env python3
"""Pasada de camisetas de NIÑO sobre un feed Awin (adidas CL/MX/CO/ES/PT, FootStore ES,
Sport is Good ES, ForumSport).

pick_best() no sirve para niños: sus tallas son de letra (SIZE_MAP) y las de niño son edades ("9-10").
Esto usa analyze_kids() (misma señal que el resto de la minería de niños) y agrupa igual que pick_best:
un pick por (equipo, tipo) con el título más simple de la temporada más nueva, el precio más bajo
de sus filas y todas las edades. La inserción es la de siempre: gen_kids_teams.py para las fichas
nuevas, refresh.py --kids para sumar ofertas a las que ya existen.

2026-12-11: antes solo corría sobre adidas CL/MX/CO (columna Fashion:size), y el 82 % de las fichas de
niño de temporada actual tenía una sola tienda aunque FootStore ES, Sport is Good ES, adidas ES/PT y
ForumSport traen ~300 de esas camisetas en feeds que ya se bajan cada noche. Ahora la columna de talla
es un parámetro, las tallas se leen con refresh_offers.size_of() (altura "128", edad suelta "6 ans",
rango "9/10 ans") y se descartan estampados (N&N, "Messi", "#10") y camisetas de calentamiento.

Uso: python3 mine_kids_awin.py <feed.csv> <salida.json> [columna_talla=Fashion:size] [--season=2025]
"""
import atexit, csv, json, os, re, sys, tempfile
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract import analyze_kids
from pick import score
from refresh_offers import num, size_of, sort_sizes
from split_picks import explicit_season

MIN_SEASON = 2026  # subir cuando salgan las 27/28 (mayo-julio 2027)
AGE_RE = re.compile(r"^\d{1,2}-\d{1,2}$")
JUNIOR_RE = re.compile(r"^J(XS|S|M|L|XL)$", re.I)  # Umbro UK
NOT_THE_KIT_RE = re.compile(
    r"\bN&N\b|name\s*(?:&|and)\s*number|#\s?\d{1,2}\b|\bmessi\b|\bronaldo\b|aquecimento|calentamiento|"
    r"warm[\s-]?up|\bpolo\b|manga\s+(?:larga|comprida)|manches\s+longues|[ée]chauffement|long\s*sleeve|\bL/?S\b", re.I)


def season_rank(title):
    s = explicit_season(title) or ""
    if s[:4].isdigit():
        return int(s[:4])
    # adidas CL/MX/CO: "Selección Argentina 26 Niños" (año suelto de 2 cifras, misma ventana que is_old_season)
    m = re.search(r"\b(2[4-7])\b", title)
    return 2000 + int(m.group(1)) if m else 0


KIDS_TITLE_RE = re.compile(r"enfant|junior|\bkids?\b|niñ|infantil|criança", re.I)


def from_google(feed):
    """Feed Awin en esquema Google (FootStore/Sport is Good FR, ver download_feeds.GOOGLE) -> CSV
    temporal con las columnas Awin que lee analyze_kids; solo filas en stock de niño (SIG FR pesa ~3 GB)."""
    csv.field_size_limit(10**9)
    tmp = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8", newline="")
    atexit.register(os.unlink, tmp.name)  # /tmp es tmpfs con cuota: se llenó el 2027-01-02
    w = csv.writer(tmp)
    w.writerow(["product_name", "search_price", "delivery_cost", "aw_deep_link", "aw_image_url", "size"])
    for r in csv.DictReader(open(feed, encoding="utf-8-sig", errors="replace")):
        if r["availability"].strip().lower() in ("in_stock", "in stock") and KIDS_TITLE_RE.search(r["title"]):
            ship = re.search(r"([\d.]+)\s*[A-Z]{3}", r.get("shipping") or "")
            # "Short Sleeve Shirt" (Umbro) caía por el "short" de la lista de exclusión
            w.writerow([re.sub(r"\bshort sleeve ", "", r["title"], flags=re.I), num(r["sale_price"]) or num(r["price"]), ship.group(1) if ship else "",
                        r["aw_deep_link"], r["image_link"], r["size"]])
    tmp.close()
    return tmp.name


def main(feed, out, size_col="Fashion:size", season=None):
    if "aw_product_id" not in open(feed, encoding="utf-8-sig", errors="replace").readline():
        feed, size_col = from_google(feed), "size"
    cands, _ = analyze_kids(feed, "search_price", size_col=size_col)
    res = {}
    for (team, typ), items in cands.items():
        by_title = defaultdict(list)
        for title, r, old, _ in items:
            if not old and not NOT_THE_KIT_RE.search(title):
                by_title[title].append(r)
        if not by_title:
            continue
        newest = max(season_rank(t) for t in by_title)
        # Las fichas de niño genéricas no tienen temporada (una por equipo y tipo): solo
        # la camiseta vigente (26/27 o Mundial 2026), para no comparar contra la 25/26
        # en liquidación, que es otra camiseta. --season=2025 pide justo esa temporada,
        # para las fichas "-202526-kids" (van solo a la ficha de esa temporada).
        if season:
            newest = season
            if not any(season_rank(t) == season for t in by_title):
                continue
        elif newest < MIN_SEASON:
            continue
        title = min((t for t in by_title if season_rank(t) == newest), key=score)
        rows = [r for r in by_title[title] if AGE_RE.match(size_of(r.get(size_col))) or JUNIOR_RE.match((r.get(size_col) or "").strip())]
        if not rows:
            continue
        ages = {size_of(r.get(size_col)) for r in rows}
        rep = min(rows, key=lambda r: num(r["search_price"]) or 1e9)
        res[f"{team}|{typ}"] = {
            "title": title, "price": num(rep["search_price"]), "shipping": num(rep.get("delivery_cost")) or 0.0,
            "sizes": sort_sizes(ages), "link": rep["aw_deep_link"],
            "image": rep["aw_image_url"], "n_variants": len(rows),
        }
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(res)} picks de niño -> {out}")


if __name__ == "__main__":
    flags = [a for a in sys.argv[1:] if a.startswith("--season=")]
    main(*[a for a in sys.argv[1:4 + len(flags)] if a not in flags], season=int(flags[0][9:]) if flags else None)
