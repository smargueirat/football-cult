#!/usr/bin/env python3
"""Mina botas de fútbol adulto reales de los feeds Awin ya aprobados
(adidas ES, Sport is Good ES/FR, Foot-Store ES/FR, Decathlon Irlanda,
Deporte Outlet, Pro Soccer, Gigasport DE/CH/FR, Clovis Calçados BR,
Reebok DE/UK) desde el cache de feeds del scan diario (/tmp/feeds/*.csv), más
FutbolEmotion (TradeTracker), cuyo feed baja refresh_boots.py.
Escribe scripts/boots-mining/mined_boots.json -- entrada de
refresh_boots.py, que lo fusiona con src/data/boots.ts.

Reglas de exclusión (dos pasadas reales, ver el header de boots.ts para
la historia completa): rugby/Kakari, fútbol americano.

Niño y fútbol sala (2026-10-09): hasta entonces se excluían; ahora entran
marcados -- `ageGroup: "kids"` (categoría de la tienda: Junior/Baby,
"Kids", "Children's", "Ninos", "Infantil", o Jr/junior/niño en el título)
y `groundType: "IC"` (sala/futsal/indoor/salle o el código de suela
"IC"/"IN"). La web los separa: las de niño no salen en el listado por
defecto ni en los hubs de adulto (filtro "Edad" y /botas/ninos), las de
sala tienen su chip de tapón y /botas/futbol-sala. Siguen solo adulto y
de campo ProSoccer, Reebok DE/UK y adidas CL (EXCLUDE_KEYWORDS) y la sala de
Gigasport (su categoría mezcla balonmano y voley).
"""
import csv, re, json, unicodedata, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "catalog-mining"))
import futbolfactory_feed as ff
import shopify_feed_to_csv as shop

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FEEDS = os.environ.get("FEED_DIR", "/tmp/feeds")
OUT_PATH = os.path.join(SCRIPT_DIR, "mined_boots.json")

# Snapshot manual del feed TradeTracker de FutbolEmotion (semicolon-CSV,
# esquema propio, no Awin) -- vive en /tmp/feeds junto con los demás para
# sobrevivir al reinicio del scan diario, pero el scan no lo descarga
# solo (ver mine_futbolemotion() para por qué esto sigue siendo manual).
FUTBOLEMOTION_SNAPSHOT = os.environ.get(
    "FUTBOLEMOTION_FEED_PATH",
    os.path.join(FEEDS, "futbolemotion_feed.csv"),
)

GROUND_PATTERNS = [
    (r'césped natural seco', 'FG'),
    (r'césped natural h[uú]medo', 'SG'),
    (r'césped artificial', 'AG'),
    (r'multitaco|multisuperficie|multi[- ]ground|multi\s+surface', 'MG'),
    (r'relva (artificial|sint[ée]tica)', 'AG'),  # adidas.pt
    (r'piso firme', 'FG'),
    (r'piso mole', 'SG'),
    # "moqueta" (real horma española de tapón corto para 7-a-side) va en
    # TF/Turf según la propia guía del usuario ("TF/TT | Turf / Moqueta"),
    # NO en indoor. "\bindoor\b" no entra acá porque esas filas se
    # excluyen del todo antes de llegar a esta función (ver
    # EXCLUDE_KEYWORDS).
    (r'moqueta', 'TF'),
    (r'natural dry grass|firm ground', 'FG'),
    (r'natural wet grass|soft ground', 'SG'),
    (r'artificial turf|synthetic grass|artificial ground', 'AG'),
    (r'\bFG/AG\b', 'FG/AG'),
    # "FxG" (Flexible Ground, designación real de adidas para superficies
    # híbridas) -- mismo espíritu que Multi-Ground, se agrupa bajo MG en
    # vez de sumar un sexto código al filtro que no está en la planilla
    # de referencia del usuario.
    (r'\bFxG\b', 'MG'),
    (r'\bFG\b', 'FG'),
    (r'\bAG\b', 'AG'),
    (r'\bSG\b', 'SG'),
    (r'\bTF\b', 'TF'),
    (r'\bMG\b', 'MG'),
]

def infer_ground(*texts):
    blob = " ".join(t for t in texts if t)
    for pat, code in GROUND_PATTERNS:
        if re.search(pat, blob, re.I):
            return code
    return ""

def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode('ascii')
    s = re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()
    return s

def parse_price(s):
    if not s:
        return None
    s = s.replace(' EUR', '').replace(' USD', '').replace(' GBP', '').replace(',', '.').strip()
    try:
        return round(float(s), 2)
    except ValueError:
        return None

def norm_title(t):
    return re.split(r'\s+-\s+', t.strip(), maxsplit=1)[0].strip()

# Foot-Store FR / Sport is Good FR anteponen "Chaussures de football"
# (a veces con un adjetivo real en el medio, ej. "basses"/"montante"/
# "synthétique") a TODOS los títulos -- redundante con la sección de
# botas del catálogo. Se corta el título justo donde arranca la marca
# REAL (dato del propio feed, columna `brand`) en vez de adivinar
# cuántas palabras descriptivas hay antes -- así "Chaussures de
# football montantes synthétiques adidas X..." y "Chaussures de
# football adidas Copa..." se limpian igual de bien.
def strip_football_shoe_prefix(title, brand):
    if brand:
        idx = title.lower().find(brand.lower())
        if idx > 0:
            return title[idx:].strip()
    return title

def eu_size_from_fashion_size(v):
    # adidas ES 'Fashion:size' ya viene en EU bruto ("42", "40 2/3")
    return v.strip()

def eu_size_from_uk_eu(v):
    # decathlon 'UK 8.5 - EU 43' -> '43'
    m = re.search(r'EU\s*([\d./ ]+)', v)
    return m.group(1).strip() if m else v.strip()

def dot_size(v):
    return v.replace(',', '.').strip()

LETTER_SIZE_RE = re.compile(r'(\d+)?(X*)([SML])\b', re.I)

def letter_size_key(s):
    """S/M/L/XL/2XL/3XS... -> escala numerica centrada en M=0, o None.

    Se prueba ANTES que el regex numerico porque "3XS" tambien empieza con
    un digito: sin esto caia en la rama numerica y ordenaba como un 3.
    """
    m = LETTER_SIZE_RE.match(s.strip())
    if not m:
        return None
    k = int(m.group(1)) if m.group(1) else len(m.group(2))
    base = {'S': -1, 'M': 0, 'L': 1}[m.group(3).upper()]
    return base * (1 + k)

def size_sort_key(s):
    # tallas adidas vienen en "tercios" reales (ej. "36 2/3", "37 1/3"),
    # no en .5 como las de otras tiendas -- hay que sumar la fraccion para
    # que ordenen bien.
    # Las tallas de letra (ropa/guantes en gear-mining) no matchean el
    # regex numerico y caian todas en 0, asi que quedaban ordenadas por el
    # orden arbitrario del set de origen -- ilegible para el usuario ("XL,
    # M, S, L") y ademas reescribia el .ts en cada scan sin cambio real.
    # Devuelve una tupla y no un numero a proposito: variantes como
    # "XL Tall 3" o "M Tall" caen en el mismo escalon que su talla base, y
    # sin el string como desempate el orden lo decidia el set de origen,
    # distinto en cada corrida (reescribia el .ts entero cada scan).
    letter = letter_size_key(s)
    if letter is not None:
        return (letter, s)
    m = re.match(r'(\d+(?:\.\d+)?)(?:\s+(\d)/(\d))?', s.strip())
    if not m:
        return (0, s)
    base = float(m.group(1))
    if m.group(2):
        base += float(m.group(2)) / float(m.group(3))
    return (base, s)

# Tabla estándar de conversión de calzado UK -> EU (hombre/unisex), la
# misma clase de tabla ya usada para los 71 legacy (ver comentario del
# header de boots.ts) -- dato de referencia real de la industria, no
# inventado por producto: distintas marcas redondean con hasta ±0.5 EU
# de diferencia entre sí, así que esto es una aproximación estándar
# aceptada, no una medida exacta por modelo.
UK_TO_EU = {
    4: 36.5, 4.5: 37.5, 5: 38, 5.5: 38.5, 6: 39, 6.5: 40, 7: 40.5, 7.5: 41,
    8: 42, 8.5: 42.5, 9: 43, 9.5: 44, 10: 44.5, 10.5: 45, 11: 46,
    11.5: 46.5, 12: 47, 12.5: 47.5, 13: 48,
}

# adidas no usa medios sino tercios: 6 UK = 39 1/3. Medido por EAN contra el
# feed de adidas ES (2026-12-28, ~1.100 tallas, sin una excepción). Con la
# tabla genérica la misma talla salía dos veces en una ficha ("39" y "39 1/3").
ADIDAS_UK_TO_EU = {
    3: "35.5", 3.5: "36", 4: "36 2/3", 4.5: "37 1/3", 5: "38", 5.5: "38 2/3", 6: "39 1/3", 6.5: "40",
    7: "40 2/3", 7.5: "41 1/3", 8: "42", 8.5: "42 2/3", 9: "43 1/3", 9.5: "44", 10: "44 2/3",
    10.5: "45 1/3", 11: "46", 11.5: "46 2/3", 12: "47 1/3", 12.5: "48", 13: "48 2/3",
}


