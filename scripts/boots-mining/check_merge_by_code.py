#!/usr/bin/env python3
"""merge_by_code funde por EAN o código de fabricante y nunca junta dos ofertas de la misma tienda."""
from refresh_boots import merge_by_code, soicos_offers, soicos_style
import mine_boots as mb

a = {"store": "FootStoreES", "eans": ["1", "2"]}
b = {"store": "FootStoreFR", "eans": ["1"]}
c = {"store": "Pro:Direct ES", "eans": ["2", "9"]}
d = {"store": "Pro:Direct ES", "eans": ["1"]}   # misma tienda que c: queda aparte
e = {"store": "AdidasES", "eans": ["7"]}         # sin EAN en común: queda aparte
f = {"store": "SportIsGoodES", "eans": ["5"], "style": "fj2586-002"}
g = {"store": "Pro:Direct ES", "eans": ["6"], "style": "FJ2586-002"}  # mismo estilo, otros talles
h = {"store": "AdidasES", "eans": ["8"], "style": "IH7154"}
i = {"store": "AdidasCL", "eans": ["9"], "style": "ih7154"}   # mismo estilo adidas ES/CL, otros EAN
assert [[x["store"] for x in g] for g in merge_by_code([[h], [i]])] == [["AdidasES", "AdidasCL"]]
got = [[x["store"] for x in grp] for grp in merge_by_code([[a, b], [c], [d], [e], [f], [g]])]
assert got == [["FootStoreES", "FootStoreFR", "Pro:Direct ES"], ["Pro:Direct ES"], ["AdidasES"],
               ["SportIsGoodES", "Pro:Direct ES"]], got
# Con y sin guion es el mismo código; el mismo código en otra marca, no.
p, q, r = ({"store": s, "brand": m, "style": c} for s, m, c in
           (("FootStoreES", "Puma", "108900-01"), ("FutbolEmotion", "PUMA", "10890001"), ("ForumSport", "Munich", "10890001")))
assert [len(x) for x in merge_by_code([[p], [q], [r]])] == [2, 1]
# "0195..." y "195..." son el mismo código de barras.
assert len(merge_by_code([[{"store": "A", "eans": ["0195866258280"]}], [{"store": "B", "eans": ["195866258280"]}]])) == 1
nike, puma = "https://ad.soicos.com/x?dl=https%3A%2F%2Fwww.nike.cl%2Fhj2146-600-nike-phantom%2Fp", "https://ad.soicos.com/x?dl=https%3A%2F%2Far.puma.com%2Fpd%2Fb%2F109146.html%3Fcolor%3D01"
assert (soicos_style(nike), soicos_style(puma)) == ("HJ2146-600", "109146-01")
ts = ('x = [\n  {\n    id: "n",\n    brand: "Nike",\n    model: "P",\n    groundType: "FG",\n    offers: [\n      {\n        store: "AdidasES",\n        price: 1.0,\n      },\n'
      f'      {{\n        store: "NikeCL",\n        price: 188990.0,\n        shipping: 0,\n        currency: "CLP",\n        url: "{nike}",\n        imageUrl: "i",\n        sizes: [],\n      }},\n    ],\n  }},\n];')
assert soicos_offers(ts) == [{"store": "NikeCL", "brand": "Nike", "model": "P", "groundType": "FG", "price": 188990.0, "shipping": 0,
                              "currency": "CLP", "url": nike, "imageUrl": "i", "sizes": [], "style": "HJ2146-600"}]
# Tallas de FutbolEmotion (medidas por EAN, 2026-12-28).
assert (mb.adidas_uk("6 UK"), mb.eu_size_from_futbolemotion("42"), mb.eu_size_from_futbolemotion("42,5 EUR"), mb.eu_size_from_futbolemotion("7 USA")) == ("39 1/3", "42", "42.5", "40")
print("ok")
