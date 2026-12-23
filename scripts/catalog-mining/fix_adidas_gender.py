#!/usr/bin/env python3
"""Ofertas de adidas de mujer o niño metidas en fichas de hombre -> a su lugar.

adidas ES/PT titula IGUAL la camiseta de hombre, la de mujer y la de niño
("Camiseta primera equipación Real Madrid 26/27"); el sexo solo está en la
columna Fashion:suitable_for del feed, que la minería no miraba. El 2026-12-23
había 59 (la "adidas ES" del Real Madrid 25/26 y 26/27 de hombre era la de
mujer). Corre en daily_refresh.sh antes de refrescar precios:

  - si adidas vende hoy la de hombre (mismo título exacto, Hombre/Unisex adulto,
    o un código que otra tienda de la ficha ya tiene), la oferta pasa a ser esa;
  - la de mujer/niño va a la ficha que ya tiene su código, si esa tienda no
    está; si no hay ficha, se descarta.
Después, same_code(): el mismo código adidas en dos fichas del mismo equipo y
público es la misma camiseta ("calentamiento" en adidas ES, "prematch" en el
resto; "2026" y "2026/27"): sus ofertas se juntan donde ya hay más.
Al revés (ficha de mujer con "Hombre") no se toca: son las del equipo femenino.

Uso: python3 fix_adidas_gender.py [--apply] [--test]"""
import csv, json, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from refresh import split_blocks
from refresh_offers import FEED_DIR, FEEDS, PRODUCTS_TS, js_ok, load_json
from vtex_ar_feed import adidas_photo_codes

csv.field_size_limit(10**9)
MPNS = os.path.join(HERE, "..", "..", "src", "data", "offerMpns.json")
OFFER = re.compile(r'^      \{ store: "(Adidas[A-Z]{2})".*\n', re.M)
CODE = re.compile(r"^[A-Z]{2}\d{4}$")


def audience(row):
    g = (row.get("Fashion:suitable_for") or "").lower()
    if row.get("custom_1") == "Kids" or re.search(r"niñ|crian[çc]a|kids", g):
        return "kids"
    return "women" if re.search(r"mujer|mulher|^female", g) else "men" if re.search(r"hombre|homem|^male|unisex", g) else None


def fld(b, k):
    return (re.search(rf'\n    {k}: "([^"]*)"', b) or [0, None])[1]


def field(line, k):
    return (re.search(rf'{k}: "((?:[^"\\]|\\.)*)"', line) or [0, ""])[1]


def swap(line, row):
    """La misma oferta apuntando a otra fila del feed; precio y tallas los pone refresh_offers."""
    q = lambda s: json.dumps(s, ensure_ascii=False)
    for k, v in (("url", row["aw_deep_link"]), ("title", row["product_name"]), ("imageUrl", row["aw_image_url"])):
        line = re.sub(rf'{k}: "(?:[^"\\]|\\.)*"', lambda m: f"{k}: {q(v)}", line, count=1)
    return re.sub(r"price: [\d.]+", f'price: {float(row["search_price"])}', line, count=1)


def fix(src, rows_by_store, mpn_of):
    head, blocks, tail = split_blocks(src)
    codes = []
    for b in blocks:
        codes.append({c for u in re.findall(r'url: "([^"]+)"', b) if (c := mpn_of.get(u, "")) and CODE.match(c)} | adidas_photo_codes(b))
    by_code = defaultdict(set)
    for i, cs in enumerate(codes):
        for c in cs:
            by_code[c].add(i)
    log = []
    for i, b in enumerate(blocks):
        if (fld(b, "ageGroup") or "men") != "men":
            continue
        for m in list(OFFER.finditer(b)):
            line, store = m[0], m[1]
            rows = rows_by_store.get(store, {})
            row = rows.get("url", {}).get(field(line, "url"))
            who = row and audience(row)
            if who not in ("women", "kids"):
                continue
            code = row["merchant_product_id"].split("-")[0]
            men = [r for r in rows["name"].get(row["product_name"], []) if audience(r) == "men"]
            others = {c for u in re.findall(r'url: "([^"]+)"', b) if (c := mpn_of.get(u)) and c != code}
            men = men or [r for c in sorted(others) for r in rows["code"].get(c, []) if audience(r) == "men"]
            new = swap(line, men[0]) if men and f'"{men[0]["aw_deep_link"]}"' not in b else ""
            dest = [j for j in by_code[code] if j != i and fld(blocks[j], "ageGroup") == who and fld(blocks[j], "teamKey") == fld(b, "teamKey")]
            moved = ""
            if dest and f'store: "{store}"' not in blocks[dest[0]]:
                cut = blocks[dest[0]].rindex("    ],\n")
                blocks[dest[0]] = blocks[dest[0]][:cut] + line + blocks[dest[0]][cut:]
                moved = fld(blocks[dest[0]], "id")
            blocks[i] = blocks[i].replace(line, new, 1)
            log.append((fld(b, "id"), store, code, who, men[0]["merchant_product_id"].split("-")[0] if men else "-", moved or "-"))
    return head + "".join(blocks) + tail, log