def adidas_uk(v):
    m = re.match(r'([\d,.]+)\s*UK\s*$', v.strip(), re.I)
    return ADIDAS_UK_TO_EU.get(float(m.group(1).replace(',', '.'))) if m else None


# Misma clase de tabla estándar, para US -- FutbolEmotion también da
# algunas tallas en "USA" en vez de "UK".
US_TO_EU = {
    4: 36, 4.5: 36.5, 5: 37.5, 5.5: 38, 6: 38.5, 6.5: 39, 7: 40, 7.5: 40.5,
    8: 41, 8.5: 42, 9: 42.5, 9.5: 43, 10: 44, 10.5: 44.5, 11: 45,
    11.5: 45.5, 12: 46, 12.5: 47, 13: 47.5, 13.5: 48, 14: 48.5,
}

def _fmt_eu(eu):
    return str(int(eu)) if eu == int(eu) else str(eu)

# Tallas de niño de FutbolEmotion: "1,5Y" (US juvenil), "3,5 UK" / "12 UK"
# (UK infantil), "33 EUR" o "33" a secas. Tablas estándar de calzado juvenil
# de Nike/adidas (no medidas por modelo, igual que UK_TO_EU). "10C" (bebé) no
# tiene equivalencia fiable y se descarta.
US_YOUTH_TO_EU = {
    1: 32, 1.5: 33, 2: 33.5, 2.5: 34, 3: 35, 3.5: 35.5, 4: 36, 4.5: 36.5,
    5: 37.5, 5.5: 38, 6: 38.5, 6.5: 39, 7: 40,
}
UK_KIDS_TO_EU = {
    10: 28, 10.5: 28.5, 11: 29, 11.5: 30, 12: 30.5, 12.5: 31, 13: 31.5, 13.5: 32,
    1: 33, 1.5: 33.5, 2: 34, 2.5: 35, 3: 35.5, 3.5: 36,
}

def eu_size_from_futbolemotion_kids(v):
    v = v.strip()
    m = re.match(r'([\d,.]+)\s*(UK|USA|EUR|Y)?$', v, re.I)
    if not m:
        return None
    num = float(m.group(1).replace(',', '.'))
    unit = (m.group(2) or 'EUR').upper()
    if unit == 'EUR':
        return _fmt_eu(num) if 16 <= num <= 40 else None
    if unit == 'Y':
        eu = US_YOUTH_TO_EU.get(num)
    elif unit == 'UK':
        eu = UK_KIDS_TO_EU.get(num, UK_TO_EU.get(num))
    else:
        eu = US_TO_EU.get(num)
    return _fmt_eu(eu) if eu is not None else None

def eu_size_from_futbolemotion(v):
    # FutbolEmotion (TradeTracker) mezcla varios sistemas en el mismo
    # feed: "9 UK", "7.5 USA", "42,5 EUR", y también "... Y"/"... C"
    # (tallas de niño/juvenil, ni siquiera con número adulto real -- se
    # descartan directo). Se usa el valor EUR real cuando el feed ya lo
    # da (sin convertir nada), y sólo se convierte con una tabla
    # estándar de la industria cuando el feed únicamente da UK o USA.
    v = v.strip()
    # Sin unidad ("42", todas las Joma) es EU: comprobado por EAN 2026-12-28.
    m = re.match(r'([\d,.]+)\s*(UK|USA|EUR)?$', v, re.I)
    if not m:
        return None
    num = float(m.group(1).replace(',', '.'))
    unit = (m.group(2) or 'EUR').upper()
    if not m.group(2) and not 34 <= num <= 50:
        return None
    if unit == 'EUR':
        return _fmt_eu(num)
    table = UK_TO_EU if unit == 'UK' else US_TO_EU
    eu = table.get(num)
    return _fmt_eu(eu) if eu is not None else None

# Otro deporte: siempre fuera.
SPORT_EXCLUDE = re.compile(
    r'\brugby\b|\bhockey\b|\bb[ée]isbol\b|\bkakari\b'
    r'|f[uú]tbol\s+american[oa]\b|futebol\s+americano\b|\bamerican\s+football\b|football\s+am[ée]ricain\b'
    # "adidas Predator Crib" (tallas 16-19): patucos de bebé de la categoría
    # "Baby" de Foot-Store, no una bota.
    r'|\bcrib\b',
    re.I,
)
# Fútbol sala / indoor. Hasta 2026-10-09 se EXCLUÍA; ahora entra con
# groundType "IC" (ver classify()). "IC" (Indoor Court, "Nike Street Gato
# IC") e "IN" ("adidas Predator Freak.3 IN") son códigos de suela al final
# del nombre: van en mayúscula estricta, si no "in" de "Made in Japan"
# contaba como sala.
INDOOR_RE = re.compile(
    r'\bsala\b|\bfutsal\b|\bindoor\b|\bsalle\b|int[ée]rieur|(?-i:\bIC\b|\bIN\b|\bI\.C\b)',
    re.I,
)
# Niño/junior en el título: algunas tiendas no tienen un campo de edad
# confiable, así que el título es la única señal real disponible.
KIDS_RE = re.compile(
    r'\bjr\b|\bjunior\b|\bni[ñn][oa]s?\b|\bkids?\b|\bkinder\b|\benfants?\b|\binfantil\b|\byouth\b',
    re.I,
)
# Tiendas que siguen siendo solo adulto y de campo (ProSoccer, Reebok DE,
# adidas CL: tallas de niño en US/CL sin tabla fiable, o casi nada de sala).
EXCLUDE_KEYWORDS = re.compile('|'.join(r.pattern for r in (SPORT_EXCLUDE, INDOOR_RE, KIDS_RE)), re.I)


def classify(title, kids=False, indoor=False):
    """None si el título es de otro deporte; si no, (kids, indoor) combinando
    la señal de categoría de la tienda con la del título."""
    if SPORT_EXCLUDE.search(title or ''):
        return None
    return kids or bool(KIDS_RE.search(title or '')), indoor or bool(INDOOR_RE.search(title or ''))


def tag(entry, kids, indoor):
    """Marca la entrada como niño y/o sala. Sala pisa el terreno inferido: una
    "Predator Club IN" no es FG aunque la descripción hable de césped."""
    if indoor:
        entry['groundType'] = 'IC'
    if kids:
        entry['ageGroup'] = 'kids'
    return entry

results = []

def mine_adidas_es(store='AdidasES', fname='ADIDAS_ES.csv'):
    # AdidasPT: mismo feed y mismos códigos de estilo (433 de 434 coinciden), categoría "Botas de Futebol"
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store}: feed not found, skipped')
        return
    style_groups = {}
    with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            if not re.search(r'tbol|Futebol', row.get('merchant_category') or ''):
                continue
            # custom_1: "Adult" / "Kids" (las de niño entran desde 2026-10-09)
            if row.get('custom_1') not in ('Adult', 'Kids'):
                continue
            if not classify(row.get('product_name')):
                continue
            price = parse_price(row.get('search_price'))
            if not price:
                continue
            style = (row.get('merchant_product_id') or '').rsplit('-', 1)[0]
            if not style:
                continue
            style_groups.setdefault(style, []).append(row)
    # adidas' own product_name no trae color, así que varios colorways
    # (estilos JS-code distintos) comparten el mismo texto real -- UNA
    # entrada por estilo (color real), nunca juntados por nombre: un
    # merge por (marca, nombre) mezclaba colorways de precio/talles
    # distintos bajo una sola oferta (precio del más barato, talles
    # unidos de TODOS, aunque no correspondan al que se linkea) -- bug
    # real confirmado 2026-09-14 (usuario: "ni el talle ni el precio
    # corresponden"), 44 de 209 modelos de AdidasES lo tenían.
    n = 0
    for style, rows in style_groups.items():
        rep = min(rows, key=lambda r: parse_price(r.get('search_price')) or 1e9)
        sizes = sorted({dot_size(eu_size_from_fashion_size(r.get('Fashion:size', ''))) for r in rows if r.get('Fashion:size')},
                        key=size_sort_key)
        brand = (rep.get('brand_name') or 'adidas').strip()
        model = rep.get('product_name', '').strip()
        ground = infer_ground(model, rep.get('description', ''))
        results.append(tag({
            'store': store, 'brand': brand, 'model': model, 'groundType': ground,
            'price': parse_price(rep.get('search_price')), 'shipping': parse_price(rep.get('delivery_cost')) or 0,
            'currency': 'EUR',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url'), 'sizes': sizes,
            'eans': sorted({(r.get('ean') or '').strip() for r in rows} - {''}),
            'style': style,
        }, *classify(model, kids=rep.get('custom_1') == 'Kids')))
        n += 1
    print(f'{store}:', n)

