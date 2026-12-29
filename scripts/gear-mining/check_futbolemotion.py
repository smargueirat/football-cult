#!/usr/bin/env python3
"""Tallas, nombres y envío de Futbol Emotion (2026-12-29). Uso: python3 scripts/gear-mining/check_futbolemotion.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mine_gear import fe_model, fe_size
from mine_boots import futbolemotion_shipping

for raw, want in {"M [38 - 42]": "38/42", "5 (46-48)": "46/48", "41-45": "41/45", "4 (62 cm)": "4", "9,5": "9.5", "XXL": "2XL",
                  "UNICA": "TU", "MINI": "mini", "L-XL": "L/XL", "128 cm": "", "T 10": "", "S [128 cm]": "", "9-12M": ""}.items():
    assert fe_size(raw) == want, (raw, fe_size(raw))
assert [futbolemotion_shipping(p) for p in (59.99, 60, 12)] == [4.99, 0, 4.99]
assert fe_model("Camiseta", "Nike", "Nike Academy 25 m/l", "Rojo") == "Camiseta de manga larga Nike Academy 25 - Rojo"
assert fe_model("Camiseta térmica", "Soka", "Soka Térmica Soul", "N/D") == "Camiseta térmica Soka Soul"
print("ok")
