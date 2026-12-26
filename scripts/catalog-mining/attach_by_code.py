#!/usr/bin/env python3
"""Ofertas de tiendas YA conectadas que pick.py nunca llega a ver, por código de fabricante.

Por qué (2026-12-26): pick.py se queda con UN título por equipo|equipación y
tienda. Si la tienda vende además la 25/26, la authentic o la de mujer, la
camiseta que falta en la ficha queda tapada; y si el título no nombra al equipo
("Maillot Domicile OL 2026/27") no se ve nunca. Ese día faltaban ~170 ofertas en
stock de Foot-Store, Sport is Good, ForumSport y adidas en fichas existentes.

Solo mira fichas de adulto no retro, equipaciones de partido (en training y
prematch las fichas mezclan colores, y en portero local y visitante: esas, a mano), y exige el mismo código que
otra oferta de la ficha (offerMpns.json), 2+ tallas y que ni la temporada ni la
equipación del título la contradigan.

Uso: python3 attach_by_code.py [--apply]     (sin --apply solo lista)
"""
import collections, csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from extract import KIDS_SIGNAL_RE, SIZE_MAP, WOMEN_SIGNAL_RE, type_re_all
from manual_exclusions import is_manually_excluded
from refresh import split_blocks
from split_picks import explicit_season, seasons_equivalent

csv.field_size_limit(10**9)
DATA = os.path.join(HERE, "..", "..", "src", "data")
FEED_DIR = os.environ.get("FEED_DIR", "/tmp/feeds")
ORDER = ["XS", "S", "M", "L", "XL", "XXL", "3XL", "4XL"]
KITS = {"home", "away", "third", "fourth"}  # goalkeeper no: la ficha mezcla el de local y el de visitante
# tienda -> (feed, columna de talla, moneda); talla "size" = esquema Google
FEEDS = {
    "FootStoreES": ("FOOTSTORE_ES", "custom_1", "EUR"), "SportIsGoodES": ("SPORTISGOOD_ES", "custom_1", "EUR"),
    "FootStoreFR": ("FOOTSTORE_FR", "size", "EUR"), "SportIsGoodFR": ("SPORTISGOOD_FR", "size", "EUR"),
    "ForumSport": ("FORUMSPORT_jerseys", "Fashion:size", "EUR"),
    "BSTNIT": ("BSTN_IT", "Fashion:size", "EUR"), "BSTNUK": ("BSTN_UK", "Fashion:size", "GBP"),
    "AdidasES": ("ADIDAS_ES", "Fashion:size", "EUR"), "AdidasPT": ("ADIDAS_PT", "Fashion:size", "EUR"),
    "AdidasCL": ("ADIDAS_CL", "Fashion:size", "CLP"), "AdidasMX": ("ADIDAS_MX", "Fashion:size", "MXN"),
    "AdidasCO": ("ADIDAS_CO", "Fashion:size", "COP"),
    "Subside Sports": ("SUBSIDE_DE", None, "EUR"),  # una fila por producto, sin talla
}
NOT_MEN = re.compile(r"ni[ñn]o|enfant|junior|femme|mujer|mulher|crian|\bkid|wom[ae]n", re.I)
OTHER = re.compile(r"manga larga|manches longues|long sleeve|t-shirt|\btee\b|polo|short|pantal|veste|chaqueta"
                   r"|authenti|aut[eé]ntic|jugador|jogador|oficial$|\bADV\b|aero-?fit|optionen|\d+ sterne|marley 10", re.I)


def norm(s):
    return re.sub(r"[^A-Z0-9]", "", (s or "").upper())


def num(s):
    m = re.search(r"\d+(?:[.,]\d+)?", s or "")
    return float(m.group(0).replace(",", ".")) if m else None


def codes_of(row, image):
    out = [norm(row.get("mpn"))]
    out += re.findall(r"_([A-Z]{2}\d{4})_", image)
    m = re.search(r"/(?:adidas|nike|puma|kappa|macron|hummel)[-_]([a-z0-9]+(?:-\d{2,3})?)(?=[-_])", image.replace("%2F", "/"))
    return out + ([norm(m.group(1))] if m else [])