def mine_blaz_awin(fname, store_label):
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store_label}: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            mc = row.get('merchant_category') or ''
            if not blaz_boot_category(mc):
                continue
            if not classify(row.get('product_name')):
                continue
            price = parse_price(row.get('search_price'))
            if not price:
                continue
            key = row.get('parent_product_id') or row.get('merchant_product_id')
            if not key:
                continue
            groups.setdefault(key, []).append(row)
    # UNA entrada por parent_product_id (colorway real), nunca juntados
    # por (marca, nombre) -- ese merge mezclaba colores/precios distintos
    # bajo una sola oferta (precio del más barato, talles unidos de
    # TODOS los colores aunque no correspondan al que se linkea) -- bug
    # real confirmado 2026-09-14 (usuario: "ni el talle ni el precio
    # corresponden"), ej. "adidas Copa Pure IV Elite FG" en FootStoreES
    # juntaba 6 colorways reales (103 a 237 EUR) en una sola oferta de
    # 103 EUR con talles 35-46 -- pero el link de 103 EUR solo tenía
    # talle 35 real.
    n = 0
    for key, rows in groups.items():
        rep = min(rows, key=lambda r: parse_price(r.get('search_price')) or 1e9)
        brand = (rep.get('brand_name') or '').strip()
        title = norm_title(rep.get('product_name') or '')
        sizes = sorted({dot_size(r.get('custom_1', '').strip()) for r in rows if re.match(r'^\d', r.get('custom_1', '').strip())},
                        key=size_sort_key)
        ground = infer_ground(title, rep.get('description', ''))
        price = parse_price(rep.get('search_price'))
        # dentro de UN mismo colorway real, algunas tallas cuestan más que
        # otras (confirmado real, ej. "Nike Premier 3 FG" talla 40 a 67,90
        # vs talla 44,5 a 109 -- no es un error de datos, cada talla tiene
        # su propio product_id/link real en el feed). price sigue siendo
        # la más barata (representante real, el mismo link de siempre);
        # priceMax solo se manda cuando hay diferencia real, para que la
        # UI pueda mostrar "Desde X" en vez de una sola cifra que no vale
        # para toda la talla listada.
        price_max = max((parse_price(r.get('search_price')) or 0) for r in rows)
        # precio Y link real de CADA talla (no solo el resumen price/
        # priceMax) -- pedido explícito del usuario después del fix de
        # arriba: "hacer el precio por talla". Cada fila del feed ya
        # trae su propio aw_deep_link real por talla (confirmado: 12
        # URLs distintas para las 12 tallas de "adidas World Cup"), así
        # que "Ver oferta" para una talla puntual puede llevar a la
        # página real de ESA talla en vez de siempre a la más barata.
        size_prices = sorted(
            (
                {'size': dot_size(r.get('custom_1', '').strip()), 'price': parse_price(r.get('search_price')), 'url': r.get('aw_deep_link')}
                for r in rows
                if re.match(r'^\d', r.get('custom_1', '').strip()) and parse_price(r.get('search_price')) is not None
            ),
            key=lambda sp: size_sort_key(sp['size']),
        )
        entry = {
            'store': store_label, 'brand': brand or 'N/D', 'model': title, 'groundType': ground,
            'price': price, 'shipping': parse_price(rep.get('delivery_cost')) or 0,
            'currency': 'EUR',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url'), 'sizes': sizes,
            # EAN por talla: es lo que permite fundir esta bota con la MISMA
            # que vende otra tienda (Pro:Direct, adidas), ver refresh_boots.py.
            'eans': sorted({(r.get('ean') or '').strip() for r in rows} - {''}),
            'style': (rep.get('mpn') or '').strip(),
        }
        if price_max > price:
            entry['priceMax'] = price_max
        if price_max > price:
            entry['sizePrices'] = size_prices
        mc = rep.get('merchant_category') or ''
        results.append(tag(entry, *classify(title, kids=blaz_is_kids(mc), indoor='Chaussures indoor' in mc)))
        n += 1
    print(f'{store_label}:', n)

# Taxonomía de Foot-Store / Sport is Good (ES y FR, mismo backend Blaz):
# "Football > Chaussures de football > Adulte|Junior|Baby > ..." y
# "Football > Chaussures indoor > ..." (sala). Fuera de "Football >" hay
# "Chaussures indoor" de baloncesto/voley: no entran.
# Ojo: también hay "Football > Boutique du supporter > Chaussures de
# football > Adulte" y "Football/Chaussures de football/Adulte/Mixte".
def blaz_boot_category(cat):
    boot = 'Chaussures de football' in cat or (cat.startswith('Football') and 'Chaussures indoor' in cat)
    return boot and bool(re.search(r'\b(Adulte|Junior|Baby)\b', cat))

def blaz_is_kids(cat):
    return bool(re.search(r'\b(Junior|Baby)\b', cat))

def mine_decathlon():
    if not os.path.exists(f"{FEEDS}/DECATHLONIE.csv"):
        print('DecathlonIE: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/DECATHLONIE.csv", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            mc = row.get('merchant_category') or ''
            # "Adult's|Children's Football Boots ..." y "... Futsal Shoes"
            if not mc.startswith(("Adult", "Children")) or not ('Football Boots' in mc or 'Futsal Shoes' in mc) or 'Accessories' in mc:
                continue
            if not classify(row.get('product_name')):
                continue
            price = parse_price(row.get('search_price'))
            if not price:
                continue
            # la categoría en la llave: el mismo nombre existe en adulto y niño
            key = (row.get('brand_name', ''), row.get('product_name', ''), mc.startswith('Children'), 'Futsal' in mc)
            groups.setdefault(key, []).append(row)
    n = 0
    for (brand, model, kids, indoor), rows in groups.items():
        rep = min(rows, key=lambda r: parse_price(r.get('search_price')) or 1e9)
        sizes = sorted({dot_size(eu_size_from_uk_eu(r.get('Fashion:size', ''))) for r in rows if 'EU' in (r.get('Fashion:size') or '')},
                        key=size_sort_key)
        ground = infer_ground(rep.get('merchant_category', ''), model)
        results.append(tag({
            'store': 'DecathlonIE', 'brand': brand or 'Kipsta', 'model': model, 'groundType': ground,
            # el feed no trae costo de envio por item -- Decathlon IE aplica
            # envio gratis a partir de un monto minimo real, 0 es la mejor
            # aproximacion disponible sin inventar un numero que el feed no da
            'price': parse_price(rep.get('search_price')), 'shipping': 0,
            'currency': 'EUR',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url') or rep.get('merchant_image_url'), 'sizes': sizes,
        }, *classify(model, kids=kids, indoor=indoor)))
        n += 1
    print('DecathlonIE:', n)

# ---------- FOOTSTORE_FR / SPORTISGOOD_FR (esquema Google Shopping) ----------
# Mismo grupo de tiendas (Blaz) que las ES, pero acá el feed usa el
# esquema estándar de Google Merchant (product_type/item_group_id/
# age_group) en vez del esquema Awin clásico de las ES -- confirmado
# revisando el feed real antes de escribir el filtro, no asumido igual
# a las ES. La categoría SOLA no alcanza: hay filas de futsal
# etiquetadas "Chaussures de football > Adulte" igual que en ES
# (confirmado con un caso real, "Chaussures de Futsal Joma Top Flex"),
# así que además del category-match se aplica el mismo EXCLUDE_KEYWORDS
# de siempre sobre el título real.
# En el esquema Google Shopping `price` es el precio de LISTA y el que cobra
# la tienda está en `sale_price` (vacío si no hay rebaja). Usar `price` mostraba
# las botas FR a precio de lista: JR2821 Copa Pure III Elite a 240 EUR en el
# catálogo contra 172 EUR del feed / 174 EUR en foot-store.fr (2026-10-08;
# 12.401 de 15.604 filas de botas del feed FR traen sale_price, siempre menor).
def gs_price(r):
    sale = parse_price(r.get('sale_price'))
    price = parse_price(r.get('price'))
    return sale if sale and (not price or sale < price) else price

def mine_google_shopping_fr(fname, store_label):
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store_label}: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            pt = row.get('product_type') or ''
            if not blaz_boot_category(pt):
                continue
            title = row.get('title') or ''
            if not classify(title):
                continue
            price = gs_price(row)
            if not price:
                continue
            key = row.get('item_group_id') or row.get('id')
            if not key:
                continue
            groups.setdefault(key, []).append(row)
    n = 0
    for key, rows in groups.items():
        rep = min(rows, key=lambda r: gs_price(r) or 1e9)
        sizes = sorted({dot_size(r.get('size', '').strip()) for r in rows if r.get('size', '').strip()},
                        key=size_sort_key)
        brand = (rep.get('brand') or '').strip()
        model = strip_football_shoe_prefix(norm_title(rep.get('title') or ''), brand)
        ground = infer_ground(model, rep.get('description', ''))
        # "shipping" viene como "FR:::6.99 EUR:5:5:1:5" -- el precio real
        # está en el segundo campo separado por ":::".
        ship_m = re.search(r':::\s*([\d.]+)\s*EUR', rep.get('shipping', ''))
        shipping = float(ship_m.group(1)) if ship_m else 0
        price = gs_price(rep)
        # mismo caso que mine_blaz_awin: dentro de un colorway real,
        # alguna talla puede costar más -- price sigue siendo la más
        # barata (el link real de siempre), priceMax solo se manda si hay
        # diferencia real.
        price_max = max((gs_price(r) or 0) for r in rows)
        # precio real por talla (mismo motivo que mine_blaz_awin) -- en
        # este esquema (Google Shopping) el link es el mismo para todas
        # las tallas de un colorway (no hay una URL por talla como en
        # el esquema Awin clásico de las ES), pero el precio sí varía
        # real por talla, así que igual vale mostrarlo.
        size_prices = sorted(
            (
                {'size': dot_size(r.get('size', '').strip()), 'price': gs_price(r), 'url': r.get('aw_deep_link')}
                for r in rows
                if r.get('size', '').strip() and gs_price(r) is not None
            ),
            key=lambda sp: size_sort_key(sp['size']),
        )
        entry = {
            'store': store_label, 'brand': brand or 'N/D', 'model': model, 'groundType': ground,
            'price': price, 'shipping': shipping,
            'currency': 'EUR',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('image_link'), 'sizes': sizes,
            'eans': sorted({(r.get('gtin') or '').strip() for r in rows} - {''}),
            'style': (rep.get('mpn') or '').strip(),
        }
        if price_max > price:
            entry['priceMax'] = price_max
        if price_max > price:
            entry['sizePrices'] = size_prices
        pt = rep.get('product_type') or ''
        # el título entero: el prefijo que se cortó ("Chaussures de futsal")
        # es justo lo que dice que es de sala.
        results.append(tag(entry, *classify(rep.get('title'), kids=blaz_is_kids(pt), indoor='Chaussures indoor' in pt)))
        n += 1
    print(f'{store_label}:', n)