def same_code(src, mpn_of):
    """Junta las ofertas de un código en la ficha que más tiene; en empate no toca. Devuelve también las fichas vaciadas -> destino."""
    head, blocks, tail = split_blocks(src)
    line_re = re.compile(r"^      \{ store: .*\n", re.M)
    where = defaultdict(lambda: defaultdict(list))
    for i, b in enumerate(blocks):
        for line in line_re.findall(b):
            c = mpn_of.get(field(line, "url"), "")
            if CODE.match(c):
                where[(c, fld(b, "teamKey"), fld(b, "ageGroup") or "men")][i].append(line)
    log, empty = [], {}
    for (code, _, _), at in sorted(where.items()):
        if len(at) != 2:
            continue
        (few, lf), (many, lm) = sorted(at.items(), key=lambda x: len(x[1]))
        if len(lf) == len(lm):
            continue
        have = {field(x, "store") for x in lm}
        for line in lf:
            blocks[few] = blocks[few].replace(line, "", 1)
            if field(line, "store") not in have:
                cut = blocks[many].rindex("    ],\n")
                blocks[many] = blocks[many][:cut] + line + blocks[many][cut:]
        log.append((code, fld(blocks[few], "id"), len(lf), fld(blocks[many], "id")))
        if not line_re.search(blocks[few]):
            empty[fld(blocks[few], "id")] = fld(blocks[many], "id")
            blocks[few] = ""
    return head + "".join(blocks) + tail, log, empty


def add_aliases(empty):
    """La URL de una ficha vaciada redirige a la que se quedó sus ofertas (como dedupe_same_url.py)."""
    path = os.path.join(os.path.dirname(PRODUCTS_TS), "productAliases.ts")
    s = open(path, encoding="utf-8").read()
    marker = "export const PRODUCT_ID_ALIASES: Record<string, string> = {\n"
    for k, v in empty.items():
        s = re.sub(rf'^  "{re.escape(k)}": .*\n', "", s, flags=re.M).replace(f': "{k}",', f': "{v}",')
    s = s.replace(marker, marker + "  // fix_adidas_gender.py: la misma camiseta (mismo código adidas) en dos fichas.\n" + "".join(f'  "{k}": "{v}",\n' for k, v in empty.items()), 1)
    open(path, "w", encoding="utf-8").write(s)


def load(store):
    path = os.path.join(FEED_DIR, FEEDS[store][0] + ".csv")
    out = {"url": {}, "name": defaultdict(list), "code": defaultdict(list)}
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        for r in csv.DictReader(f):
            out["url"][r["aw_deep_link"]] = r
            out["name"][r["product_name"]].append(r)
            out["code"][r["merchant_product_id"].split("-")[0]].append(r)
    return out


def _test():
    row = lambda u, code, g, name="Camiseta RM 26/27", age="Adult": {"aw_deep_link": u, "merchant_product_id": code + "-0001", "Fashion:suitable_for": g, "custom_1": age, "product_name": name, "aw_image_url": "img" + u, "search_price": "100.00"}
    rows = [row("w", "KC3989", "Mujer"), row("h", "KC3988", "Hombre"), row("w2", "KA0001", "Mulher", "Sola")]
    feed = {"url": {r["aw_deep_link"]: r for r in rows}, "name": defaultdict(list), "code": defaultdict(list)}
    for r in rows:
        feed["name"][r["product_name"]].append(r)
    of = lambda s, u: f'      {{ store: "{s}", price: 60, shipping: 0, currency: "EUR", url: "{u}", title: "t", inStock: true, sizes: ["M"], imageUrl: "i" }},\n'
    fi = lambda pid, age, o: f'  {{\n    id: "{pid}",\n    teamKey: "rm",\n{age}    offers: [\n{o}    ],\n  }},\n'
    src = "x\nconst productsData = [\n" + fi("m", "", of("AdidasES", "w")) + fi("f", '    ageGroup: "women",\n', of("X", "fx")) + fi("s", "", of("AdidasES", "w2") + of("X", "z")) + "];\n"
    out, log = fix(src, {"AdidasES": feed}, {"fx": "KC3989"})
    assert log == [("m", "AdidasES", "KC3989", "women", "KC3988", "f"), ("s", "AdidasES", "KA0001", "women", "-", "-")], log
    assert out.index('url: "h"') < out.index('id: "f"') < out.index('url: "w"') < out.index('id: "s"') and '"w2"' not in out, out
    assert fix(out, {"AdidasES": feed}, {"fx": "KC3989"})[1] == []
    dup = "x\nconst productsData = [\n" + fi("a", "", of("AdidasES", "u1")) + fi("b", "", of("X", "u2") + of("Y", "u3")) + "];\n"
    o2, l2, e2 = same_code(dup, {"u1": "KC0001", "u2": "KC0001", "u3": "KC0001"})
    assert e2 == {"a": "b"} and 'id: "a"' not in o2 and o2.count("store:") == 3, (o2, e2)
    print("ok")


def main():
    src = open(PRODUCTS_TS, encoding="utf-8").read()
    out, log = fix(src, {s: load(s) for s in FEEDS if re.fullmatch(r"Adidas[A-Z]{2}", s)}, load_json(MPNS, {}))
    for x in log:
        print("  %-34s %s %s (%s) -> hombre %s, va a %s" % x)
    print(f"fix_adidas_gender: {len(log)} ofertas de mujer/niño en fichas de hombre; {sum(x[4] != '-' for x in log)} cambiadas por la de hombre, {sum(x[5] != '-' for x in log)} movidas a su ficha")
    out, joined, empty = same_code(out, load_json(MPNS, {}))
    for x in joined:
        print("  %s: %s (%d) -> %s" % x)
    print(f"mismo código en dos fichas: {len(joined)} juntadas, fichas vaciadas: {empty}")
    if "--apply" in sys.argv and out != src:
        ok, msg = js_ok(out)
        if not ok:
            sys.exit(f"ERROR: products.ts quedaría roto, no se escribe: {msg}")
        open(PRODUCTS_TS, "w", encoding="utf-8").write(out)
        if empty:
            add_aliases(empty)
        print("aplicado")


if __name__ == "__main__":
    _test() if "--test" in sys.argv else main()