def main(apply):
    path = os.path.join(DATA, "products.ts")
    head, blocks, tail = split_blocks(open(path, encoding="utf-8").read())
    src = "".join(blocks)
    mpns = json.load(open(os.path.join(DATA, "offerMpns.json"), encoding="utf-8"))
    types = type_re_all()
    by_code = collections.defaultdict(collections.Counter)  # código -> {bloque: nº de ofertas con él}
    for i, b in enumerate(blocks):
        if "ageGroup:" in b or re.search(r'typeKey: "(\w+)"', b).group(1) not in KITS:
            continue
        for u in re.findall(r'url: "([^"]*)"', b):
            c = norm(str(mpns.get(u, "")))
            if len(c) >= 6 and re.search(r"\d", c):
                by_code[c][i] += 1
    total = 0
    for store, (feed, size_col, cur) in FEEDS.items():
        fn, found = os.path.join(FEED_DIR, feed + ".csv"), {}
        if not os.path.exists(fn):
            print(f"{store}: sin feed"); continue
        google = size_col == "size"
        for r in csv.DictReader(open(fn, encoding="utf-8-sig", errors="replace")):
            title = (r.get("title") if google else r.get("product_name")) or ""
            image = (r.get("image_link") if google else r.get("aw_image_url")) or ""
            code = next((c for c in codes_of(r, image) if c in by_code), None)
            if not code or not image or r.get("in_stock") == "0" or r.get("availability") == "out_of_stock":
                continue
            if OTHER.search(title) or KIDS_SIGNAL_RE.search(title) or WOMEN_SIGNAL_RE.search(title) or \
                    NOT_MEN.search(f"{title} {r.get('Fashion:suitable_for')} {r.get('gender')}"):
                continue
            size = SIZE_MAP.get((r.get(size_col) or "").strip(" .").upper()) if size_col else None
            if size_col and not size:
                continue
            price = num(r.get("sale_price") or r.get("price")) if google else num(r.get("search_price"))
            if not price:
                continue
            ship = 10.0 if store == "Subside Sports" else num(r.get("shipping") if google else r.get("delivery_cost")) or 0.0
            m = re.match(r"adidas (.+?) \1", title)  # adidas MX/CO repite el título con la talla
            o = found.setdefault(code, {"title": m.group(1) if m else title.strip(), "price": price, "ship": ship,
                                        "image": r.get("merchant_image_url") if store == "Subside Sports" else image,
                                        "link": r["aw_deep_link"], "sizes": set()})
            o["sizes"].update([size] if size else ["S", "M", "L", "XL", "XXL"])
            if size == "M":
                o["link"] = r["aw_deep_link"]
        best = {}
        for code, o in found.items():
            if len(by_code[code]) != 1 or len(o["sizes"]) < 2 or o["link"] in src or is_manually_excluded(o["link"], o["image"]):
                continue
            i, votes = next(iter(by_code[code].items()))
            b = blocks[i]
            season, kit = re.search(r'season: "([^"]+)"', b).group(1), re.search(r'typeKey: "(\w+)"', b).group(1)
            said = explicit_season(o["title"])
            said_kit = next((k for k, p in types.items() if p.search(o["title"])), None)
            if f'store: "{store}"' in b or (said and said != season[:4] and not seasons_equivalent(said, season)) \
                    or (said_kit and said_kit != kit):
                continue
            if i not in best or (votes, -o["price"]) > best[i][0]:
                best[i] = ((votes, -o["price"]), code, o)
        for i, (_, code, o) in best.items():
            q = lambda s: s.replace("\\", "\\\\").replace('"', '\\"')
            sizes = ", ".join(f'"{s}"' for s in ORDER if s in o["sizes"])
            line = (f'      {{ store: "{store}", price: {o["price"]}, shipping: {o["ship"]}, currency: "{cur}", '
                    f'url: "{q(o["link"])}", title: "{q(o["title"])}", inStock: true, sizes: [{sizes}], imageUrl: "{q(o["image"])}" }},\n')
            blocks[i] = re.sub(r"(    \],\n  \},\n?)$", lambda m: line + m.group(1), blocks[i])
            total += 1
            print("+", re.search(r'id: "([^"]+)"', blocks[i]).group(1), store, code, o["price"], cur, "|", o["title"])
    print(f"attach_by_code: {total} ofertas {'añadidas' if apply else '(ensayo)'}")
    if apply and total:
        open(path, "w", encoding="utf-8").write(head + "".join(blocks) + tail)


if __name__ == "__main__":
    main("--apply" in sys.argv)