# ---------- DEPORTE OUTLET (sin categoría confiable) ----------
# category_name/merchant_product_category_path vienen vacíos en TODAS
# las filas (confirmado, no es un caso aislado) -- la única señal real
# de "es una bota de fútbol" es el propio título del producto, y la
# única señal real de adulto/niño es custom_2 ("Hombres"/"Mujeres"/
# "Unisex"/"Ninos" -- confirmado con un conteo real del feed, no
# adivinado).
def mine_deporte_outlet():
    if not os.path.exists(f"{FEEDS}/DEPORTEOUTLET.csv"):
        print('DeporteOutlet: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/DEPORTEOUTLET.csv", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            title = row.get('product_name') or ''
            tl = title.lower()
            if 'bota' not in tl or 'fútbol' not in tl:
                continue
            if not classify(title):
                continue
            price = parse_price(row.get('search_price'))
            if not price:
                continue
            # merchant_product_id es "{parentId}-{variantId}" -- el
            # prefijo agrupa talla/color de UN colorway real (confirmado
            # con Umbro Velocita VI Premier amarillo: 5 filas, mismo
            # prefijo). Agrupar por (marca, nombre) en vez de esto
            # mezclaba colorways de precio distinto bajo una oferta,
            # mismo bug real confirmado en AdidasES/FootStoreES/
            # SportIsGoodES 2026-09-14 -- acá no se vio ningún caso hoy,
            # pero es el mismo riesgo si la tienda suma más colores.
            key = (row.get('merchant_product_id') or '').split('-')[0]
            if not key:
                continue
            groups.setdefault(key, []).append(row)
    n = 0
    for key, rows in groups.items():
        rep = min(rows, key=lambda r: parse_price(r.get('search_price')) or 1e9)
        # size_stock_status trae la talla EU real, con coma decimal
        # ("40,5") -- una fila por talla dentro del mismo colorway.
        sizes = sorted({dot_size(r.get('size_stock_status', '').strip()) for r in rows if re.match(r'^\d', r.get('size_stock_status', '').strip())},
                        key=size_sort_key)
        brand = (rep.get('brand_name') or '').strip()
        model = norm_title(rep.get('product_name') or '')
        ground = infer_ground(model, rep.get('description', ''))
        gender = (rep.get('custom_2') or '').strip().lower()
        results.append(tag({
            'store': 'DeporteOutlet', 'brand': brand or 'N/D', 'model': model, 'groundType': ground,
            'price': parse_price(rep.get('search_price')), 'shipping': parse_price(rep.get('delivery_cost')) or 0,
            'currency': 'EUR',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url'), 'sizes': sizes,
        }, *classify(rep.get('product_name'), kids='nino' in gender or 'niño' in gender)))
        n += 1
    print('DeporteOutlet:', n)

# ---------- PRO SOCCER (EE.UU., USD) ----------
# category_name/merchant_category vienen NULL/vacíos en TODAS las filas
# -- la única señal real de "es una bota de fútbol" es el propio nombre
# del modelo, que en esta tienda SIEMPRE termina en un código de terreno
# real (FG/AG/SG/TF/MG), ej. "adidas Copa Mundial FG", "Nike MercurialX
# Victory VI DF TF" -- confirmado que este patrón cubre ~88% de las
# filas del feed (o sea, la tienda es casi enteramente botas). Envían a
# Europa/mundial (confirmado en su propia página de envíos, "we ship
# worldwide") pero el feed no da costo de envío internacional real ni
# talles -- se deja shipping en 0 con nota explícita en la UI (no
# "gratis": su propia política dice que el envío internacional queda
# afuera del envío gratis) y sizes vacío en vez de inventar cualquiera
# de los dos.
def prosoccer_images_by_handle():
    """ProSoccer migró a Shopify y las fotos del feed (aw_image_url, ruta
    vieja /pub/media/catalog/...) devuelven 404: las 181 cards salían con
    "No image available" (2026-09-21). El catálogo público
    /products.json trae la foto real; el handle es el nombre del
    merchant_deep_link sin ".html". Pocas requests grandes (no una por
    ficha: las fichas dan 429 enseguida)."""
    import subprocess, time
    out = {}
    for page in range(1, 30):
        url = f"https://www.prosoccer.com/products.json?limit=250&page={page}"
        for attempt in range(4):
            # curl y no urllib: Shopify/Cloudflare le devuelve 429 a la
            # huella TLS de urllib pero deja pasar a curl (confirmado).
            r = subprocess.run(['curl', '-s', '-A', 'Mozilla/5.0', '--max-time', '60', url], capture_output=True)
            try:
                data = json.loads(r.stdout)
                break
            except ValueError:
                print(f'ProSoccer products.json page {page} intento {attempt + 1}: respuesta no JSON')
                time.sleep(10 * (attempt + 1))
        else:
            return out
        if not data.get('products'):
            break
        for p in data['products']:
            if p.get('images'):
                out[p['handle']] = p['images'][0]['src'].split('?')[0]
        time.sleep(1)
    return out

def us_men_to_eu(custom_1):
    # ProSoccer: "Men Size 9.5" (US hombre) -> EU con la misma tabla estándar
    # US_TO_EU de FutbolEmotion. None si no es una talla adulta conocida.
    m = re.match(r'Men Size ([\d.]+)$', (custom_1 or '').strip())
    if not m:
        return None
    eu = US_TO_EU.get(float(m.group(1)))
    return _fmt_eu(eu) if eu is not None else None

def mine_prosoccer():
    if not os.path.exists(f"{FEEDS}/PROSOCCER.csv"):
        print('ProSoccer: feed not found, skipped')
        return
    GROUND_SUFFIX = re.compile(r'\b(FG|AG|SG|TF|MG)\b')
    # El feed trae UNA fila por talla en stock ("Men Size 9.5", id
    # "EH0761-9.5") -- agrupar por estilo (id sin la talla) da UN colorway
    # real con sus tallas reales de hoy. Antes se agrupaba por modelo (mezclaba
    # colorways) y sizes quedaba vacío, así que no había forma de filtrar por
    # talla ni de saber qué talles seguían. Sólo filas "Men Size": las
    # "Youth/Kids Size" son botas de niño que se colaban sin "JR" en el título.
    groups = {}
    with open(f"{FEEDS}/PROSOCCER.csv", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            title = row.get('product_name') or ''
            if not GROUND_SUFFIX.search(title):
                continue
            if EXCLUDE_KEYWORDS.search(title):
                continue
            if not (row.get('custom_1') or '').startswith('Men Size'):
                continue
            if row.get('stock_status') not in (None, '', 'instock'):
                continue
            price = parse_price(row.get('search_price'))
            if not price:
                continue
            style = (row.get('merchant_product_id') or '').rsplit('-', 1)[0]
            if not style:
                continue
            groups.setdefault(style, []).append(row)
    n = 0
    # El feed de ProSoccer quedó congelado en el catálogo viejo (Magento):
    # sus URLs redirigen a fichas Shopify que dicen "Out of stock" y
    # ya no están en /products.json (2026-09-21: 0 de 182 coinciden). Sólo
    # se publica lo que SÍ está en el catálogo actual de la tienda -- eso
    # da la foto real y sirve de señal de stock, y se recupera solo si
    # ProSoccer arregla el feed.
    images = prosoccer_images_by_handle()
    for style, rows in groups.items():
        rep = min(rows, key=lambda r: parse_price(r.get('search_price')) or 1e9)
        image = images.get(re.sub(r'\.html$', '', (rep.get('merchant_deep_link') or '').rstrip('/').rsplit('/', 1)[-1]))
        if not image:
            continue  # sin foto real la card sale con "No image available"
        sizes = sorted({s for s in (us_men_to_eu(r.get('custom_1')) for r in rows) if s}, key=size_sort_key)
        if not sizes:
            continue
        brand = (rep.get('brand_name') or '').strip()
        if brand == 'NULL' or not brand:
            # el nombre siempre empieza con la marca real (adidas/Nike/
            # Puma/Joma/...) -- se usa esa parte del propio título como
            # fallback en vez de un "N/D" genérico. "New Balance" es la
            # única marca real de dos palabras vista en este feed.
            title = rep.get('product_name') or ''
            brand = 'New Balance' if title.startswith('New Balance') else title.split(' ')[0]
        model = norm_title(rep.get('product_name') or '')
        ground = infer_ground(model)
        results.append({
            'store': 'ProSoccer', 'brand': brand, 'model': model, 'groundType': ground,
            'price': parse_price(rep.get('search_price')), 'shipping': 0,
            'currency': 'USD',
            'url': rep.get('aw_deep_link'), 'imageUrl': image, 'sizes': sizes,
        })
        n += 1
    print('ProSoccer:', n)

# ---------- GIGASPORT (AT/DE, CH, FR -- catálogo mixto multi-deporte) ----------
# category_id/category_name vienen vacíos (como DeporteOutlet/ProSoccer),
# pero a diferencia de esas dos, acá sí hay una señal de categoría
# confiable: merchant_product_category_path, con rutas reales tipo
# "Sportarten > Fußball > Schuhe > Nockenschuhe" (DE/AT/CH) o "Sports >
# Football > Chaussures > Chaussures à crampons moulés" (FR). OJO: NO
# alcanza con buscar solo la última palabra ("Trikots"/"Maillots") --
# esa categoría existe también para otros deportes (ej. "Sportarten >
# Radsport > Bekleidung > Trikots" de ciclismo ALÉ/ASSOS, confirmado
# real) y da falsos positivos masivos. Hay que exigir el path completo
# con "Fußball"/"Football" adelante.
#
# Talle: no viene en columna separada, está como sufijo " | TALLA" al
# final del título (una fila por talla dentro del mismo colorway, resto
# de campos -- imagen/descripción/precio -- idénticos). Se agrupa por
# (marca, título sin el sufijo de talla).
#
# Solo se mina el feed DE para el anunciante "Gigasport AT/DE" (mismo
# catálogo/idioma que el feed AT por separado, habría duplicado casi
# todo mostrando ambos como ofertas "distintas").
GIGASPORT_DE_BOOT_CATS = ("Fußball > Schuhe > Nockenschuhe", "Fußball > Schuhe > Turf- & Multinockenschuhe")
GIGASPORT_FR_BOOT_CATS = ("Football > Chaussures > Chaussures à crampons moulés", "Football > Chaussures > Chaussures TF & multi-crampons")
GIGASPORT_KIDS_RE = re.compile(r"\bkinder\b|\benfants?\b|\bjunior\b", re.I)
GIGASPORT_GROUND_EXTRA = [
    (r'kunstrasen|gazon synth[ée]tique', 'AG'),
    (r'naturrasen|gazon naturel', 'FG'),
]

def mine_gigasport(fname, store_label, boot_cats):
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store_label}: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            cat = row.get('merchant_product_category_path') or ''
            if not any(c in cat for c in boot_cats):
                continue
            title = row.get('product_name') or ''
            # Sala de Gigasport NO entra: su categoría "Hallenschuhe" / "futsal"
            # mezcla balonmano y voley (ASICS Gel-Rocket, Kempa). Niño sí.
            if not classify(title) or INDOOR_RE.search(title):
                continue
            m = re.match(r'^(.*)\s\|\s([^|]+)$', title)
            if not m:
                continue
            base_title, size_raw = m.group(1).strip(), m.group(2).strip()
            price = parse_price(row.get('search_price'))
            if not price:
                continue
            brand = (row.get('brand_name') or '').strip()
            groups.setdefault((brand, base_title), []).append((row, size_raw, price))
    n = 0
    for (brand, base_title), items in groups.items():
        rep_row = min(items, key=lambda t: t[2])[0]
        sizes = sorted({dot_size(sz) for _, sz, _ in items}, key=size_sort_key)
        # A diferencia de FootStoreFR (donde strip_football_shoe_prefix
        # sirve porque la marca aparece en el MEDIO del título, después de
        # un prefijo descriptivo), acá la marca siempre está al principio
        # ("PUMA Herren Fußballschuhe...", "SKECHERS Chaussures de
        # football pour hommes...") -- hay que sacarla de ahí directo, y
        # de paso el género/categoría genérica que queda pegada, para un
        # nombre de modelo limpio (la marca ya se muestra aparte en la
        # tarjeta).
        model = norm_title(base_title)
        if brand:
            model = re.sub(r'^' + re.escape(brand) + r'\s+', '', model, flags=re.I)
        model = re.sub(r'^(herren|damen|kinder)\s+f[uü]ßballschuhe\s+', '', model, flags=re.I)
        model = re.sub(r'^chaussures\s+de\s+football\s+pour\s+(hommes?|femmes?|enfants?)\s+', '', model, flags=re.I)
        kids = bool(GIGASPORT_KIDS_RE.search(base_title))
        if kids and not KIDS_RE.search(model):
            # el prefijo "Kinder"/"enfant" que se acaba de quitar era la única
            # marca de niño del nombre: sin esto la ficha de niño se titula
            # igual que la de adulto.
            model += ' Kinder' if store_label != 'GigasportFR' else ' enfant'
        ground = infer_ground(base_title, rep_row.get('description', '')) or next(
            (code for pat, code in GIGASPORT_GROUND_EXTRA
             if re.search(pat, base_title + ' ' + (rep_row.get('description') or ''), re.I)),
            ''
        )
        price = min(p for _, _, p in items)
        price_max = max(p for _, _, p in items)
        entry = {
            'store': store_label, 'brand': brand or 'N/D', 'model': model, 'groundType': ground,
            'price': price, 'shipping': parse_price(rep_row.get('delivery_cost')) or 0,
            'currency': 'EUR',
            'url': rep_row.get('aw_deep_link'), 'imageUrl': rep_row.get('aw_image_url'), 'sizes': sizes,
        }
        if price_max > price:
            entry['priceMax'] = price_max
            entry['sizePrices'] = sorted(
                ({'size': dot_size(sz), 'price': p, 'url': r.get('aw_deep_link')} for r, sz, p in items),
                key=lambda sp: size_sort_key(sp['size']),
            )
        results.append(tag(entry, kids, False))
        n += 1
    print(f'{store_label}:', n)

# ---------- CLOVIS CALÇADOS BR (Awin, calzado general, BRL) ----------
# category_id/category_name vienen vacíos en TODAS las filas (mismo caso
# que DeporteOutlet/ProSoccer), pero acá SÍ hay una señal de categoría
# confiable real: product_type, con una categoría dedicada real de botas
# de fútbol de hombre ("Masculino - Chuteira") -- el resto del feed
# (8.198 productos) es calzado general BR: tenis, sandalias, tamancos,
# bolsas, mochilas, chinelos, etc, nada de eso pasa este filtro.
# "Infantil - Menino - Chuteira" (botas de niño) entra desde 2026-10-09
# con ageGroup "kids", igual que el resto de tiendas.
#
# Dentro de "Masculino - Chuteira" el título real distingue el terreno en
# portugués: "Futsal"/"Indoor" (cancha techada) va como sala (groundType
# "IC", ver classify()), "Society" (césped sintético de 7, tipo AG) y "Campo"
# (césped natural, tipo FG) son terreno real de fútbol al aire libre y sí
# se incluyen -- confirmado por foto un muestreo de 8 productos
# distintos (Penalty/Umbro/Topper/Dalponte/Nike, Society y Campo): todas
# botas de tacos reales, ninguna zapatilla urbana ni de otro deporte.
#
# El feed no trae talles multiplicados por fila (una fila = un color +
# un talle ya en stock, confirmado: ninguno de los 84 "Masculino -
# Chuteira" repite el mismo modelo+color con otro talle), así que no
# hace falta agrupar por estilo como en mine_blaz_awin -- cada fila ES
# ya un producto propio con una sola talla.
CLOVIS_TAIL_RE = re.compile(r'\s+[A-ZÀ-Ü][A-ZÀ-Ü/\s]*\s+\d{1,3}$')

def clean_clovis_model(title):
    t = norm_title(title)
    t = re.sub(r'^Chuteira\s+(Masculina|Unissex)\s+', '', t, flags=re.I)
    t = re.sub(r'^Chuteira\s+', '', t, flags=re.I)
    t = re.sub(r'^(Campo|Society)\s+', '', t, flags=re.I)
    # cuando el título no tenía " - código" (norm_title no cortó nada),
    # sacar a mano el color+talle finales que quedan pegados.
    t = CLOVIS_TAIL_RE.sub('', t)
    return t.strip()

def infer_ground_clovis(title):
    if re.search(r'\bcampo\b', title, re.I):
        return 'FG'
    if re.search(r'\bsociety\b', title, re.I):
        return 'AG'
    return infer_ground(title)

def mine_clovis():
    if not os.path.exists(f"{FEEDS}/CLOVIS_BR.csv"):
        print('ClovisCalcadosBR: feed not found, skipped')
        return
    n = 0
    with open(f"{FEEDS}/CLOVIS_BR.csv", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            if row.get('product_type') not in ('Masculino - Chuteira', 'Infantil - Menino - Chuteira'):
                continue
            title = row.get('product_name') or ''
            flags = classify(title, kids=row.get('product_type', '').startswith('Infantil'))
            if not flags:
                continue
            if row.get('in_stock') != '1':
                continue
            price = parse_price(row.get('search_price'))
            if not price:
                continue
            size = (row.get('Fashion:size') or '').strip()
            results.append(tag({
                'store': 'ClovisCalcadosBR',
                'brand': (row.get('brand_name') or '').strip() or 'N/D',
                'model': clean_clovis_model(title),
                'groundType': infer_ground_clovis(title),
                'price': price,
                # el feed no trae columna de costo de envío (no está entre
                # las columnas pedidas al armar la URL vía la feed-list
                # API) -- 0 en vez de inventar un número que la tienda no
                # publicó, mismo criterio que DecathlonIE.
                'shipping': 0,
                'currency': 'BRL',
                'url': row.get('aw_deep_link'),
                'imageUrl': row.get('aw_image_url'),
                'sizes': [size] if size else [],
            }, *flags))
            n += 1
    print('ClovisCalcadosBR:', n)

# ---------- FUTBOLEMOTION (TradeTracker, no Awin) ----------
# Esquema propio: CSV separado por ";", categoryPath/gender/size propios. Lo
# baja refresh_boots.py justo antes de llamar a este script.
def futbolemotion_shipping(price):
    """futbolemotion.com/es/informacioncompra/envio (España, 2026-12-29): 4,99 EUR, gratis desde 60.
    El feed no trae envío y hasta ese día se guardaba 0 ("envío gratis" falso en 947 ofertas)."""
    return 0 if price >= 60 else 4.99


def mine_futbolemotion():
    if not os.path.exists(FUTBOLEMOTION_SNAPSHOT):
        print('FutbolEmotion: snapshot not found, skipped')
        return
    groups = {}
    with open(FUTBOLEMOTION_SNAPSHOT, newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f, delimiter=';'):
            cat = row.get('categoryPath') or ''
            if not cat.startswith(('Botas de fútbol', 'Zapatillas fútbol sala')):
                continue
            name = (row.get('name') or '').strip()
            if not name or not classify(name):
                continue
            price = parse_price(row.get('price'))
            if not price:
                continue
            # availability='preorder' (visto 2026-09-21) o stock<=0 no se puede
            # comprar hoy -- esa talla no cuenta como disponible.
            if (row.get('availability') or 'in stock') != 'in stock':
                continue
            try:
                stock = int(row.get('stock') or 1)
            except ValueError:
                stock = 1
            if stock <= 0:
                continue
            # "product ID" es "{colorwayId}_{varianteId}" -- el prefijo
            # agrupa talla dentro de UN colorway real. Agrupar por nombre
            # en vez de esto mezclaba colorways de precio distinto bajo
            # una oferta (bug real confirmado 2026-09-13/14, ej. "adidas
            # Predator Elite L AG" juntaba una variante roja a 228.99 con
            # una naranja a 155.99 -- 197 de 568 nombres de FutbolEmotion
            # lo tenían).
            key = (row.get('product ID') or '').split('_')[0] or name.lower()
            groups.setdefault(key, []).append(row)
    n = 0
    for key, rows in groups.items():
        rep = min(rows, key=lambda r: parse_price(r.get('price')) or 1e9)
        name = (rep.get('name') or '').strip()
        brand = (rep.get('brand') or name.split(' ')[0]).strip()
        kids, indoor = classify(name, indoor=(rep.get('categoryPath') or '').startswith('Zapatillas fútbol sala'))
        to_eu = eu_size_from_futbolemotion_kids if kids else eu_size_from_futbolemotion
        sizes = sorted(
            {s for s in ((brand.lower() == 'adidas' and adidas_uk(r.get('size', ''))) or to_eu(r.get('size', ''))
                         for r in rows) if s},
            key=size_sort_key,
        )
        if not sizes:
            # ninguna talla adulta con equivalencia EU (solo Y/C de niño) --
            # sin talla real no hay forma de filtrar ni de saber qué queda.
            continue
        ground = infer_ground(name, rep.get('categories', ''))
        results.append(tag({
            'store': 'FutbolEmotion', 'brand': brand, 'model': name, 'groundType': ground,
            'price': parse_price(rep.get('price')), 'shipping': futbolemotion_shipping(parse_price(rep.get('price'))),
            'currency': 'EUR',
            'url': rep.get('productURL'), 'imageUrl': rep.get('imageURL_large') or rep.get('imageURL'), 'sizes': sizes,
            # Sin esto (hasta 2026-12-28) sus botas nunca se fundían con las de
            # otras tiendas: 563 de 818 estaban repetidas en otra ficha.
            'eans': sorted({(r.get('GTIN') or '').strip() for r in rows} - {''}),
            'style': (rep.get('MPN') or '').strip(),
        }, kids, indoor))
        n += 1
    print('FutbolEmotion:', n)

# ---------- FUTBOL FACTORY (TradeTracker 32066), 2026-12-29 ----------
# El feed no trae tallas: salen de futbolfactory_feed.py (sin ellas la bota no entra).
def ff_eu_size(size, eq):
    """'8 US' + 'EU 41 · UK 7' -> '41'; '40 1/2' -> '40.5'. Sin sistema es EU (lo dice la tienda)."""
    m = re.search(r'\bEU (\d{2}(?: [12]/[23])?)', eq) or re.fullmatch(r'(\d{2}(?:[.,]5| [12]/[23])?)', size.strip())
    return m[1].replace(' 1/2', '.5').replace(',', '.') if m else ''


def mine_futbolfactory():
    snap, n = ff.load(), 0
    for r in ff.rows() if snap and os.path.exists(ff.FEED) else ():
        cat, s = r['categories'], snap.get(r['sku'])
        if cat not in ('Botas de fútbol', 'Botas de fútbol multitaco', 'Zapatillas de fútbol sala') or not s or not classify(r['name']):
            continue
        sizes = sorted({x for a, eq, _ in s['sizes'] if (x := ff_eu_size(a, eq))}, key=size_sort_key)
        if not sizes:
            continue
        model = re.sub(r'^(botas|zapatillas) de f[uú]tbol( sala)?\s+', '', r['name'], flags=re.I)
        price = ff.price_of(r)
        results.append(tag({
            'store': 'Futbol Factory', 'brand': r['brand'], 'model': model,
            'groundType': infer_ground(model) or ('TF' if 'multitaco' in cat else ''),
            'price': price, 'shipping': ff.shipping(price), 'currency': 'EUR',
            'url': r['productURL'], 'imageUrl': r['imageURL'], 'sizes': sizes, 'eans': [], 'style': r['MPN'].strip(),
        }, *classify(model, kids=ff.is_kids(r), indoor='sala' in cat)))
        n += 1
    print('Futbol Factory:', n)


# ---------- PRO:DIRECT ESPAÑA (Shopify, sin feed de afiliados) ----------
# prodirect_es_boots_feed.py deja el JSON (sábado todo el sitemap, las demás
# noches solo lo que tenía stock). Enlace directo: lo monetiza Skimlinks.
# Envío estándar a la UE 3,62 EUR, medido con el estimador de Shopify.
PRODIRECT_GROUND = {"firmground": "FG", "softground": "SG", "artificialgrass": "AG",
                    "astroturf": "TF", "multiground": "MG", "turf": "TF"}


def _prodirect_size(v):
    # Pro:Direct escribe las tallas de adidas con fracciones Unicode ("39 ⅓");
    # el resto del catálogo usa "39 1/3" (adidas) y "42.5" (Foot-Store).
    return dot_size(v.replace(' ⅓', ' 1/3').replace(' ⅔', ' 2/3').replace(' ½', '.5'))


def mine_prodirect():
    path = f"{FEEDS}/PRODIRECT_ES_BOOTS.json"
    if not os.path.exists(path):
        print('ProDirectES: feed not found, skipped')
        return
    if shop.prodirect_boots_hidden(path):
        print('ProDirectES: OCULTA, la tienda nos bloquea hace 7+ días')
        return
    n = 0
    for p in json.load(open(path)):
        title = p.get('title') or ''
        # "para niños" en el título; sala por la etiqueta de terreno "indoor"
        # (17 botas, antes entraban sin terreno).
        flags = classify(title, indoor=p.get('ground') == 'indoor')
        if not flags:
            continue
        vs = p['variants']
        sizes = sorted({_prodirect_size(v['size']) for v in vs}, key=size_sort_key)
        price = min(v['price'] for v in vs)
        price_max = max(v['price'] for v in vs)
        ground = infer_ground(title) or PRODIRECT_GROUND.get(p.get('ground') or '', '')
        entry = {
            'store': 'Pro:Direct ES', 'brand': p.get('brand') or 'N/D', 'model': title, 'groundType': ground,
            'price': price, 'shipping': 3.62, 'currency': 'EUR',
            'url': p['url'], 'imageUrl': p.get('image') or '', 'sizes': sizes,
            'eans': sorted({v['ean'] for v in vs} - {''}),
            'style': p.get('style') or '',
        }
        if price_max > price:
            entry['priceMax'] = price_max
            entry['sizePrices'] = sorted(({'size': _prodirect_size(v['size']), 'price': v['price'], 'url': p['url']} for v in vs),
                                         key=lambda sp: size_sort_key(sp['size']))
        results.append(tag(entry, *flags))
        n += 1
    print('ProDirectES:', n)


# ---------- REEBOK DE (Awin aid 121508, aprobado 2026-10-04) ----------
# Feed MIXTO (camisetas, ropa, zapatillas) sin categoría útil: las botas se
# reconocen por "Fußballschuh" en el título ("Reebok - Sidewinder 26 Elite FG
# Fußballschuhe, NEON CHERRY/..., Größe: 42"). Una fila por talla; se agrupa
# por parent_product_id (= colorway, cada color es su propia oferta). El
# código de artículo Reebok de la URL (".../sidewinder-26-elite-fg-100261669-
# 261669") es el código de fabricante del colorway; product_GTIN funde con
# Pro:Direct (que llama "Premier"/"Club" a lo que Reebok llama Elite/League).
# Reebok UK (Awin 121516, aprobado 2026-10-25): el MISMO catálogo de
# reebok.eu/en-gb en inglés ("... FG Football Boots, ..., Size: 42") y en
# GBP, con los mismos EAN y parent_product_id: se funde por EAN con la de DE.
REEBOK_FEEDS = [('REEBOK_DE.csv', 'Reebok DE', 'EUR', 'Fußballschuh'),
                ('REEBOK_UK.csv', 'Reebok UK', 'GBP', 'Football Boot')]


def mine_reebok(fname, store, currency, boot_word):
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store}: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            title = row.get('product_name') or ''
            if boot_word not in title or row.get('in_stock') != '1':
                continue
            if EXCLUDE_KEYWORDS.search(title) or GIGASPORT_KIDS_RE.search(title):
                continue
            if parse_price(row.get('search_price')) and row.get('parent_product_id'):
                groups.setdefault(row['parent_product_id'], []).append(row)
    n = 0
    for rows in groups.values():
        rows.sort(key=lambda r: size_sort_key(r.get('Fashion:size', '')))
        rep = min(rows, key=lambda r: parse_price(r['search_price']))
        model = re.sub(r'^Reebok\s*-\s*', '', rep['product_name'].split(',')[0])
        model = re.sub(r'\s*(Fußballschuhe?|Football Boots?)\b', '', model).strip()
        code = re.search(r'-(\d{9})-\d+\?', rep.get('merchant_deep_link') or '')
        prices = [parse_price(r['search_price']) for r in rows]
        entry = {
            'store': store, 'brand': 'Reebok', 'model': model, 'groundType': infer_ground(model),
            # delivery_cost del feed es falso (DE: siempre 0/vacío; UK: siempre
            # 5.99). Medido en reebok.eu/pages/shipping-delivery: gratis desde
            # 50, si no 5,99 (EUR en la UE, GBP en Reino Unido).
            'price': min(prices), 'shipping': 0 if min(prices) >= 50 else 5.99,
            'currency': currency,
            'url': rep['aw_deep_link'], 'imageUrl': rep['aw_image_url'],
            'sizes': [dot_size(r['Fashion:size']) for r in rows if r.get('Fashion:size')],
            'eans': sorted({(r.get('product_GTIN') or '').strip() for r in rows} - {''}),
            'style': code.group(1) if code else '',
        }
        if max(prices) > min(prices):
            entry['priceMax'] = max(prices)
            entry['sizePrices'] = [{'size': dot_size(r['Fashion:size']), 'price': p, 'url': r['aw_deep_link']}
                                   for r, p in zip(rows, prices)]
        results.append(entry)
        n += 1
    print(f'{store}:', n)

# ---------- UMBRO UK (impact.com, catálogo 39004, 2026-11-18) ----------
# Esquema Google (download_feeds.py lo traduce del TXT de impact). Botas =
# product_type "Boots" o título de bota (UMBRO_BOOT_RE); en "Boots" también cae alguna zapatilla
# de calle ("Speciali Tr Suede Flap Trainer"), fuera por "Trainer". Talla
# "8.5 (EU 43)": se usa la EU. Niño: "Kids" en el título o tallas 11C/1Y.
# sale_price siempre lleno (precio cobrado). Envío umbro.co.uk: 3,99 GBP,
# gratis desde 60.
# Además de "Boots", ~60 botas viven en "Sale"/"Boot Sale"/"Pertemba Clearance"/
# "Footwear"/"Tocco"... (revisión 2026-11-18): se toman también por el título.
UMBRO_BOOT_RE = re.compile(r'\b(fg|sg|ag|tf|ic|firm ground|soft ground|artificial grass|astro|football boots?|indoor court)\b', re.I)
UMBRO_EU_RE = re.compile(r'\(EU\s*([\d.]+)\)')

def mine_umbro():
    fname, store = 'UMBRO_UK.csv', 'Umbro UK'
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store}: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8-sig', errors='replace') as f:
        for row in csv.DictReader(f):
            title = row.get('title') or ''
            if not (row.get('product_type') == 'Boots' or UMBRO_BOOT_RE.search(title)) or re.search(r'\btrainer\b', title, re.I):
                continue
            if not classify(title) or not gs_price(row):
                continue
            groups.setdefault(row.get('item_group_id') or row.get('id'), []).append(row)
    n = 0
    for rows in groups.values():
        rep = min(rows, key=gs_price)
        prices = [gs_price(r) for r in rows]
        eu = lambda r: (UMBRO_EU_RE.search(r.get('size') or '') or [None, ''])[1]
        kids = any(re.match(r'\d+[CY]\b', r.get('size') or '') for r in rows)
        # "Football Boot"/"Astro Boot" sobran en el nombre; el terreno ya va en groundType.
        model = re.sub(r'\s+(Astro|(Football\s+)?(Court\s+)?Boots?)\b', '', re.sub(r'^Umbro\s+', '', rep['title'])).strip()
        ground = 'AG' if re.search(r'artificial grass|\bastro\b|\b3g\b|\bag\b', rep['title'], re.I) else infer_ground(model)
        entry = {
            'store': store, 'brand': 'Umbro', 'model': model, 'groundType': ground,
            'price': min(prices), 'shipping': 0 if min(prices) >= 60 else 3.99, 'currency': 'GBP',
            'url': rep['aw_deep_link'], 'imageUrl': rep['image_link'],
            'sizes': sorted({eu(r) for r in rows} - {''}, key=size_sort_key),
            'eans': sorted({(r.get('gtin') or '').strip() for r in rows} - {''}),
            'style': (rep.get('mpn') or '').strip(),
        }
        if max(prices) > min(prices):
            entry['priceMax'] = max(prices)
            entry['sizePrices'] = sorted(({'size': eu(r), 'price': p, 'url': r['aw_deep_link']}
                                          for r, p in zip(rows, prices) if eu(r)), key=lambda sp: size_sort_key(sp['size']))
        indoor = bool(re.search(r'\b(ic|indoor|court)\b', rep['title'], re.I))  # "Team Ic" = sala
        results.append(tag(entry, *classify(rep['title'], kids=kids, indoor=indoor)))
        n += 1
    print(f'{store}:', n)

