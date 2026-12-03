#!/usr/bin/env python3
"""Subside Sports DE (Awin 130968, aprobado 2026-12-03): feed en alemán -> títulos que la minería entiende.

El feed (~12.000 filas, EUR, una fila por producto, sin talla ni envío) mezcla camisetas oficiales con:
- Retake: marca PROPIA de Subside, camisetas "inspiradas" en diseños retro. No son oficiales: fuera.
- Club Licensed / Copa / Score Draw: reediciones retro con licencia. Fuera por ahora (la pasada retro es otra).
- Camisetas con nombre y dorsal ("Wirtz 17", "(Offizielle Beflockung)"), parches de partido ("incl. Replica
  Transfer ..."), niños (BOYS/KIDS), mujer (Frauen), manga larga (M/L, L/S), ediciones especiales, usadas.
Sin traducir, extract.py no reconoce el 80 % de los equipos ("Kroatien", "Inter Mailand") ni la tercera
("3. Trikot"), así que download_feeds.py lo pasa por aquí al bajarlo (mismo patrón que adidas_latam_feed.py).
Se queda solo con camisetas (merchant_category SHIRT) y escribe los títulos en inglés.

Uso: python3 subside_feed.py ENTRADA.csv SALIDA.csv
"""
import csv, re, sys

csv.field_size_limit(10**9)

DROP_BRANDS = {"Retake", "Club Licensed", "Copa", "Score Draw", "None", ""}
DROP = re.compile(
    r"Beflockung|\bBOYS\b|\bKIDS\b|Kinder|Baby|Frauen|Damen|\bL/S\b|\bM/L\b|Langarm|Retro|Reissue|Neu machen|"
    r"Reproduktion|USED|T-shirt|Graphic|Transfer|Trainings|Pre-?Match|Aufw[äa]rm|\bin[kc]l\.|- Gr\.|Signiert|"
    r"\bMini\b|[A-Za-zÀ-ž.]+\s+\d{1,2}\s+(Home\s+)?Trikot|\(Kein Sponsor\)|\((Premier League|Champions League|"
    r"Serie A|La Liga|Bundesliga)\)|Special Edition|Sonderausgabe|Anniversary|Jahrestag|\bCup\b|Airmax|Kobe|"
    r"Trophäen|Winners|Limited|Centenary|Anti-Racism|Player Fit|größenetikett|Senyera|\b4\.|Camiseta|Maillot|"
    r"Jersey|Polo|Summer Camp", re.I)
# Más largo primero: "Inter Mailand" antes que "Mailand", "Tschechische Republik" antes que "Tschechien".
NAMES = {
    "Bosnien und Herzegowina": "Bosnia and Herzegovina", "Vereinigte Arabische Emirate": "United Arab Emirates",
    "Tschechische Republik": "Czechia", "Tschechien": "Czechia", "Inter Mailand": "Inter Milan",
    "AC Mailand": "AC Milan", "Elfenbeinküste": "Ivory Coast", "Saudi-Arabien": "Saudi Arabia",
    "St. Kitts und Nevis": "Saint Kitts and Nevis", "Bayern München": "Bayern Munich", "AS Rom": "AS Roma",
    "DR Kongo": "DR Congo", "Kap Verde": "Cape Verde", "Leeds Utd": "Leeds United", "Island KSI": "Iceland",
    "Kroatien": "Croatia", "Frankreich": "France", "Brasilien": "Brazil", "Türkei": "Turkey", "Polen": "Poland",
    "Kanada": "Canada", "Australien": "Australia", "Südkorea": "South Korea", "Norwegen": "Norway",
    "Algerien": "Algeria", "Südafrika": "South Africa", "Schweden": "Sweden", "Spanien": "Spain",
    "Jamaika": "Jamaica", "Ungarn": "Hungary", "Kolumbien": "Colombia", "Italien": "Italy",
    "Griechenland": "Greece", "Österreich": "Austria", "Island": "Iceland", "Belgien": "Belgium",
    "Mexiko": "Mexico", "Dänemark": "Denmark", "Schweiz": "Switzerland", "Marokko": "Morocco",
    "Ägypten": "Egypt", "Neuseeland": "New Zealand", "Slowakei": "Slovakia", "Albanien": "Albania",
    "Serbien": "Serbia", "Lettland": "Latvia", "Argentinien": "Argentina", "Kamerun": "Cameroon",
    "Tunesien": "Tunisia", "Jordanien": "Jordan", "Grönland": "Greenland", "Neapel": "Napoli",
    "Florenz": "Fiorentina", "Deutschland": "Germany", "Japan": "Japan", "Holland": "Netherlands",
    "Ukraine": "Ukraine", "Schottland": "Scotland", "Irland": "Ireland", "Rumänien": "Romania",
}
NAME_RE = re.compile("|".join(re.escape(k) for k in sorted(NAMES, key=len, reverse=True)))
WORDS = [(re.compile(r"\b3\.\s*"), "Third "), (re.compile(r"\bTW\b"), "Goalkeeper"),
         (re.compile(r"\bTrikt?\b|\bTrikot\b"), "Shirt"), (re.compile(r"\s+-\s+|\s{2,}"), " ")]


def title(t):
    t = NAME_RE.sub(lambda m: NAMES[m.group(0)], t)
    for pat, rep in WORDS:
        t = pat.sub(rep, t)
    return t.strip()


def keep(r):
    return r["merchant_category"] == "SHIRT" and r["brand_name"] not in DROP_BRANDS and not DROP.search(r["product_name"])


def translate(src, dst):
    with open(src, encoding="utf-8", newline="") as f, open(dst, "w", encoding="utf-8", newline="") as g:
        rd = csv.DictReader(f)
        w = csv.DictWriter(g, fieldnames=rd.fieldnames)
        w.writeheader()
        for r in rd:
            if keep(r):
                w.writerow({**r, "product_name": title(r["product_name"])})


if __name__ == "__main__":
    if sys.argv[1:2] == ["--test"]:
        assert title("Nike Inter Mailand 3. Trikot 2026-2027") == "Nike Inter Milan Third Shirt 2026-2027"
        assert title("Puma Tschechische Republik Away Trikot 2026-2027") == "Puma Czechia Away Shirt 2026-2027"
        assert title("Nike Frankreich TW Trikot - rosa - 2026-2027") == "Nike France Goalkeeper Shirt rosa 2026-2027"
        base = {"merchant_category": "SHIRT", "brand_name": "Nike"}
        assert keep({**base, "product_name": "Nike Kroatien Home Trikot 2026"})
        assert not keep({**base, "product_name": "adidas Kroatien Home Kramarić 9 Trikot 2027 (Offizielle Beflockung)"})
        assert not keep({**base, "product_name": "Nike Barcelona Home Cubarsí 5 Trikot 2025-2026"})
        assert not keep({**base, "brand_name": "Retake", "product_name": "Retake Italy Home Shirt 1990"})
        assert not keep({**base, "product_name": "Nike England Home BOYS Trikot 2024-2025"})
        print("ok")
    else:
        translate(sys.argv[1], sys.argv[2])
