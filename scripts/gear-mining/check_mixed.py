#!/usr/bin/env python3
"""Fichas que mezclan dos productos distintos (2026-12-30): python3 scripts/gear-mining/check_mixed.py

Prueba mine_gear.clash() (la guarda que los separa) y cuenta cuántas quedan en guantes, pelotas,
ropa, equipamiento, botas y camisetas de entrenamiento/prepartido (dentro de una misma versión: la ficha
lleva a propósito hincha, jugador y manga larga). Las de partido no: ahí el código cambia por versión."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mine_gear import REPO_ROOT, clash, merge_by_model


def offer(store, code, photo, brand="adidas", price=60.0):
    return {"store": store, "brand": brand, "model": "Guantes Predator - Azul", "colour": "Azul", "mpns": [code] if code else [],
            "price": price, "shipping": 0, "currency": "EUR", "url": f"{store}/{code}", "imageUrl": f"https://x/{photo}.jpg", "sizes": []}


fs, fe = offer("FootStoreES", "IX3878", "adidas_ix3878_1"), offer("ForumSport", "KA7786", "medias-100111", price=12.0)
assert clash(fs, fe)
assert not clash(fs, offer("ForumSport", "", "medias-100111"))  # sin código no se sabe
assert not clash(offer("FootStoreES", "SASA1100", "rinat-sasa1100", "Rinat"), offer("ForumSport", "SASA110XX", "medias-2", "Rinat"))
assert not clash(offer("FootStoreES", "VZ-3", "vizari-vz-3", "Vizari"), offer("FootStoreFR", "VZ-5", "vizari-vz-3", "Vizari"))  # talla
assert clash(offer("FootStoreES", "208343", "erima208343", "Erima"), offer("SportIsGoodES", "208438", "erima208438", "Erima"))
assert not clash(offer("FootStoreES", "UF3FV9-UF3F51W", "nb-photo-1", "New Balance"), offer("ForumSport", "UF3F51W", "medias-3", "New Balance"))
assert not clash(offer("FootStoreES", "100263560", "reebok-1", "Nike"), offer("ForumSport", "VR30056863", "100263560_slc_ecom", "Nike"))
rows = [fs, fe, offer("FootStoreFR", "IX3878", "adidas_ix3878_1"), offer("SportIsGoodES", "", "otra-foto")]
assert sorted(len(p["offers"]) for p in merge_by_model(rows)) == [1, 1, 2]  # la que no dice cuál es, aparte

codes = json.load(open(os.path.join(REPO_ROOT, "src/data/offerMpns.json")))
codes.update(json.load(open(os.path.join(REPO_ROOT, "scripts/gear-mining/gear_mpns.json"))))
for f in ("gloves", "balls", "apparel", "training", "boots"):
    mixed = []
    for blk in re.split(r"\n  \},?\n", open(os.path.join(REPO_ROOT, f"src/data/{f}.ts"), encoding="utf-8").read()):
        m = re.search(r'\n?    id: "([^"]+)",\n    brand: "([^"]+)"', blk)
        os_ = [dict(store=s, brand=m[2], imageUrl=i, mpns=[codes[u]]) for s, u, i in re.findall(
            r'\n        store: "([^"]+)"[\s\S]*?\n        url: "([^"]+)",\n        imageUrl: "([^"]+)"', blk) if u in codes] if m else []
        if any(clash(a, b) for n, a in enumerate(os_) for b in os_[:n]):
            mixed.append(m[1])
    print(f"check_mixed {f}: {len(mixed)} fichas con dos productos", mixed[:5])

sys.path.insert(0, os.path.join(REPO_ROOT, "scripts/catalog-mining"))
from attach_nocommission import STORES as NO_COMMISSION, fld
from mine_futbolemotion_jerseys import variant
from refresh import split_blocks
from vtex_ar_feed import adidas_photo_codes, norm

mixed = []
for blk in split_blocks(open(os.path.join(REPO_ROOT, "src/data/products.ts"), encoding="utf-8").read())[1]:
    if fld(blk, "typeKey") not in ("training", "prematch"):
        continue
    seen = {}
    for line in blk.split("\n"):
        m = re.search(r'store: "([^"]+)".*?url: "([^"]+)", (?:title: "((?:[^"\\]|\\.)*)")?', line)
        if m and m[1] not in NO_COMMISSION and "inStock: true" in line and (m[2] in codes or adidas_photo_codes(line)):
            code = norm(codes.get(m[2], "")) or next(iter(adidas_photo_codes(line)))
            seen.setdefault(variant(m[3] or ""), set()).add(code)
    if any(not (a.startswith(b) or b.startswith(a)) for s in seen.values() for a in s for b in s):
        mixed.append(fld(blk, "id"))
print(f"check_mixed camisetas de entrenamiento/prepartido: {len(mixed)} fichas con dos códigos", mixed[:12])