# ---------- adidas Chile (Awin 79922, aprobado 2026-10-07) ----------
# Feed en pesos chilenos (CLP), una fila por talla. Botas = categoría
# "Zapatos de Fútbol/..." con custom_1 == "Adult" (las de niño son "Kids").
# El product_name del feed viene duplicado y con un bug de reemplazo de
# color ("PRojoator" por Predator) en la segunda mitad: se usa solo la primera.
# Tallas "US 8.5" / "US H 8.5 / M 9.5" (hombre) o "US 5" (Mujer = hombre + 1.5);
# se pasan a EU con la tabla real de adidas (UK -> EU, 1 UK = 4/3 EU), mismo
# formato "42 2/3" que adidas ES. Talla desconocida: se omite, no se inventa.
# El feed no trae costo de envío y adidas.cl está detrás de un WAF que bloquea
# el fetch (403), así que no se pudo medir: shipping 0 = "no publicado", mismo
# criterio que DecathlonIE/Clovis (no se inventa un número).
CL_PREFIX_RE = re.compile(r'^(zapatos|zapatillas|calzado|tacos|guayos)(\s+de)?(\s+f[uú]t?bo[lL])?\s+', re.I)

def cl_model(title):
    t = re.sub(r'^adidas\s+', '', title.strip(), flags=re.I)
    first = t.split()[0].lower()
    parts = re.split(rf'\s+(?={re.escape(first)}\s)', t, maxsplit=1, flags=re.I)
    return CL_PREFIX_RE.sub('', parts[0]).strip()

def cl_eu_size(v, female):
    m = re.match(r'US\s+(?:H\s+)?(\d+(?:\.\d+)?)', v.strip())
    if not m:
        return None
    uk = float(m.group(1)) - (1.5 if female else 0.5)
    eu = 36 + (uk - 3.5) * 4 / 3
    if uk < 3.5 or uk > 14 or abs(uk * 2 - round(uk * 2)) > 1e-9:
        return None
    whole, frac = int(eu + 1e-9), round(eu - int(eu + 1e-9), 2)
    return str(whole) + {0.0: '', 0.33: ' 1/3', 0.67: ' 2/3'}[frac]

def infer_ground_cl(title):
    t = title.lower()
    if re.search(r'terreno firme\s*/\s*(pasto|terreno) artificial', t):
        return 'FG/AG'
    if re.search(r'terreno firme|firm ground', t):
        return 'FG'
    if re.search(r'pasto (artificial|sint[eé]tico)|terreno artificial|c[eé]sped artificial', t):
        return 'AG'
    return 'MG' if re.search(r'multi-?terreno|flexible ground', t) else ''

# adidas Chile / México / Colombia (Awin 79922 / 79918 / 79924): tienda, feed, moneda. MX y CO llegan ya
# traducidos al esquema de CL por download_feeds.py (adidas_latam_feed.py): la talla de MX ("MX 5") viene
# como "US 7", así que cl_eu_size sirve igual.
ADIDAS_LATAM = [('AdidasCL', 'ADIDAS_CL.csv', 'CLP'), ('AdidasMX', 'ADIDAS_MX.csv', 'MXN'), ('AdidasCO', 'ADIDAS_CO.csv', 'COP')]

def mine_adidas_latam(store, fname, currency):
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store}: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            if not (row.get('merchant_category') or '').startswith('Zapatos de Fútbol') or row.get('custom_1') != 'Adult':
                continue
            if row.get('in_stock') != '1' or EXCLUDE_KEYWORDS.search(row.get('product_name') or ''):
                continue
            style = (row.get('merchant_product_id') or '').rsplit('-', 1)[0]
            if style and parse_price(row.get('search_price')):
                groups.setdefault(style, []).append(row)
    n = 0
    for style, rows in groups.items():
        rep = min(rows, key=lambda r: parse_price(r['search_price']))
        model = cl_model(rep['product_name'])
        female = rep.get('Fashion:suitable_for') == 'Female'
        sizes = {}
        for r in rows:
            eu = cl_eu_size(r.get('Fashion:size', ''), female)
            if eu:
                sizes[eu] = r
        sizes = dict(sorted(sizes.items(), key=lambda kv: size_sort_key(kv[0])))
        prices = [parse_price(r['search_price']) for r in sizes.values()] or [parse_price(rep['search_price'])]
        entry = {
            'store': store, 'brand': 'Adidas', 'model': model, 'groundType': infer_ground_cl(model),
            'price': min(prices), 'shipping': 0, 'currency': currency,
            'url': rep['aw_deep_link'], 'imageUrl': rep['aw_image_url'], 'sizes': list(sizes),
            'eans': sorted({(r.get('product_GTIN') or '').strip() for r in rows} - {''}),
            'style': style,
        }
        if max(prices) > min(prices):
            entry['priceMax'] = max(prices)
            entry['sizePrices'] = [{'size': k, 'price': p, 'url': r['aw_deep_link']} for (k, r), p in zip(sizes.items(), prices)]
        results.append(entry)
        n += 1
    print(f'{store}:', n)

# ---------- FORUM SPORT (Awin 23805) ----------
# Hasta 2026-10-09 solo entraban sus botas cruzadas a mano en los 71 legacy;
# el resto (≈1.150 colorways, ~400 de niño y ~260 de sala) nunca. Categoría
# fiable en product_type ("fútbol > botas de futbol [niño] <terreno>",
# "fútbol > botas fútbol sala [niño]"), una fila por talla y parent_product_id
# = colorway (un solo precio y color por padre, medido). El nombre lleva la
# categoría pegada al final ("Adidas f50 elite ag botas de futbol cesped
# artificial") y ese terreno de la categoría no es fiable (la Copa Mundial FG
# figura como "cesped artificial"): el terreno sale del código del nombre y la
# categoría solo como último recurso. mpn: solo el de adidas ("JQ0399") es
# estilo-color; el de Nike/Puma suele ser solo estilo (todos los colores), así
# que no se usa para fundir -- para eso están los EAN.
FORUM_CAT_GROUND = (('cesped natural', 'FG'), ('artificial', 'AG'), ('multitaco', 'TF'))
FORUM_CODE_RE = re.compile(r'^(?:fg|ag|tf|mg|sg|ic|in|it|tt|mxsg|ll|ii|iii|iv|vi|vii|viii|ix|xi|xii|xg)$', re.I)


def forum_model(name):
    base = re.sub(r'\s+botas?\s+(de\s+)?f[uú]tbol\b.*$', '', name.strip(), flags=re.I)
    return ' '.join('/'.join(p.upper() if FORUM_CODE_RE.match(p) else p[:1].upper() + p[1:] for p in w.split('/'))
                    for w in base.split())


def mine_forumsport():
    path = f"{FEEDS}/FORUMSPORT.csv"
    if not os.path.exists(path):
        print('ForumSport: feed not found, skipped')
        return
    by_parent = {}
    with open(path, newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            if not (row.get('product_type') or '').startswith('fútbol > botas'):
                continue
            if (row.get('stock_status') or 'in_stock') != 'in_stock' or not parse_price(row.get('search_price')):
                continue
            if not classify(row.get('product_name')):
                continue
            by_parent.setdefault(row.get('parent_product_id') or row.get('aw_product_id'), []).append(row)
    n = 0
    for parent, rows in by_parent.items():
        rep = min(rows, key=lambda r: (parse_price(r.get('search_price')), r.get('aw_product_id')))
        cat = rep.get('product_type') or ''
        sizes = sorted({dot_size(r.get('Fashion:size') or '') for r in rows if re.match(r'^\d', (r.get('Fashion:size') or '').strip())},
                       key=size_sort_key)
        if not sizes:
            continue
        model = forum_model(rep.get('product_name') or '')
        ground = infer_ground(model) or next((g for k, g in FORUM_CAT_GROUND if k in cat), '')
        mpn = (rep.get('mpn') or '').strip()
        results.append(tag({
            'store': 'ForumSport', 'brand': (rep.get('brand_name') or model.split(' ')[0]).strip(), 'model': model,
            'groundType': ground,
            'price': parse_price(rep.get('search_price')), 'shipping': parse_price(rep.get('delivery_cost')) or 0,
            'currency': 'EUR',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url'), 'sizes': sizes,
            'eans': sorted({(r.get('product_GTIN') or '').strip() for r in rows} - {''}),
            # Solo adidas y Puma: el de Nike ("DC8466") y Mizuno viene sin el color.
            **({'style': mpn} if re.fullmatch({'Adidas': r'[A-Z]{2}\d{4}', 'Puma': r'\d{6}-\d{2}'}.get(rep.get('brand_name'), '$^'), mpn) else {}),
        }, *classify(model, kids='niño' in cat or rep.get('Fashion:suitable_for') == 'INFANTIL', indoor='sala' in cat)))
        n += 1
    print(f'ForumSport: {n}')


if __name__ == '__main__':
    mine_adidas_es()
    mine_adidas_es('AdidasPT', 'ADIDAS_PT.csv')
    mine_blaz_awin('SPORTISGOOD_ES.csv', 'SportIsGoodES')
    mine_blaz_awin('FOOTSTORE_ES.csv', 'FootStoreES')
    mine_decathlon()
    mine_google_shopping_fr('FOOTSTORE_FR.csv', 'FootStoreFR')
    mine_google_shopping_fr('SPORTISGOOD_FR.csv', 'SportIsGoodFR')
    mine_deporte_outlet()
    mine_prosoccer()
    mine_gigasport('GIGASPORT_DE.csv', 'GigasportDE', GIGASPORT_DE_BOOT_CATS)
    mine_gigasport('GIGASPORT_CH.csv', 'GigasportCH', GIGASPORT_DE_BOOT_CATS)
    mine_gigasport('GIGASPORT_FR.csv', 'GigasportFR', GIGASPORT_FR_BOOT_CATS)
    mine_clovis()
    mine_futbolemotion()
    mine_forumsport()
    mine_futbolfactory()
    # Último a propósito: si una bota de Pro:Direct es la misma (EAN) que una
    # de otra tienda, se suma a esa ficha y la ficha conserva su id.
    mine_prodirect()
    # Después de Pro:Direct: las Reebok que ya tenía (mismo EAN) suman su
    # oferta a esa ficha y la ficha conserva su id.
    for feed in REEBOK_FEEDS:
        mine_reebok(*feed)
    # adidas CL / MX / CO: sus botas comparten código de estilo con adidas ES/PT.
    for store in ADIDAS_LATAM:
        mine_adidas_latam(*store)
    mine_umbro()

    # Guardia real, un solo punto para las 13 tiendas de arriba (mismo
    # espíritu que EXCLUDE_KEYWORDS): sin foto la card sale como caja
    # beige vacía (pedido explícito del usuario, 2026-09-22) -- se
    # descarta acá antes de escribir el JSON en vez de en cada mine_*.
    before = len(results)
    results[:] = [r for r in results if (r.get('imageUrl') or '').strip()]
    if before != len(results):
        print(f'sin foto (descartadas): {before - len(results)}')

    print('TOTAL:', len(results))
    with open(OUT_PATH, 'w') as out:
        json.dump(results, out, ensure_ascii=False, indent=1)
