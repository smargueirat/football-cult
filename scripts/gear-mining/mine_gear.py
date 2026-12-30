#!/usr/bin/env python3
"""Mina pelotas y guantes de arquero de fútbol adulto reales de los mismos
feeds Awin ya usados para camisetas/botas (cache /tmp/feeds/*.csv del scan
diario -- no hace su propia descarga). Escribe mined_balls.json y
mined_gloves.json, entrada de refresh_gear.py.

Cobertura real (2026-09-17, ver src/data/README de contexto en el
commit): Foot-Store ES/FR, Sport is Good ES/FR (backend "Blaz Awin",
mismo esquema/parent_product_id ya usado para botas), Deporte Outlet
(sin categoría confiable, filtro por título como ya hace mine_boots.py),
Gigasport AT/DE, CH, FR (merchant_product_category_path). adidas ES/PT,
Forum Sport, Decathlon Irlanda y Pro Soccer chequeados y descartados por
volumen real bajo o nulo -- no vale la pena el mantenimiento de una
función dedicada por tan poco.
"""
import atexit, csv, glob, html, re, json, os, shutil, tempfile, time
import unicodedata
import urllib.parse

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys_path_boots = os.path.join(SCRIPT_DIR, "..", "boots-mining")
import sys
sys.path.insert(0, os.path.abspath(sys_path_boots))
from mine_boots import SPORT_EXCLUDE, futbolemotion_shipping, parse_price, dot_size, size_sort_key, norm_title, EXCLUDE_KEYWORDS  # noqa: E402
sys.path.append(os.path.join(SCRIPT_DIR, "..", "catalog-mining"))
from extract import match_team, team_re_all  # noqa: E402
import futbolfactory_feed as ff  # noqa: E402

TEAMS = team_re_all()

FEEDS = os.environ.get("FEED_DIR", "/tmp/feeds")

BALLS_OUT = os.path.join(SCRIPT_DIR, "mined_balls.json")
GLOVES_OUT = os.path.join(SCRIPT_DIR, "mined_gloves.json")
APPAREL_OUT = os.path.join(SCRIPT_DIR, "mined_apparel.json")
TRAINING_OUT = os.path.join(SCRIPT_DIR, "mined_training.json")

balls_results = []
gloves_results = []
apparel_results = []
training_results = []

# Mismo motivo que mine_boots.py: "fútbol americano" comparte la palabra
# "balón"/"ball" en varios idiomas con el fútbol real.
AMERICAN_FOOTBALL_RE = re.compile(r"americano|american football|football am[ée]ricain", re.I)
KIDS_RE = re.compile(r"\bjunior\b|\bni[ñn]os?\b|\benfants?\b|\bkinder\b", re.I)

# Encontrado 2026-09-18 (reporte real del usuario, "las pelotas no son
# balones de fútbol de verdad"): Deporte Outlet no tiene categoría
# confiable para pelotas (ver mine_deporte_outlet_category), así que el
# filtro por título ['balón','fútbol'] también dejaba pasar memorabilia
# de coleccionista de la marca SIGNABLES ("Inter Miami Lionel Messi #10
# Balón de fútbol Artículo de coleccionista 14 cm..." -- una réplica
# firmada de exhibición, no una pelota para jugar). 32 productos reales
# confirmados contaminados, todos de esta marca/categoría.
COLLECTIBLE_RE = re.compile(r"coleccionista|collector'?s?\b|signable|mystery box|\bfunko\b", re.I)

# Ropa/accesorios que el feed titula "Balón de fútbol ..." (ver el filtro final de pelotas).
NOT_A_BALL_RE = re.compile(r"conjunto de f[uú]tbol|\d+ piezas|\bkit pumero\b|espinillera|\bkicker\b|\bfutbol[ií]n|dodgeball|inflable|sensoriomotor", re.I)

# custom_1 en Foot-Store/Sport is Good ES viene inconsistente entre filas
# del MISMO feed: a veces "9" pelado, a veces "Taille 9" -- confirmado
# real con Joma Area 19 (3 tallas, las 3 con el prefijo), rompía el
# orden porque size_sort_key espera el número al principio.
KID_AGE_SIZE = re.compile(r'\d\s*(ans|años|mois|meses)\b(?!\s*\+)', re.I)  # '15 ans +' es adulto

def clean_size(v):
    v = (v or '').strip()
    v = re.sub(r'^taille\s+', '', v, flags=re.I)
    return dot_size(v)

# Los feeds de Foot-Store/Sport is Good se recorren una vez por categoría (~30) y el de SIG FR pesa
# 3 GB: 13 min solo de releerlo. Se lee una vez y se guarda la copia con las filas de los
# departamentos que usamos y las columnas que se leen abajo (2026-12-29).
_SLIM_COLS = {'merchant_category', 'parent_product_id', 'merchant_product_id', 'product_name', 'search_price', 'custom_1',
              'brand_name', 'colour', 'delivery_cost', 'aw_deep_link', 'aw_image_url', 'ean', 'mpn', 'product_type', 'title',
              'sale_price', 'price', 'size', 'item_group_id', 'brand', 'color', 'shipping', 'image_link', 'gtin'}
_slim_dir = None


def _slim(fname):
    global _slim_dir
    if _slim_dir is None:
        for old in glob.glob(os.path.join(os.path.realpath(FEEDS), 'gear_slim_*')):  # de una corrida matada
            if time.time() - os.path.getmtime(old) > 7200:
                shutil.rmtree(old, ignore_errors=True)
        _slim_dir = tempfile.mkdtemp(prefix='gear_slim_', dir=os.path.realpath(FEEDS))
        atexit.register(shutil.rmtree, _slim_dir, ignore_errors=True)
    out = os.path.join(_slim_dir, fname)
    if not os.path.exists(out):
        with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8', errors='replace') as f, open(out, 'w', newline='', encoding='utf-8') as g:
            rd = csv.reader(f)
            head = next(rd)
            keep = [i for i, c in enumerate(head) if c in _SLIM_COLS]
            cat = next(i for i, c in enumerate(head) if c in ('merchant_category', 'product_type'))
            w = csv.writer(g)
            w.writerow([head[i] for i in keep])
            for r in rd:
                if len(r) > cat and r[cat].split('>')[0].strip() in TRAINING_DEPARTMENTS:
                    w.writerow([r[i] if i < len(r) else '' for i in keep])
    return out


# ---------- ESQUEMA "BLAZ AWIN" (Foot-Store ES, Sport is Good ES) ----------
# Mismo backend/esquema ya usado por mine_blaz_awin() en mine_boots.py:
# merchant_category confiable ("Football > Ballon de football > Adulte >
# ..." / "Football > Gants de gardien > Adulte > ..."), parent_product_id
# agrupa colorway real (una fila por talla).
def mine_blaz_category(fname, store_label, category_kw, out_list, exclude_extra=None, cat_ok=None, type_of=None):
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store_label}: feed not found, skipped')
        return
    groups = {}
    cat_by_key = {}
    with open(_slim(fname), newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            mc = row.get('merchant_category') or ''
            # cat_ok: filtro alternativo para equipamiento de entrenamiento,
            # que NO vive solo bajo "Football > " (hay conos/vallas/aros
            # reales bajo "Training > " y "Multisports > ") y no siempre
            # trae "> Adulte" porque un cono no tiene talla. Ver
            # TRAINING_LEAVES.
            #
            # Rama normal (ropa/guantes/pelotas), encontrada 2026-09-18
            # armando ropa: categorías genéricas de una palabra ("Short",
            # "Chaussettes") también existen como hoja bajo OTROS
            # departamentos del mismo feed ("Training > Short", "Running >
            # Chaussettes" -- ej. Puma Hyrox, Lenz running), así que un
            # simple "in mc" dejaba pasar ropa de fitness/running sin nada
            # de fútbol. Guantes/pelotas no tenían este problema porque su
            # category_kw ya era una frase larga sin ambigüedad ("Gants de
            # gardien", "Ballon de football") -- acá hace falta exigir el
            # departamento real.
            if cat_ok is not None:
                if not cat_ok(mc):
                    continue
            elif not mc.startswith('Football > ') or category_kw not in mc or '> Adulte' not in mc:
                continue
            _key_pre = row.get('parent_product_id') or row.get('merchant_product_id') or (row.get('product_name') or '')
            cat_by_key.setdefault(_key_pre, mc)
            title = row.get('product_name') or ''
            if EXCLUDE_KEYWORDS.search(title) or AMERICAN_FOOTBALL_RE.search(title):
                continue
            if exclude_extra and exclude_extra.search(title):
                continue
            price = parse_price(row.get('search_price'))
            if not price:
                continue
            # Talla de niño ("6 ans", "12 ans") dentro de una categoría Adulte.
            if KID_AGE_SIZE.search(row.get('custom_1') or ''):
                continue
            key = row.get('parent_product_id') or row.get('merchant_product_id') or title
            groups.setdefault(key, []).append(row)
    n = 0
    for key, rows in groups.items():
        rep = min(rows, key=lambda r: parse_price(r.get('search_price')) or 1e9)
        brand = (rep.get('brand_name') or '').strip()
        title = norm_title(rep.get('product_name') or '')
        colour = (rep.get('colour') or '').strip()
        model = f"{title} - {colour}" if colour and colour.lower() not in title.lower() else title
        sizes = sorted({clean_size(r.get('custom_1')) for r in rows if r.get('custom_1', '').strip() and r.get('custom_1', '').strip() != 'TU'},
                        key=size_sort_key)
        price = parse_price(rep.get('search_price'))
        price_max = max((parse_price(r.get('search_price')) or 0) for r in rows)
        size_prices = sorted(
            (
                {'size': clean_size(r.get('custom_1')), 'price': parse_price(r.get('search_price')), 'url': r.get('aw_deep_link')}
                for r in rows
                if r.get('custom_1', '').strip() and r.get('custom_1', '').strip() != 'TU' and parse_price(r.get('search_price')) is not None
            ),
            key=lambda sp: size_sort_key(sp['size']),
        )
        entry = {
            'store': store_label, 'brand': brand or 'N/D', 'model': model,
            'colour': colour or 'N/D',
            'price': price, 'shipping': parse_price(rep.get('delivery_cost')) or 0,
            'currency': 'EUR',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url'), 'sizes': sizes,
            'eans': _eans(rows, 'ean'), 'mpns': _eans(rows, 'mpn'),
        }
        if price_max > price:
            entry['priceMax'] = price_max
            entry['sizePrices'] = size_prices
        if type_of is not None:
            entry['type'] = type_of(cat_by_key.get(key, ''))
        out_list.append(entry)
        n += 1
    print(f'{store_label}:', n)

# ---------- ESQUEMA GOOGLE SHOPPING (Foot-Store FR, Sport is Good FR) ----------
def mine_google_shopping_category(fname, store_label, category_kw, out_list, exclude_extra=None, cat_ok=None, type_of=None):
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store_label}: feed not found, skipped')
        return
    groups = {}
    cat_by_key = {}
    with open(_slim(fname), newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            pt = row.get('product_type') or ''
            # cat_ok: ver el comentario en mine_blaz_category (equipamiento
            # de entrenamiento vive también bajo Training/Multisports).
            #
            # Rama normal: mismo motivo que mine_blaz_category -- exigir el
            # departamento real "Football" (no solo que el texto de la
            # categoría contenga la palabra suelta) para no dejar pasar
            # ropa de Running/Training sin nada de fútbol.
            if cat_ok is not None:
                if not cat_ok(pt):
                    continue
            elif not pt.startswith('Football > ') or category_kw not in pt or 'Adulte' not in pt:
                continue
            title = row.get('title') or ''
            if EXCLUDE_KEYWORDS.search(title) or AMERICAN_FOOTBALL_RE.search(title):
                continue
            if exclude_extra and exclude_extra.search(title):
                continue
            price = parse_price((row.get('sale_price') or row.get('price') or '').replace(' EUR', ''))
            if not price:
                continue
            if KID_AGE_SIZE.search(row.get('size') or ''):
                continue
            # item_group_id viene vacío en TODAS las filas de este feed
            # (confirmado real 2026-09-18, ej. Softee América) -- caer a
            # `id` (el SKU por talla) agrupaba cada talla como su propio
            # "producto" en vez de una sola oferta con varias tallas
            # (bug real, reportado por el usuario como guantes
            # repetidos). brand+title+color es estable entre tallas del
            # mismo producto en este esquema, así que sirve de key real.
            key = row.get('item_group_id') or f"{row.get('brand', '')}|{row.get('title', '')}|{row.get('color', '')}"
            if not key:
                continue
            cat_by_key.setdefault(key, pt)
            groups.setdefault(key, []).append(row)
    n = 0
    for key, rows in groups.items():
        def rp(r):
            return parse_price((r.get('sale_price') or r.get('price') or '').replace(' EUR', ''))
        rep = min(rows, key=lambda r: rp(r) or 1e9)
        brand = (rep.get('brand') or '').strip()
        title = norm_title(rep.get('title') or '')
        colour = (rep.get('color') or '').strip()
        model = f"{title} - {colour}" if colour and colour.lower() not in title.lower() else title
        sizes = sorted({clean_size(r.get('size')) for r in rows if (r.get('size') or '').strip()},
                        key=size_sort_key)
        price = rp(rep)
        price_max = max((rp(r) or 0) for r in rows)
        ship_m = re.search(r':::\s*([\d.]+)\s*EUR', rep.get('shipping', '') or '')
        shipping = float(ship_m.group(1)) if ship_m else 0
        size_prices = sorted(
            (
                {'size': clean_size(r.get('size')), 'price': rp(r), 'url': r.get('aw_deep_link')}
                for r in rows
                if (r.get('size') or '').strip() and rp(r) is not None
            ),
            key=lambda sp: size_sort_key(sp['size']),
        )
        entry = {
            'store': store_label, 'brand': brand or 'N/D', 'model': model,
            'colour': colour or 'N/D',
            'price': price, 'shipping': shipping,
            'currency': 'EUR',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('image_link'), 'sizes': sizes,
            'eans': _eans(rows, 'gtin'), 'mpns': _eans(rows, 'mpn'),
        }
        if price_max > price:
            entry['priceMax'] = price_max
            entry['sizePrices'] = size_prices
        if type_of is not None:
            entry['type'] = type_of(cat_by_key.get(key, ''))
        out_list.append(entry)
        n += 1
    print(f'{store_label}:', n)

# ---------- DEPORTE OUTLET (sin categoría confiable) ----------
# check_kids_gender=False para pelotas: TODO el catálogo de pelotas de
# esta tienda viene etiquetado "Ninos" en su propio custom_2 (confirmado
# real, 71/71 filas -- incluye pelotas talla 5 estándar de partido,
# "Zeus Beach Soccer Balón de fútbol..."), a diferencia de los guantes
# donde sí hay una distinción real adulto/junior que vale la pena
# respetar. Sin este flag, DeporteOutlet nunca aporta ninguna pelota.
def mine_deporte_outlet_category(title_keywords, store_label, out_list, check_kids_gender=True):
    if not os.path.exists(f"{FEEDS}/DEPORTEOUTLET.csv"):
        print(f'{store_label}: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/DEPORTEOUTLET.csv", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            title = row.get('product_name') or ''
            tl = title.lower()
            if not all(k in tl for k in title_keywords):
                continue
            if EXCLUDE_KEYWORDS.search(title) or AMERICAN_FOOTBALL_RE.search(title) or KIDS_RE.search(title) or COLLECTIBLE_RE.search(title):
                continue
            if check_kids_gender:
                gender = (row.get('custom_2') or '').strip().lower()
                if 'nino' in gender or 'niño' in gender:
                    continue
            price = parse_price(row.get('search_price'))
            if not price:
                continue
            key = (row.get('merchant_product_id') or '').split('-')[0]
            if not key:
                continue
            groups.setdefault(key, []).append(row)
    n = 0
    for key, rows in groups.items():
        rep = min(rows, key=lambda r: parse_price(r.get('search_price')) or 1e9)
        brand = (rep.get('brand_name') or '').strip()
        colour = (rep.get('colour') or '').strip()
        title = norm_title(rep.get('product_name') or '')
        model = f"{title} - {colour}" if colour and colour.lower() not in title.lower() else title
        sizes = sorted({dot_size(r.get('size_stock_status', '').strip()) for r in rows if re.match(r'^\d', r.get('size_stock_status', '').strip())},
                        key=size_sort_key)
        out_list.append({
            'store': 'DeporteOutlet', 'brand': brand or 'N/D', 'model': model,
            'colour': colour or 'N/D',
            'price': parse_price(rep.get('search_price')), 'shipping': parse_price(rep.get('delivery_cost')) or 0,
            'currency': 'EUR',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url'), 'sizes': sizes,
            'eans': _eans(rows, 'ean'), 'mpns': _eans(rows, 'mpn'),
        })
        n += 1
    print(f'{store_label}:', n)

# ---------- GIGASPORT (AT/DE, CH, FR) ----------
def mine_gigasport_category(fname, store_label, cats, out_list):
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store_label}: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            cat = row.get('merchant_product_category_path') or ''
            if not any(c in cat for c in cats):
                continue
            title = row.get('product_name') or ''
            if EXCLUDE_KEYWORDS.search(title) or AMERICAN_FOOTBALL_RE.search(title) or KIDS_RE.search(title):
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
        model = norm_title(base_title)
        if brand:
            model = re.sub(r'^' + re.escape(brand) + r'\s+', '', model, flags=re.I)
        model = re.sub(r'^(herren|damen)\s+', '', model, flags=re.I)
        price = min(p for _, _, p in items)
        price_max = max(p for _, _, p in items)
        colour = (rep_row.get('colour') or '').strip()
        entry = {
            'store': store_label, 'brand': brand or 'N/D', 'model': model,
            'colour': colour or 'N/D',
            'price': price, 'shipping': parse_price(rep_row.get('delivery_cost')) or 0,
            'currency': 'EUR',
            'url': rep_row.get('aw_deep_link'), 'imageUrl': rep_row.get('aw_image_url'), 'sizes': sizes,
            'eans': _eans([r for r, _, _ in items], 'ean'),
        }
        if price_max > price:
            entry['priceMax'] = price_max
            entry['sizePrices'] = sorted(
                ({'size': dot_size(sz), 'price': p, 'url': r.get('aw_deep_link')} for r, sz, p in items),
                key=lambda sp: size_sort_key(sp['size']),
            )
        out_list.append(entry)
        n += 1
    print(f'{store_label}:', n)


# ---------- FORUM SPORT (2026-11-17, pedido del dueño: "buscar en todos los catálogos lo que no agregamos") ----------
# El docstring de arriba lo dio por "volumen bajo o nulo", pero el feed actual trae
# 242 guantes de portero adultos y ~84 balones (medido el 17-11). Su taxonomía
# fiable es `product_type` ("fútbol > guantes portero" = adulto; "... infantil"
# aparte); parent_product_id agrupa el colorway y `Fashion:size` trae la talla.
def mine_forumsport_category(types, out_list, strip_re=None, exclude_extra=None, type_key=None, prefix=None):
    # type_key/prefix: ropa -- 'type' de apparel.ts y sustantivo castellano delante del modelo.
    path = f"{FEEDS}/FORUMSPORT.csv"
    if not os.path.exists(path):
        print('ForumSport: feed not found, skipped')
        return
    groups = {}
    with open(path, newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            if (row.get('product_type') or '').strip().lower() not in types:
                continue
            if (row.get('stock_status') or 'in_stock') != 'in_stock' or not parse_price(row.get('search_price')):
                continue
            if row.get('Fashion:suitable_for') == 'INFANTIL':
                continue
            title = row.get('product_name') or ''
            if EXCLUDE_KEYWORDS.search(title) or AMERICAN_FOOTBALL_RE.search(title) or KIDS_RE.search(title):
                continue
            if exclude_extra and exclude_extra.search(title):
                continue
            groups.setdefault(row.get('parent_product_id') or row.get('merchant_product_id') or title, []).append(row)
    n = 0
    for rows in groups.values():
        if type_key:
            rows = [r for r in rows if not (type_key != 'socks' and re.match(r'^(\d{3}|\d{1,2}/\d{1,2}|[3-5]XS.*)$', (r.get('Fashion:size') or '').strip()))]
            if not rows:
                continue
        rep = min(rows, key=lambda r: parse_price(r.get('search_price')))
        brand = (rep.get('brand_name') or '').strip()
        title = norm_title(rep.get('product_name') or '')
        if brand:
            title = re.sub(r'^(?:' + re.escape(brand) + r'\s+)+', '', title, flags=re.I)
        if strip_re:
            title = strip_re.sub('', title).strip(' -')
        title = ' '.join(w[:1].upper() + w[1:] for w in title.split())  # el feed viene en minúsculas
        colour = (rep.get('colour') or '').strip()
        model = f"{title} - {colour}" if colour and colour.lower() not in title.lower() else title
        if prefix:  # el traductor de gearText.ts solo reconoce "<sustantivo> <marca> <resto>"
            model = f"{prefix} {brand} {model}" if brand else f"{prefix} {model}"
        sz = lambda r: (r.get('Fashion:size') or '').strip()
        # ropa: tallas de niño (alturas 92-176, "12/14", 3XS-5XS) no cuentan; las medias sí traen numeración propia
        kid_sz = lambda r: type_key != 'socks' and bool(re.match(r'^(\d{3}|\d{1,2}/\d{1,2}|[3-5]XS.*)$', sz(r)))
        ok = lambda r: not kid_sz(r) and (bool(re.match(r'^\d', sz(r))) or (bool(type_key) and sz(r).upper() not in ('', 'UNICA', 'U')))
        sizes = sorted({dot_size(sz(r)) for r in rows if ok(r)}, key=size_sort_key)
        price = parse_price(rep.get('search_price'))
        price_max = max(parse_price(r.get('search_price')) or 0 for r in rows)
        entry = {
            'store': 'ForumSport', 'brand': brand or 'N/D', 'model': model, 'colour': colour or 'N/D',
            'price': price, 'shipping': parse_price(rep.get('delivery_cost')) or 0, 'currency': 'EUR',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url'), 'sizes': sizes,
            'eans': _eans(rows, 'product_GTIN'), 'mpns': _eans(rows, 'mpn'),
        }
        if price_max > price:
            entry['priceMax'] = price_max
            entry['sizePrices'] = sorted(
                ({'size': dot_size(sz(r)), 'price': parse_price(r.get('search_price')), 'url': r.get('aw_deep_link')}
                 for r in rows if ok(r)),
                key=lambda sp: size_sort_key(sp['size']))
        if type_key:
            entry['type'] = type_key
        out_list.append(entry)
        n += 1
    print('ForumSport:', n)


# Ropa de adidas ES (2026-12-29): categoría -> type de apparel.ts; el nombre manda cuando dice otra prenda.
ADIDAS_ES_TYPES = [
    (None, 'polo', r'^polo\b'), (None, 'set', r'ch[aá]ndal\b|^conjunto'), (None, 'shorts', r'^pantal[oó]n corto|\bshorts?$'),
    (None, 'pants', r'^pantal[oó]n'), (None, 'jacket', r'^(chaqueta|parka|cortavientos|chubasquero)|\bjacket$'), (None, 'sweatshirt', r'^sudadera'),
    (None, 'tshirt', r'^camiseta'), ('Pantalones cortos', 'shorts', None), ('Calcetines', 'socks', None),
    ('Espinilleras', 'shinguards', None), ('Bolsas y bolsos', 'bag', None),
]
# Moda de club que ADIDAS_CL_LIFESTYLE_RE no conoce: no es ropa de fútbol.
ADIDAS_ES_LIFESTYLE_RE = re.compile(r'wiesn|\bfarm\b|lfstlr|seasonal|anthem|spezial|\bfalda|vestido|\b14$|us pack|z\.n\.e|toalla|pre-?mam[aá]', re.I)


def adidas_es_type(cat, name):
    """type de apparel.ts, o None si no es ropa de fútbol (o es una camiseta: van en products.ts)."""
    if not cat.startswith(('Ropa,', 'Accesorios,')) or ADIDAS_CL_LIFESTYLE_RE.search(name) or ADIDAS_ES_LIFESTYLE_RE.search(name):
        return None
    t = next((t for c, t, rx in ADIDAS_ES_TYPES if (c is None or c in cat) and (rx is None or re.search(rx, name, re.I))
              and (cat.startswith('Ropa') or c)), None)
    return None if t == 'tshirt' and not is_team_shirt(name) else t


def mine_adidas_es_gear(gloves, balls, apparel):
    """adidas ES (Awin, EUR): guantes de portero, balones y ropa de fútbol, adultos.
    Feed con UNA fila por talla; custom_1 Adult/Kids, custom_2 deporte; estilo = merchant_product_id sin sufijo."""
    path = f"{FEEDS}/ADIDAS_ES.csv"
    if not os.path.exists(path):
        print('AdidasES gear: feed not found, skipped')
        return
    dest = {'Accesorios,Guantes': gloves, 'Accesorios,Balones': balls}
    groups = {}
    with open(path, newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            cat, typ = row.get('merchant_category') or '', None
            out = dest.get(cat)
            if out is None and (typ := adidas_es_type(cat, (row.get('product_name') or '').strip())):
                out = apparel
            if out is None or row.get('custom_1') != 'Adult' or row.get('custom_2') != 'Fútbol' or not parse_price(row.get('search_price')):
                continue
            name = (row.get('product_name') or '').strip()
            if AMERICAN_FOOTBALL_RE.search(name) or KIDS_RE.search(name):
                continue
            # "Guantes Real Madrid" (S-XL) son de abrigo de hincha; conjuntos de minibalones no son un balón
            if (out is gloves and not re.search(r'portero', name, re.I)) or (out is balls and re.search(r'\bconjunto\b', name, re.I)):
                continue
            style = (row.get('merchant_product_id') or '').rsplit('-', 1)[0]
            groups.setdefault(style, (out, typ, name, []))[3].append(row)
    seen, n = {}, {'gloves': 0, 'balls': 0}
    for style, (out, typ, name, rows) in groups.items():
        if name.isupper():
            name = ' '.join(w.capitalize() for w in name.lower().split())
        rep = min(rows, key=lambda r: parse_price(r.get('search_price')))
        colour = adidas_cl_colour(rep.get('colour'))
        def build(lbl):
            m = adidas_cl_model(name, lbl, False)
            return f"{name} - {lbl}" if m.startswith('adidas ') else m  # sin sustantivo conocido: título real, sin "adidas" delante
        model = build(colour)
        if model in seen:  # mismo nombre y color dominante, otro colorway: se distingue por el estilo, nunca se funden
            model = build(f"{colour} ({style})")
        seen[model] = 1
        price = parse_price(rep.get('search_price'))
        price_max = max(parse_price(r.get('search_price')) for r in rows)
        sz = lambda r: (r.get('Fashion:size') or '').strip()
        ok = lambda r: bool(re.match(r'^\d', sz(r))) or sz(r) in ('XS', 'S', 'M', 'L', 'XL', 'XXL')
        size = lambda r: re.sub(r'^(\d\d)-(\d\d)$', r'\1/\2', re.sub(r'^1 Talla$', '', sz(r))) if typ else dot_size(sz(r))
        entry = {
            'store': 'AdidasES', 'brand': 'Adidas', 'model': model, 'colour': colour,
            'price': price, 'shipping': parse_price(rep.get('delivery_cost')) or 0, 'currency': 'EUR',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url'),
            'sizes': sorted({size(r) for r in rows if ok(r)} - {''}, key=size_sort_key),
            'eans': _eans(rows, 'ean'), 'mpns': [style],  # su columna mpn es un código interno
        }
        if typ:
            entry['type'] = typ
        if price_max > price:
            entry['priceMax'] = price_max
            entry['sizePrices'] = sorted(({'size': size(r), 'price': parse_price(r.get('search_price')), 'url': r.get('aw_deep_link')}
                                          for r in rows if ok(r) and size(r)), key=lambda sp: size_sort_key(sp['size']))
        out.append(entry)
        k = typ or ('gloves' if out is gloves else 'balls')
        n[k] = n.get(k, 0) + 1
    print('AdidasES gear:', n)


PLANETFOOT_BALL_SKIP_RE = re.compile(r'\b(pack|box|kit|coffret|badge|volley\w*|junior|plaid|sac|casquette)\b', re.I)


def planetfoot_shipping(price):
    """Envío a Francia (único país donde el sitio lo da por medido, ver
    SHIPPING_KNOWN_FOR): Mondial Relay gratis desde 30 EUR; por debajo, la
    entrega a domicilio cuesta 5,95 (carrito de planetfoot.com, 2026-11-17).
    El feed no trae el dato."""
    return 0 if price >= 30 else 5.95


def mine_planetfoot_balls(out_list):
    """PlanetFoot (Awin 123918, Shopify, formato Google Shopping, titulos en francés).
    product_type viene vacío; los balones son google_product_category 'Soccer Balls' más 4 minibalones
    mal categorizados (título 'Ballon ...'). Una fila = un balón. El feed no trae envío (como en camisetas: 0);
    la tienda dice gratis desde 30 EUR en punto Mondial Relay, el domicilio se ve en el checkout."""
    path = f"{FEEDS}/PLANETFOOT.csv"
    if not os.path.exists(path):
        print('PlanetFoot: feed not found, skipped')
        return
    n = 0
    with open(path, newline='', encoding='utf-8-sig', errors='replace') as f:
        for r in csv.DictReader(f):
            title = (r.get('title') or '').strip()
            if not (r.get('google_product_category', '').endswith('Soccer Balls') or re.match(r'(mini )?ballon\b', title, re.I)):
                continue
            price = parse_price((r.get('sale_price') or r.get('price') or '').replace(' EUR', ''))
            if r.get('availability') != 'in_stock' or not price or not r.get('image_link') or PLANETFOOT_BALL_SKIP_RE.search(title):
                continue
            if AMERICAN_FOOTBALL_RE.search(title) or not re.search(r'ballon', title, re.I):
                continue
            maker = re.search(r'\b(adidas|puma|nike|weeplay|roger\'?s)\b', title, re.I)
            brand = maker.group(1) if maker else (r.get('brand') or 'N/D').strip().title()
            out_list.append({
                'store': 'PlanetFoot', 'brand': brand, 'model': norm_title(title), 'colour': (r.get('color') or '').strip() or 'N/D',
                'price': price, 'shipping': planetfoot_shipping(price), 'currency': 'EUR', 'url': r.get('aw_deep_link'), 'imageUrl': r.get('image_link'),
                'sizes': [], 'eans': _eans([r], 'gtin'),
            })
            n += 1
    print('PlanetFoot balls:', n)


PLANETFOOT_SET_SKIP_RE = re.compile(r'enfant|junior|b[ée]b[ée]|fille|gar[çc]on|\bans\b|mois|cadeau|coffret|\bpack\b|bonnet|ballon', re.I)


def mine_planetfoot_sets(out_list):
    """PlanetFoot: chándales y conjuntos camiseta+short de club para adulto (google_product_category 'Outfit Sets').
    Una fila por talla, la talla va al final del título (" - S" o " - S / M" arriba/abajo): se agrupa por título sin ella."""
    path = f"{FEEDS}/PLANETFOOT.csv"
    if not os.path.exists(path):
        return
    groups = {}
    with open(path, newline='', encoding='utf-8-sig', errors='replace') as f:
        for r in csv.DictReader(f):
            title = (r.get('title') or '').strip()
            if 'Outfit Sets' not in (r.get('google_product_category') or '') or r.get('availability') != 'in_stock':
                continue
            if PLANETFOOT_SET_SKIP_RE.search(title) or AMERICAN_FOOTBALL_RE.search(title) or not r.get('image_link') or not parse_price((r.get('sale_price') or r.get('price') or '').replace(' EUR', '')):
                continue
            m = re.match(r'^(.*?) - ((?:XXS|XS|S|M|L|XL|XXL|3XL|4XL)(?: / (?:XXS|XS|S|M|L|XL|XXL|3XL|4XL))?)$', title)
            base, size = (m.group(1), m.group(2)) if m else (title, '')
            groups.setdefault(base, []).append((size, r))
    n = 0
    for base, items in groups.items():
        rows = [r for _, r in items]
        pr = lambda r: parse_price((r.get('sale_price') or r.get('price') or '').replace(' EUR', ''))
        rep = min(rows, key=pr)
        base = re.sub(r'^(Puma|Adidas|Nike) - ', '', base)
        maker = re.search(r'\b(adidas|puma|nike|kappa|macron|joma|umbro)\b', rep.get('title') or '', re.I)
        sizes = sorted({sz for sz, _ in items if sz}, key=size_sort_key)
        entry = {
            'store': 'PlanetFoot', 'brand': maker.group(1).title() if maker else (rep.get('brand') or 'N/D').strip().title(), 'model': base, 'colour': (rep.get('color') or '').strip() or 'N/D',
            'price': pr(rep), 'shipping': planetfoot_shipping(pr(rep)), 'currency': 'EUR', 'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('image_link'),
            'sizes': sizes, 'eans': _eans(rows, 'gtin'), 'type': 'set',
        }
        if max(pr(r) for r in rows) > pr(rep):
            entry['priceMax'] = max(pr(r) for r in rows)
            entry['sizePrices'] = [{'size': sz, 'price': pr(r), 'url': r.get('aw_deep_link')} for sz, r in items if sz]
        out_list.append(entry)
        n += 1
    print('PlanetFoot sets:', n)


# (product_type de ForumSport, type de apparel.ts, sustantivo castellano). La palabra
# "pantalones" sin "largos" es el short en castellano de fútbol (Real Madrid, Entrada26...).
FORUMSPORT_APPAREL = [
    ('fútbol > pantalones cortos futbol', 'shorts', 'Pantalón corto'),
    ('fútbol > pantalones fútbol oficiales', 'shorts', 'Pantalón corto'),
    ('fútbol > pantalones futbol', 'shorts', 'Pantalón corto'),
    ('fútbol > pantalón corto portero', 'shorts', 'Pantalón corto de portero'),
    ('fútbol > pantalones largos futbol', 'pants', 'Pantalón largo'),
    ('fútbol > pantalón futbol calentador', 'pants', 'Pantalón de calentamiento'),
    ('fútbol > pantalón largo portero', 'pants', 'Pantalón largo de portero'),
    ('fútbol > medias fútbol', 'socks', 'Medias'),
    ('fútbol > espinilleras', 'shinguards', 'Espinilleras'),
    ('fútbol > sudadera entrenamiento fútbol', 'sweatshirt', 'Sudadera de entrenamiento'),
    ('fútbol > chubasqueros y chaquetones entrenamiento fútbol', 'jacket', 'Chubasquero de entrenamiento'),
    ('fútbol > chandal fútbol de equipos oficiales', 'set', 'Chándal'),
    ('fútbol > camisetas fútbol manga corta', 'tshirt', 'Camiseta'),
    ('fútbol > camisetas fútbol manga larga', 'tshirt', 'Camiseta de manga larga'),
    ('fútbol > bolsas de deporte', 'bag', 'Bolsa'),
    ('fútbol > brazalete capitán', 'armband', 'Brazalete de capitán'),
]


# Encontrado 2026-09-18 (reporte real del usuario, capturas de pantalla
# de guantes repetidos): Foot-Store y Sport is Good (ES y FR) son
# storefronts espejo del mismo backend -- mismo product_name/title,
# mismo product_deep_link con solo el dominio distinto -- así que el
# mismo guante/pelota real salía como HASTA 4 "productos" separados (uno
# por tienda), cada uno con una sola oferta, en vez de UN producto
# comparando las 4 ofertas reales. Cada mine_* de arriba seguía
# agregando filas sueltas a gloves_results/balls_results (una por
# tienda); acá se agrupan por (marca, modelo) normalizado ANTES de
# escribir el JSON -- key de texto exacto, no fuzzy: alcanza para fundir
# los pares que comparten esquema/idioma (Blaz ES+ES, Google Shopping
# FR+FR) sin arriesgar fundir dos productos reales distintos que por
# casualidad compartan texto.
# Encontrado 2026-09-18 (reporte real del usuario, captura de chips de
# marca repetidos en pelotas): la MISMA marca real sale con distinta
# mayúscula/minúscula según qué feed la trajo -- ej. "adidas" (Blaz
# ES) vs "Adidas" (Google Shopping FR), "erima" vs "Erima" -- así que
# terminaba como dos chips de marca separados en vez de uno. Sin lista
# fija de "estas marcas van en minúscula" (sería inventar datos): se
# elige como forma canónica la variante que más veces aparece en el
# propio feed para cada marca (case-insensitive), no una regla a mano.
def canonicalize_brands(results):
    counts = {}
    for d in results:
        counts[d['brand']] = counts.get(d['brand'], 0) + 1
    canonical = {}
    for spelling, n in counts.items():
        key = spelling.strip().lower()
        if key not in canonical or n > counts[canonical[key]]:
            canonical[key] = spelling
    for d in results:
        d['brand'] = canonical[d['brand'].strip().lower()]


def drop_no_image(results, label):
    """Sin foto real la card sale como caja beige vacía (pedido explícito
    del usuario, 2026-09-22) -- un solo punto para las 8 tiendas de
    arriba, antes de fundir por modelo (mismo espíritu que
    EXCLUDE_KEYWORDS en mine_boots.py/extract.py)."""
    before = len(results)
    results[:] = [r for r in results if (r.get('imageUrl') or '').strip()]
    if before != len(results):
        print(f'{label}: sin foto (descartadas) {before - len(results)}')


# Foot-Store y Sport is Good: mismo proveedor, mismos nombres de foto y mismos códigos.
MIRROR_STORES = {'FootStoreES', 'FootStoreFR', 'SportIsGoodES', 'SportIsGoodFR'}


def _code_set(d):
    m = re.search(r'assets\.adidas\.com.*_([A-Z]{2}\d{4})_', urllib.parse.unquote(d.get('imageUrl') or ''))
    if m:  # adidas CL/MX/CO mandan un código interno; el de fabricante va en la foto
        return {m[1]}
    return {re.sub(r'[^A-Z0-9]', '', m.upper()) for m in d.get('mpns', ())} - {''}


def clash(a, b):
    """True si dos ofertas con el mismo nombre son productos distintos: ningún código en común Y
    otra foto. "Guantes Predator - Azul" juntaba el IX3878 (60 EUR) con el KA7786 (12 EUR), 2026-12-30.
    Con la misma foto el código cambia por talla (Vizari, Rinat, Precision), no por producto. Entre
    tiendas ajenas solo vale en CODE_BRANDS: en las demás cada tienda escribe el código a su manera."""
    ca, cb = _code_set(a), _code_set(b)
    pa, pb = _img_key(a.get('imageUrl')), _img_key(b.get('imageUrl'))
    if not ca or not cb or not pa or not pb or pa == pb:
        return False
    if not ({a['store'], b['store']} <= MIRROR_STORES or a['brand'].strip().lower() in CODE_BRANDS):
        return False
    # "UF3F51W" dentro de "UF3FV9UF3F51W", "DN3608" (sin color) en "DN3608850", el código dentro de la foto
    # y el cero de más de Futbol Emotion ("10113810-01" es "101138101")
    flat = lambda p: re.sub(r'[^A-Z0-9]', '', (p or '').upper())
    return not (any(x in y or y in x or x.replace('0', '') == y.replace('0', '') for x in ca for y in cb)
                or any(x in flat(pb) for x in ca) or any(y in flat(pa) for y in cb))


def merge_by_model(results):
    order = []
    groups = {}
    split = set()  # nombres que resultaron ser varios productos
    for d in results:
        # `type` entra en la key para ropa (shorts/chaqueta/pantalón/
        # medias no deberían fundirse entre sí aunque compartan texto de
        # marca+modelo por casualidad); ausente en guantes/pelotas, no
        # cambia nada ahí (siempre la misma tupla vacía-equivalente).
        key = (d['brand'].strip().lower(), re.sub(r'\s+', ' ', d['model'].strip().lower()), d.get('type'))
        # Dos publicaciones de la MISMA tienda con el mismo nombre no son el
        # mismo producto (cada una es otro parent_product_id): "Guantes Nike
        # Academy - Negro" juntaba 8 publicaciones con 8 fotos distintas y
        # precios de 15 a 32 EUR (2026-09-30). Por nombre solo se junta entre
        # tiendas distintas; la identidad fuerte la dan la foto y el EAN.
        if d['store'] in CODE_STORES:  # títulos sin detalle ("Nike Academy 25"): solo por EAN o código
            key = key + (d['url'],)
        n = 0
        while key in groups and any(x['store'] == d['store'] or clash(x, d) for x in groups[key]):
            split |= {key[:3]} if any(clash(x, d) for x in groups[key]) else set()
            n += 1
            key = key[:3] + (n,)
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append(d)
    # Nombre repartido en varios productos: la oferta que no dice de cuál es (sin código, o "DN3608"
    # sin el color) no se adivina, va aparte y la junta después su EAN.
    print(f'nombres con varios productos, separados por código: {len(split)}')
    for key in [k for k in order if k[:3] in split and len(groups[k]) > 1]:
        def known(d):
            return any(x is not d and (_code_set(x) & _code_set(d) or (_img_key(d.get('imageUrl')) or 0) == _img_key(x.get('imageUrl')))
                       for x in groups[key])
        for i, d in enumerate([d for d in groups[key] if not known(d)]):
            if len(groups[key]) > 1:
                groups[key] = [x for x in groups[key] if x is not d]
                solo = key + ('sin código', i)
                groups[solo] = [d]
                order.append(solo)
    merged = []
    for key in order:
        rows = groups[key]
        rep = rows[0]
        offer_fields = ('store', 'price', 'priceMax', 'shipping', 'currency', 'url', 'imageUrl', 'sizes', 'sizePrices')
        merged_entry = {
            'brand': rep['brand'],
            'model': rep['model'],
            # El color ya está implícito en la key de fusión (viene
            # pegado al final de `model`, ej. "- Blanc"), así que vive a
            # nivel producto (no por oferta) -- pedido explícito del
            # usuario para poder filtrar por color sin parsear texto
            # libre.
            'colour': rep.get('colour') or 'N/D',
            'offers': [{k: r[k] for k in offer_fields if k in r} for r in rows],
        }
        if 'type' in rep:
            merged_entry['type'] = rep['type']
        merged_entry['eans'] = sorted({e for r in rows for e in r.get('eans', ())})
        merged_entry['mpns'] = sorted({e for r in rows for e in r.get('mpns', ())})
        merged.append(merged_entry)
    return merged


ES_STORES = ('FootStoreES', 'SportIsGoodES')

# Colores equivalentes entre idiomas, leidos del MISMO glosario que usa
# la web (src/lib/gearText.ts) para no mantener dos listas que se
# desincronizan. La tabla de alla ya mapea "blanc" y "blanco" al mismo
# castellano, que es justo la clase de equivalencia que hace falta aca.
def _load_colour_canon():
    src = open(os.path.join(REPO_ROOT, 'src', 'lib', 'gearText.ts'),
               encoding='utf-8').read()
    out = {}
    for k, es in re.findall(r'"([^"]+)":\s*\{\s*es:\s*"([^"]+)"', src):
        out[_norm(k)] = _norm(es)
    if not out:
        raise SystemExit('gearText.ts: no se pudo leer la tabla de colores '
                         '-- cambio su formato, revisar _load_colour_canon')
    return out

_COLOUR_CANON = None

def _canon_colour(s):
    global _COLOUR_CANON
    if _COLOUR_CANON is None:
        _COLOUR_CANON = _load_colour_canon()
    return _COLOUR_CANON.get(_norm(s), _norm(s))

def _canon_colour_words(text):
    """Cada palabra que sea un color conocido pasa a su forma castellana.
    El feed de Foot-Store cambio de servir "bleu" a servir "azul" sin
    avisar (2026-09-27), asi que el texto crudo no sirve como identidad."""
    global _COLOUR_CANON
    if _COLOUR_CANON is None:
        _COLOUR_CANON = _load_colour_canon()
    return ' '.join(_COLOUR_CANON.get(w, w) for w in _norm(text).split())

def _img_key(u):
    """SOLO el nombre del archivo, sin servidor, carpeta ni extension.

    Foot-Store mudo sus fotos de cdn.blazimg.com/1800/product/a/c/X.webp a
    b2c.spacefoot.com/media/catalog/product/a/c/X.jpg el 2026-09-27: mismo
    archivo, misma X (que es el SKU del fabricante), otra URL. Comparando
    la URL entera la fusion de tiendas espejo dejo de encontrar nada y el
    catalogo de equipamiento se lleno de fichas duplicadas."""
    m = re.search(r'url=([^&"]+)', u or '')
    raw = urllib.parse.unquote(m.group(1)) if m else (u or '')
    base = os.path.splitext(os.path.basename(raw.split('?')[0]))[0].lower()
    # Un nombre corto ("1", "img", "foto") no identifica nada: mejor no
    # fusionar que fusionar dos productos distintos.
    return base if len(base) >= 6 else None

def _norm(s):
    s = unicodedata.normalize('NFKD', (s or '').lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'\s+', ' ', s).strip()

def _digits(model):
    # "7,32 x 2,44 ... 2 mm" y "7.32 x 2.44 ... 2mm" son la misma red
    t = _norm(model).replace(',', '.')
    t = re.sub(r'(\d)\s+(mm|cm|m|kg|g|l)\b', r'\1\2', t)
    return tuple(re.findall(r'\d+(?:\.\d+)?(?:mm|cm|m|kg|g|l)?', t))

def _tail(model, brand):
    """Todo desde la marca en adelante: el prefijo es el sustantivo
    traducido ('Cono de accionamiento' / "Cone d'entrainement"), la cola
    es marca+modelo+color, que el feed no traduce."""
    t, b = _norm(model), _norm(brand)
    if not b:
        return None
    i = t.find(b)
    # El color va DENTRO de la cola ("acerbis 4 etoiles bleu"), y desde
    # que el feed lo cambia de idioma solo hay que compararlo canonizado.
    # El resto de la cola (linea de producto) el feed no lo traduce.
    return _canon_colour_words(t[i:]) if i >= 0 else None

def mirror_key(entry):
    """Identidad del producto que NO depende del idioma del feed.

    Antes incluia _tail() -- el texto desde la marca en adelante -- con la
    idea de que el feed no traducia esa parte. Es falso: Foot-Store publica
    "Pantalon corto partido PSV" y "Short match PSV", o "Cono extraflexible
    de 18 cm" y "Cone extra-souple 18 cm". Con esa condicion el 54% del
    catalogo de equipamiento quedaba duplicado en dos fichas del mismo
    producto, una por idioma.

    Lo que queda es suficiente para los dos falsos positivos que el
    historial documenta: los conos Megaform comparten foto entre
    Bleu/Jaune/Rouge/Vert (los separa el color canonizado) y las redes
    Powershot entre medidas (las separan los numeros del titulo). Y sigue
    en pie la guarda de merge_mirror_locales: dos filas de la MISMA tienda
    nunca se funden."""
    imgs = tuple(sorted(k for k in {_img_key(o.get('imageUrl'))
                                    for o in entry['offers']} if k))
    if not imgs:
        return None
    return (entry.get('type'), _canon_colour(entry.get('colour')), imgs,
            _digits(entry['model']))

def merge_mirror_locales(merged):
    """Foot-Store / Sport is Good publican el MISMO producto en su tienda
    ES y su tienda FR con el titulo traducido, asi que merge_by_model (que
    agrupa por texto) los deja como dos fichas de una sola tienda. Se
    funden solo cuando coinciden tipo, color, foto del CDN, numeros del
    titulo y la cola desde la marca -- la foto sola NO alcanza: los conos
    Megaform comparten una misma imagen entre Bleu/Jaune/Rouge/Vert y las
    redes Powershot entre medidas distintas (mismo riesgo que el bug de
    colorways de botas, 2026-09-14). Se queda el titulo en castellano."""
    order, groups, out = [], {}, []
    for e in merged:
        k = mirror_key(e)
        if k is None:
            out.append(e)
            continue
        if k not in groups:
            groups[k] = []
            order.append(k)
        groups[k].append(e)
    for k in order:
        rows = groups[k]
        # Si dos filas aportan la MISMA tienda no son espejos: son dos
        # productos que el prefijo traducido distinguia y la clave no
        # ("Filet football club" vs "Filet football match", ambos
        # "powershot - blanc"). Se dejan como estaban.
        seen_stores = set()
        collides = False
        for r in rows:
            st = {o['store'] for o in r['offers']}
            if st & seen_stores:
                collides = True
                break
            seen_stores |= st
        if collides:
            out.extend(rows)
            continue
        rep = next((r for r in rows
                    if any(o['store'] in ES_STORES for o in r['offers'])), rows[0])
        if len(rows) > 1:
            rep = dict(rep)
            seen, offers = set(), []
            for r in rows:
                for o in r['offers']:
                    if o['url'] in seen:
                        continue
                    seen.add(o['url'])
                    offers.append(o)
            rep['offers'] = offers
            rep['eans'] = sorted({e for r in rows for e in r.get('eans', ())})
            rep['mpns'] = sorted({e for r in rows for e in r.get('mpns', ())})
        out.append(rep)
    return out


def _eans(rows, col):
    return sorted({(r.get(col) or '').strip() for r in rows} - {''})


def merge_by_ean(products):
    """Tercera pasada (2026-09-30): funde productos que comparten un EAN, o
    sea el mismo artículo exacto (mismo modelo, color y talla) vendido por
    tiendas distintas -- Deporte Outlet o Gigasport con Foot-Store, por
    ejemplo --, que las dos pasadas de arriba no juntan porque el título y
    la foto cambian de una tienda a otra. Solo EAN: el código de fabricante
    de las marcas chicas a veces es del modelo y no del color. Nunca junta
    dos ofertas de la misma tienda; el producto que queda es el primero
    (el que ya tenía su id) y los demás suman sus ofertas."""
    def other(a, b):  # tiendas que repiten el EAN de otro producto: mochila Nike IO0912 y IO0915
        return a['brand'].lower() in CODE_BRANDS and all(
            clash(dict(x, brand=a['brand'], mpns=a.get('mpns', ())), dict(y, brand=b['brand'], mpns=b.get('mpns', ())))
            for x in a['offers'] for y in b['offers'])
    out, by_ean, refused = [], {}, []
    for p in products:
        stores = {o['store'] for o in p['offers']}
        hits = [by_ean[e] for e in p.get('eans', ()) if e in by_ean and not stores & {o['store'] for o in out[by_ean[e]]['offers']}]
        tgt = next((i for i in hits if not other(p, out[i])), None)
        if hits and tgt is None:
            refused.append((p['model'], p['mpns'][:2], out[hits[0]]['mpns'][:2]))
        if tgt is None:
            by_idx = len(out)
            out.append(dict(p))
            tgt = by_idx
        else:
            out[tgt] = dict(out[tgt], offers=out[tgt]['offers'] + p['offers'],
                            eans=sorted(set(out[tgt].get('eans', ())) | set(p.get('eans', ()))),
                            mpns=sorted(set(out[tgt].get('mpns', ())) | set(p.get('mpns', ()))))
        for e in p.get('eans', ()):
            by_ean.setdefault(e, tgt)
    print('mismo EAN pero otro código y otra foto, no se funden:', len(refused), refused[:12])
    return out

def _sku_code(p):
    """Código de fabricante de una ficha: el mpn del feed o, si no hay, el
    primer token con dígitos del nombre de la foto (que en Blaz es el SKU)."""
    if p.get('mpns'):
        return p['mpns'][0].upper()
    for o in p['offers']:
        for t in re.split(r'[_\-\s]+', _img_key(o.get('imageUrl')) or ''):
            if re.search(r'\d', t) and len(t) >= 4:
                return t.upper()
    return None


def disambiguate_models(products):
    """Colorways distintos con el mismo nombre+color ("Pantalón corto adidas
    Tiro 24 - Negro" x6: negro/blanco, negro/rojo...) salían como tarjetas
    idénticas. Solo cambia el texto visible: al final va el código del
    fabricante entre paréntesis, que localizeGearModel conserva. Si algún
    producto del grupo no tiene código o se repite, el grupo queda igual."""
    groups = {}
    for p in products:
        groups.setdefault(p['model'].strip().lower(), []).append(p)
    n = 0
    for g in groups.values():
        if len(g) < 2:
            continue
        codes = [_sku_code(p) for p in g]
        if all(codes) and len(set(codes)) == len(codes):
            for p, c in zip(g, codes):
                if c.lower() not in p['model'].lower():
                    p['model'] = f"{p['model']} ({c})"
                    n += 1
    return n


# ---------- ROPA DE FÚTBOL (shorts, chaquetas, pantalones, medias) ----------
# Agregado 2026-09-18 (pedido explícito del usuario: "no hay nada de
# pantalones, chaquetas, shorts o medias... en caso de que lo tengamos en
# el catálogo hay que agregarlo"). Confirmado real: el mismo esquema
# "Blaz Awin" (Foot-Store/Sport is Good ES+FR) ya usado para guantes/
# pelotas tiene una taxonomía real de ropa de fútbol adulta bajo
# "Football > {Short,Veste de survêtement,Pantalon de survêtement,
# Chaussettes} > Adulte > ..." con volumen real grande (5580 shorts solo
# en Foot-Store ES). Reusa mine_blaz_category/mine_google_shopping_category
# tal cual (mismo filtro EXCLUDE_KEYWORDS/American-football/Adulte ya
# aplicado), solo se etiqueta el `type` después. Deporte Outlet/Gigasport
# quedan afuera de esta primera carga (sin categoría de ropa confiable
# verificada todavía) -- mismo criterio que "ship lo pedido, no de más".
# ---------- ENTRENAMIENTO (equipamiento real, sección propia 2026-09-24) ----------
# Hoja de categoría real del feed -> tipo nuestro. Se filtra por HOJA, no
# por departamento, porque el mismo cono existe bajo "Training > ",
# "Multisports > " y "Football > " según la tienda, y un cono no trae
# "> Adulte" (no tiene talla) -- por eso esto no puede usar el filtro
# normal de mine_blaz_category/mine_google_shopping_category.
#
# Deliberadamente AFUERA:
#  - Ballon / Ballon d'entraînement / Mini ballon -> ya son su propia
#    sección (balls.ts / "Pelotas"), meterlos acá los duplicaría.
#  - Haltère, Barre/Disque de musculation, Tapis -> gimnasio genérico,
#    no fútbol (mismo criterio que dejó Running/Training fuera de ropa).
#  - Sac à ballon, Protège-tibias -> siguen en ropa (types bag/shinguards).
TRAINING_LEAVES = {
    "Cône d'entraînement": 'conos',
    'Chasuble': 'petos',
    'Filet': 'redes',
    'Filet football': 'redes',
    'Bande de résistance': 'elasticos',
    'Bandes élastique': 'elasticos',
    'Élastique de résistance': 'elasticos',
    "Matériel d'entraînement": 'material',
    'Tableau tactique': 'tactica',
    'Sifflet': 'silbatos',
    'Cerceau': 'aros',
    'Haie': 'vallas',
    'Échelle': 'escaleras',
    'Échelle de rythme': 'escaleras',
    'Marquage': 'marcadores',
    'Disque de marquage': 'marcadores',
    'Accessoire de marquage': 'marcadores',
    'Accessoire but de football': 'porterias',
    'Pompe': 'infladores',
    'Poignée de pompe': 'infladores',
}
TRAINING_DEPARTMENTS = ('Football', 'Training', 'Multisports')


def _training_leaf(category_path):
    """Hoja real (2do segmento) si la categoría es equipamiento nuestro."""
    parts = [p.strip() for p in (category_path or '').split('>')]
    if len(parts) < 2 or parts[0] not in TRAINING_DEPARTMENTS:
        return None
    # "Football > Boutique du supporter > Marquage > Adulte" es el
    # marcado/serigrafía de camisetas de la tienda del hincha, NO
    # marcadores de entrenamiento -- misma palabra, otra cosa.
    if 'Boutique du supporter' in category_path:
        return None
    # Junior: el equipamiento de entrenamiento no se cataloga por edad,
    # así que un "> Junior" acá es ropa mal ubicada (ej. chasuble junior).
    if '> Junior' in category_path:
        return None
    return TRAINING_LEAVES.get(parts[1])


def training_cat_ok(category_path):
    return _training_leaf(category_path) is not None


def training_type_of(category_path):
    return _training_leaf(category_path) or 'material'


def mine_training(out_list):
    mine_blaz_category('FOOTSTORE_ES.csv', 'FootStoreES', None, out_list,
                       cat_ok=training_cat_ok, type_of=training_type_of)
    mine_blaz_category('SPORTISGOOD_ES.csv', 'SportIsGoodES', None, out_list,
                       cat_ok=training_cat_ok, type_of=training_type_of)
    mine_google_shopping_category('FOOTSTORE_FR.csv', 'FootStoreFR', None, out_list,
                                  cat_ok=training_cat_ok, type_of=training_type_of)
    mine_google_shopping_category('SPORTISGOOD_FR.csv', 'SportIsGoodFR', None, out_list,
                                  cat_ok=training_cat_ok, type_of=training_type_of)


CLUB_SHIRT_RE = re.compile(r"equipaci[oó]n|domicile|ext[ée]rieur|\b(1|2|3)ª|\b(19|20)\d\d(/|-)\d\d|\b20[0-3]\d\b|\bFC\b|r[ée]plica|\b(x|lote de) ?\d"
                           r"|^(camiseta|maillot|jersey) (de la )?copa\b|\b\d\d/\d{4}\b|chasuble|chaleco", re.I)


def is_team_shirt(title):
    """Camiseta lisa de equipación: ni de un club o selección (van en camisetas) ni un lote."""
    return not CLUB_SHIRT_RE.search(title) and not match_team(title, TEAMS)


def mine_apparel_type(type_key, category_kw, out_list):
    tmp = []
    mine_blaz_category('FOOTSTORE_ES.csv', 'FootStoreES', category_kw, tmp)
    mine_blaz_category('SPORTISGOOD_ES.csv', 'SportIsGoodES', category_kw, tmp)
    mine_google_shopping_category('FOOTSTORE_FR.csv', 'FootStoreFR', category_kw, tmp)
    mine_google_shopping_category('SPORTISGOOD_FR.csv', 'SportIsGoodFR', category_kw, tmp)
    for d in tmp:
        d['type'] = type_key
    out_list.extend(tmp)
    print(f'{type_key}:', len(tmp))

# ---------- REEBOK DE (Awin 121508, aprobada 2026-10-04) ----------
# Feed en alemán, UNA fila por talla, categorías VACÍAS: se clasifica por
# product_name. Solo la ropa de fútbol (líneas Sidewinder / ID Football y
# las remeras de aficionado con bandera); las botas ("Fußballschuhe") van
# por boots-mining y las camisetas de club (Hibernian, Hansa Rostock...)
# por catalog-mining. El modelo se arma como "<prefijo del glosario>
# Reebok <línea> - <color>" para que gearText.ts lo traduzca.
# Reebok UK (Awin 121516, 2026-10-25): mismo catálogo en inglés y GBP; cada
# regla alemana lleva al lado su equivalente inglés (Boots, Home/Away,
# Goalkeeper, Pre Match, Boy's/Kids', Track Jacket, Quarter Zip, Women's).
REEBOK_FOOTBALL_RE = re.compile(r'fu(ß|ss)ball|football|soccer', re.I)
REEBOK_SKIP_RE = re.compile(r"schuhe|sneaker|basketball|heimtrikot|ausw[äa]rts|torwart|pre-match"
                            r"|\bboots?\b|\bhome\b|\baway\b|goal ?keeper|pre match|\bboy'?s\b|\bkids'?|\bgirl'?s\b", re.I)
# Primer patrón que encaja gana: (regex, type, prefijo castellano del glosario)
REEBOK_TYPES = [
    (r'hoodie', 'sweatshirt', 'Sudadera con capucha'),
    (r'sweatshirt', 'sweatshirt', 'Sudadera de cuello redondo'),
    (r'viertelrei(ß|ss)verschluss|quarter zip', 'sweatshirt', 'Top de entrenamiento con 1/4 de cremallera'),
    (r'trainingsjacke|track jacket', 'jacket', 'Chaqueta de chándal'),
    (r'trainingshose|track pants?\b', 'pants', 'Pantalón de entrenamiento'),
    (r'shorts?\b', 'shorts', 'Pantalón corto'),
    (r'shirt|trikot|jersey', 'tshirt', 'Camiseta'),
]
# "Argentinien Fußball T-Shirt": remera de algodón de aficionado con
# bandera, NO la camiseta de la selección (Reebok no viste a ninguna).
REEBOK_FAN_RE = re.compile(r'^Reebok - (?!ID\b|Street\b)(\w+) (?:Fu(?:ß|ss)ball|Football)[- ]?(?:T-Shirt|Shirt|trikot)', re.I)
REEBOK_COUNTRIES = {'argentinien': 'Argentina', 'brasilien': 'Brasil', 'deutschland': 'Alemania',
                    'england': 'Inglaterra', 'france': 'Francia', 'italien': 'Italia', 'kanada': 'Canadá',
                    'niederlande': 'Países Bajos', 'polska': 'Polonia', 'spanien': 'España',
                    'usa': 'Estados Unidos', 'canada': 'Canadá', 'netherlands': 'Países Bajos',
                    'spain': 'España'}
# Color dominante = el primero que nombra el feed ("BLACK/DIGITAL LIME" -> Negro).
REEBOK_COLOURS = [('black', 'Negro'), ('white', 'Blanco'), ('grey', 'Gris'), ('gray', 'Gris'),
                  ('navy', 'Azul'), ('blue', 'Azul'), ('red', 'Rojo'), ('cherry', 'Rojo'),
                  ('green', 'Verde'), ('lime', 'Verde'), ('yellow', 'Amarillo'), ('orange', 'Naranja'),
                  ('gold', 'Dorado'), ('pink', 'Rosa'), ('purple', 'Violeta'), ('brown', 'Marrón')]


def _reebok_colour(raw):
    hits = [(m.start(), es) for en, es in REEBOK_COLOURS for m in [re.search(en, raw or '', re.I)] if m]
    return min(hits)[1] if hits else (raw or 'N/D').strip().title()


def reebok_classify(title):
    """product_name -> (type, model sin color) o None si no es ropa de fútbol."""
    if not REEBOK_FOOTBALL_RE.search(title) or REEBOK_SKIP_RE.search(title) or KIDS_RE.search(title):
        return None
    m = REEBOK_FAN_RE.match(title)
    if m:
        country = REEBOK_COUNTRIES.get(m.group(1).lower(), m.group(1))
        return 'tshirt', f'Camiseta de aficionado Reebok {country}'
    for rx, typ, prefix in REEBOK_TYPES:
        if re.search(rx, title, re.I):
            break
    else:
        return None
    if re.search(r"damen|women'?s", title, re.I):
        prefix += ' de mujer'
    line = 'ID Football' if re.search(r'\bID (Football|Fu(ß|ss)ball)', title, re.I) else ''
    if re.search(r'sidewinder', title, re.I):
        line = (line + ' Sidewinder').strip()
    if re.search(r'street sport', title, re.I):
        line = 'Street Sport'
    return typ, f'{prefix} Reebok {line or "Football"}'


REEBOK_FEEDS = [('REEBOK_DE.csv', 'Reebok DE', 'EUR'), ('REEBOK_UK.csv', 'Reebok UK', 'GBP')]


def mine_reebok(out_list, fname, store, currency):
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store}: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            title = row.get('product_name') or ''
            cls = reebok_classify(title)
            if not cls or not parse_price(row.get('search_price')):
                continue
            key = row.get('parent_product_id') or re.sub(r',\s*(Größe|Size):.*$', '', title)
            groups.setdefault(key, (cls, []))[1].append(row)
    for (typ, model), rows in groups.values():
        rep = min(rows, key=lambda r: parse_price(r.get('search_price')))
        price = parse_price(rep.get('search_price'))
        price_max = max(parse_price(r.get('search_price')) for r in rows)
        colour = _reebok_colour(rep.get('colour'))
        entry = {
            'store': store, 'brand': 'Reebok', 'model': f'{model} - {colour}',
            'colour': colour, 'type': typ,
            # delivery_cost del feed es falso (DE 0/vacío, UK siempre 5.99):
            # reebok.eu cobra 5,99 por debajo de 50 y envía gratis desde 50
            # (EUR en la UE, GBP en Reino Unido; medido 2026-10-05).
            'price': price, 'shipping': 0 if price >= 50 else 5.99,
            'currency': currency,
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url'),
            'sizes': sorted({r['Fashion:size'].strip() for r in rows if (r.get('Fashion:size') or '').strip()}, key=size_sort_key),
            'eans': _eans(rows, 'product_GTIN'), 'mpns': _eans(rows, 'mpn'),
        }
        if price_max > price:
            entry['priceMax'] = price_max
            entry['sizePrices'] = sorted(
                ({'size': r['Fashion:size'].strip(), 'price': parse_price(r.get('search_price')), 'url': r.get('aw_deep_link')}
                 for r in rows if (r.get('Fashion:size') or '').strip()),
                key=lambda sp: size_sort_key(sp['size']))
        out_list.append(entry)
    print(f'{store}:', len(groups))


# ---------- ADIDAS CL (Awin 79922, aprobada 2026-10-07) ----------
# Feed en español de Chile, precios en CLP, UNA fila por talla, sin
# categoría de deporte propia: el deporte viaja al final del título
# ("... - Hombre Fútbol M"). Se minan solo las filas "Fútbol" adultas que
# NO son camiseta ni bota (esas van por catalog-mining / boots-mining) ni
# calzado. El título viene duplicado ("adidas X X Hombre M - Hombre
# Fútbol M") y la segunda copia a veces corrupta ("PRojoator": su
# traductor de colores tocó "red"), por eso se usa la primera copia.
# El modelo se arma "<sustantivo del glosario> adidas <resto> - <color>"
# para que gearText.ts lo traduzca (mismo patrón que Reebok DE).
ADIDAS_CL_GENDER = r'(?:Hombre|Mujer|Niño|Niña|Niños|Niñas|Unisex)'
# Línea lifestyle / fan / retro con la etiqueta "Fútbol" (Originals, EQT,
# ADN/DNA, OG, colaboraciones, aniversarios, Mundial de aficionado,
# reediciones con año): no es equipamiento de fútbol.
ADIDAS_CL_LIFESTYLE_RE = re.compile(
    r'originals|\beqt\b|\badn\b|\bdna\b|\bog\b|bob marley|avengers|aniversario|mascota|\btour\b'
    r'|estampad|emblema|copa mundial|\b(?:19\d\d|20[01]\d)\b'
    # MX/CO: reediciones con años de dos cifras ("Arsenal 92-94", "Liverpool FC 95") y colaboraciones
    r'|\b[6-9]\d[-/][6-9]\d\b|\b[6-9]\d$|someone somewhere', re.I)
ADIDAS_CL_APPAREL = {  # categoría -> type de apparel.ts
    'Calcetines': 'socks', 'Canilleras': 'shinguards', 'Shorts': 'shorts', 'Poleras': 'tshirt',
    'Pantalones': 'pants', 'Bolsos y mochilas': 'bag', 'Chaquetas': 'jacket', 'Polerones': 'sweatshirt',
}
ADIDAS_CL_COLOURS = [  # primer color que nombra el feed -> color canónico
    (r'negro|onix|carbon|black', 'Negro'), (r'blanco|ivory|white|crystal', 'Blanco'),
    (r'azul|navy|royal|aqua|sky|blue|turquesa', 'Azul'), (r'rojo|maroon|crimson|burgundy|granate', 'Rojo'),
    (r'verde|ivy|lime|slime|mint', 'Verde'), (r'amarillo|lemon|solar turbo|gold|oro', 'Amarillo'),
    (r'naranja|orange|tangerine', 'Naranja'), (r'gris|plata|silver|grey|gray|iron', 'Gris'),
    (r'rosa|magenta|pink', 'Rosa'), (r'violeta|purple|burst|morado', 'Violeta'), (r'marr[oó]n|brown|caf[eé]', 'Marrón'),
    (r'beige', 'Beige'),  # MX/CO usan familias de color (Beige, Granate, Café, Morado, Turquesa)
]
ADIDAS_CL_SMALL = {'de', 'del', 'con', 'para', 'y', 'la', 'el', 'en', 'a'}
_TERM_KEYS = None


def _gear_terms():
    """Claves de TERMS y SUFFIXES de gearText.ts (misma fuente que la web)."""
    global _TERM_KEYS
    if _TERM_KEYS is None:
        src = open(os.path.join(REPO_ROOT, 'src', 'lib', 'gearText.ts'), encoding='utf-8').read()
        a, b, c = src.index('const TERMS'), src.index('const SUFFIXES'), src.index('const COLOURS')
        key = lambda s: set(re.findall(r'^\s+"([^"]+)":\s*\{\s*es:', s, re.M))
        _TERM_KEYS = (key(src[a:b]), key(src[b:c]))
    return _TERM_KEYS


def _translatable(k):
    """Espejo de TERMS[key] ?? composed(key) en gearText.ts."""
    terms, sufs = _gear_terms()
    if k in terms:
        return True
    rest = k
    for _ in range(3):
        s = next((s for s in sorted(sufs, key=len, reverse=True) if rest.endswith(' ' + s)), None)
        if not s:
            return False
        rest = rest[:-len(s) - 1]
        if rest in terms:
            return True
    return False


def adidas_cl_name(row):
    """product_name -> título limpio, o None."""
    head, _, _ = (row.get('product_name') or '').rpartition(' - ')
    size = (row.get('Fashion:size') or '').strip()
    head = re.sub(r'\s+' + ADIDAS_CL_GENDER + r'\s+' + re.escape(size) + r'$', '', head)
    head = re.sub(r'(?i)\badidas\s+', '', head, count=1).strip()
    w = head.split()
    n = len(w) // 2
    # primera copia si el título está duplicado (la 2ª puede venir corrupta)
    if len(w) % 2 == 0 and n and sum(x.lower() == y.lower() for x, y in zip(w[:n], w[n:])) >= n - 1:
        w = w[:n]
    w = [x for x in w if x.lower() != 'unisex']  # "Pelota Unisex Football" (nombre real del feed)
    if ' '.join(w).isupper():
        w = [x.lower() if x.lower() in ADIDAS_CL_SMALL else x.capitalize() for x in w]
        w[0] = w[0].capitalize()
    return ' '.join(w) or None


def adidas_cl_model(name, colour, mujer):
    """Sustantivo conocido por el glosario + adidas + resto + color."""
    w = name.split()
    k = next((k for k in range(len(w), 0, -1) if _translatable(_norm(' '.join(w[:k])))), 0)
    if k == 0:
        return f'adidas {name} - {colour}'
    noun = ' '.join(w[:k])
    if mujer and 'mujer' not in name.lower() and _translatable(_norm(noun + ' de mujer')):
        noun += ' de Mujer'
    return ' '.join([noun, 'adidas'] + w[k:]) + f' - {colour}'


def adidas_cl_colour(raw):
    hits = [(m.start(), es) for rx, es in ADIDAS_CL_COLOURS for m in [re.search(rx, raw or '', re.I)] if m]
    return min(hits)[1] if hits else 'Multicolor'


def adidas_cl_sizes(rows):
    out = {}
    for r in rows:
        s = (r.get('Fashion:size') or '').strip()
        m = re.search(r'\((XS|S|M|L|XL|XXL)\)', s)  # medias: "US 5-6 (S)" -> "S"
        s = m.group(1) if m else s
        if not s or 'ÚNICA' in s.upper() or re.search(r'ni[ñn]o|k\b', s, re.I):
            continue
        p = parse_price(r.get('search_price'))
        if p and s not in out:
            out[s] = (p, r.get('aw_deep_link'))
    return out


# MX (Awin 79918, MXN) y CO (79924, COP) llegan ya traducidos al esquema de CL por download_feeds.py
# (adidas_latam_feed.py): mismas categorías, mismo título doblado con la talla, mismo precio en search_price.
# Sus palabras propias (Balón, Espinilleras, Chamarra, Playera...) las pone el glosario de gearText.ts.
ADIDAS_LATAM = [('AdidasCL', 'ADIDAS_CL.csv', 'CLP'), ('AdidasMX', 'ADIDAS_MX.csv', 'MXN'), ('AdidasCO', 'ADIDAS_CO.csv', 'COP')]


def mine_adidas_latam(store, fname, currency, gloves, balls, apparel):
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store}: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            title = row.get('product_name') or ''
            sport = title.rpartition(' - ')[2]
            cat = (row.get('merchant_category') or '').split('/')[0]
            if row.get('custom_1') != 'Adult' or not re.search(r'f[úu]tbol', sport, re.I) or not parse_price(row.get('search_price')):
                continue
            if cat == 'Guantes':
                dest = 'gloves'
            elif cat == 'Pelotas':
                dest = 'balls'
            elif cat in ADIDAS_CL_APPAREL:
                dest = 'apparel'
            else:
                continue  # camisetas/botas/zapatillas van en otros pipelines; gorras, botellas, etc. sin sección
            name = adidas_cl_name(row)
            if not name or EXCLUDE_KEYWORDS.search(name) or AMERICAN_FOOTBALL_RE.search(name):
                continue
            if dest == 'apparel' and ADIDAS_CL_LIFESTYLE_RE.search(name):
                continue
            if dest == 'gloves' and not re.search(r'arquero|portero', name, re.I):
                continue
            # mismo código de modelo = mismo colorway; el sufijo -000N es la talla
            key = (row.get('merchant_product_id') or '').split('_')[0].split('-')[0]
            if key:
                groups.setdefault(key, (dest, cat, name, []))[3].append(row)
    n = {'gloves': 0, 'balls': 0, 'apparel': 0}
    for dest, cat, name, rows in groups.values():
        sz = adidas_cl_sizes(rows)
        rep = min(rows, key=lambda r: parse_price(r.get('search_price')))
        price = parse_price(rep.get('search_price'))
        price_max = max(parse_price(r.get('search_price')) for r in rows)
        colour = adidas_cl_colour(rep.get('colour'))
        mujer = (rep.get('merchant_category') or '').endswith('/Mujer')
        sort = lambda d: dict(sorted(d.items(), key=lambda kv: size_sort_key(kv[0])))
        entry = {
            'store': store, 'brand': 'Adidas', 'model': adidas_cl_model(name, colour, mujer),
            'colour': colour,
            # delivery_cost no viene en el feed y adidas.cl bloquea el acceso
            # automático (403): el costo real no se pudo medir, 0 = "a verificar"
            # (la ficha lo muestra con shippingUnknown, no como envío gratis).
            'price': price, 'shipping': 0, 'currency': currency,
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url'),
            'sizes': list(sort(sz)),
            'eans': _eans(rows, 'product_GTIN'), 'mpns': sorted(_code_set({'imageUrl': rep.get('aw_image_url'), 'mpns': _eans(rows, 'mpn')})),
        }
        if price_max > price:
            entry['priceMax'] = price_max
            entry['sizePrices'] = [{'size': s, 'price': p, 'url': u} for s, (p, u) in sort(sz).items()]
        if dest == 'apparel':
            entry['type'] = 'jacket' if cat == 'Polerones' and name.lower().startswith(('chaqueta', 'chamarra')) else ADIDAS_CL_APPAREL[cat]
        {'gloves': gloves, 'balls': balls, 'apparel': apparel}[dest].append(entry)
        n[dest] += 1
    print(f'{store}:', n)


# ---------- SPORTSAFE UK (Awin 118941, aprobada 2026-10-27) ----------
# Proveedor británico de material para colegios y clubes: feed en inglés y
# GBP, UNA fila por artículo (cada talla de pelota es otro producto con su
# propio enlace), brand_name y EAN vacíos en todo el feed. Solo sus tres
# categorías de fútbol; el resto del feed es de otros deportes/gimnasio.
#  - Marca: la del principio del título o, si no, la que nombra la
#    descripción ("The Samba® Aluminium Folding Goal"). Sin marca conocida
#    es "Sportsafe" (gearText.ts necesita una marca para traducir).
#  - search_price es SIN IVA: la ficha de la tienda dice "£3.84 ex VAT /
#    £4.61 inc VAT" (medido 2026-10-27 en 5 productos) -> x1,20.
#  - Envío: unas fichas dicen "FREE mainland UK delivery" y otras "£3.95
#    por debajo de 40 ex VAT", y el feed no dice cuál: 0 + "a calcular en la
#    tienda" (SHIPPING_KNOWN_FOR vacío en offerMoney.ts).
#  - Los productos "variable" (redes y porterías con precio según medida)
#    traen solo el precio mínimo: fuera, el precio no sería el de la ficha.
SPORTSAFE_CATS = ('Footballs', 'Football Accessories', 'Football', 'Football Goals')  # 'Football' = el nombre nuevo de Accessories (2026-12)
SPORTSAFE_BRANDS = ('Mitre', 'Precision', 'Samba', 'Slazenger', 'Fox 40', 'Spordas')
# Lotes (el precio no es de una unidad), bolsas, y otros deportes que el
# feed mete en fútbol: goalball ("with Bells"), críquet ("Airball", "Kick
# Flick"), balonmano, kits de portero de hockey ("Goalkeeping"), pelota
# saltarina ("Hopper"), bocina ("Air Horn and Pump"). Y material de
# primaria aunque el título no diga "kids": la pelota de espuma
# ("Zoftskin") y el peto de recreo ("Play Leader Bib").
SPORTSAFE_SKIP_RE = re.compile(r'\bpack\b|pack of|including bag|\bsack\b|\bbag\b|\bset\b|bells|airball'
                               r'|hopper|handball|goalkeeping|kick flick|air horn|\binfants?\b|\byouths\b'
                               r'|zoftskin|play leader', re.I)
SPORTSAFE_PAIR_RE = re.compile(r'\bpair\b|\btwo (football )?goals\b|\(2 goals\)|\b2 x [\w -]{0,20}goals'
                               r'|(?<!\d)2 x (nets|locking systems)', re.I)
# Fotos que en la tienda son el cartel "No Image Available" (revisadas una a una).
SPORTSAFE_NO_PHOTO = {'COACH200_highres_8zxc7O2jtk'}
# (regex sobre el título, sección, type, sustantivo del glosario, cola que se quita del nombre)
SPORTSAFE_RULES = [
    (r'gk gloves', 'gloves', None, 'Guantes de portero', r'\s*gk gloves$'),
    (r'\bgoal\b', 'training', 'porterias', 'Portería de fútbol', r'\s*(\b(offer|pair|package)\b|\((two|2) goals\))'),
    (r'whistle and lanyard', 'training', 'silbatos', 'Silbato con cuerda', r'\s*whistle and lanyard$'),
    (r'whistle', 'training', 'silbatos', 'Silbato', r'\s*whistle$'),
    (r'\bnet\b', 'training', 'redes', 'Red de fútbol', r'\s*(football )?net$'),
    (r'coaching folder', 'training', 'tactica', 'Carta táctica', None),
    (r'\bpump\b', 'training', 'infladores', 'Bomba', None),
    (r'\bladder\b', 'training', 'escaleras', 'Escala rítmica', None),
    (r'\bbib\b', 'training', 'petos', 'Peto', r'\s*(training )?bib( age 15\+ years)?$'),
]
SPORTSAFE_COLOUR_RE = re.compile(r'\b(' + '|'.join(en for en, _ in REEBOK_COLOURS) + r'|fluor?o|royal|teal|sage|silver)\b', re.I)


def sportsafe_classify(row):
    """Fila del feed -> (sección, type, marca, modelo, color, talla) o None."""
    title = row.get('product_name') or ''
    cat = row.get('merchant_category') or ''
    if cat not in SPORTSAFE_CATS or row.get('in_stock') != '1' or row.get('product_type') != 'simple':
        return None
    if SPORTSAFE_SKIP_RE.search(title) or EXCLUDE_KEYWORDS.search(title):
        return None
    if cat == 'Footballs':
        dest, typ, noun, tail = 'balls', None, 'Balón de fútbol', r'\s*(football|ball)$'
    else:
        rule = next((r for r in SPORTSAFE_RULES if re.search(r[0], title, re.I)), None)
        if not rule or (rule[2] == 'porterias' and cat != 'Football Goals'):
            return None
        dest, typ, noun, tail = rule[1:]
    name, *parts = [p.strip() for p in title.split(' - ')]
    size, colourway, extra = '', '', []
    for p in parts:
        m = re.fullmatch(r'size (\d+)', p, re.I)
        if m:
            size = m.group(1)
        elif re.fullmatch(r'adult|senior', p, re.I):
            continue
        elif SPORTSAFE_COLOUR_RE.search(p):
            colourway = p
        else:
            extra.append(p)
    name = re.sub(tail, '', ' '.join([name] + extra), flags=re.I).strip() if tail else ' '.join([name] + extra)
    hay = f"{title} {row.get('description') or ''}"
    brand = next((b for b in SPORTSAFE_BRANDS + ('Sportsafe',) if name.lower().startswith(b.lower())), None)
    if brand is None:
        hits = [(m.start(), b) for b in SPORTSAFE_BRANDS for m in [re.search(r'\b' + re.escape(b) + r'\b', hay)] if m]
        # Sin marca de fabricante (petos, escaleras, redes, porterías
        # genéricas): es material propio de la tienda, "Sportsafe"
        # (aprobado por el dueño 2026-10-27).
        brand = min(hits)[1] if hits else 'Sportsafe'
        name = f'{brand} {name}'
    if typ in ('porterias', 'redes') and SPORTSAFE_PAIR_RE.search(hay):
        name += ' (x2)'
    # "Royal" (azul rey) solo en Sportsafe: en Reebok cambiaría colores ya publicados.
    colour = _reebok_colour(re.sub(r'\broyal\b', 'blue', colourway, flags=re.I)) if colourway else 'N/D'
    model = f'{noun} {name}'
    if colourway:
        model += f" - {colourway if '/' in colourway else colour}"
    return dest, typ, brand, model, colour, size


def mine_sportsafe(balls, training, gloves):
    fname, store = 'SPORTSAFE_UK.csv', 'Sportsafe UK'
    if not os.path.exists(f"{FEEDS}/{fname}"):
        print(f'{store}: feed not found, skipped')
        return
    groups = {}
    with open(f"{FEEDS}/{fname}", newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f):
            cls = sportsafe_classify(row)
            img = os.path.splitext(os.path.basename(row.get('merchant_image_url') or ''))[0]
            if cls and parse_price(row.get('search_price')) and img not in SPORTSAFE_NO_PHOTO:
                groups.setdefault(cls[:5], {}).setdefault(cls[5], []).append(row)
    n = {'balls': 0, 'training': 0, 'gloves': 0}
    for (dest, typ, brand, model, colour), by_size in groups.items():
        # Dos productos distintos que dan el mismo nombre y talla: no se
        # adivina cuál es cuál (pasó con "Samba Match Goal ... Offer", el par).
        if any(len(v) > 1 for v in by_size.values()):
            print(f'{store}: nombre repetido, saltado: {model}')
            continue
        by_size = {s: v[0] for s, v in by_size.items()}
        vat = lambda r: round(parse_price(r.get('search_price')) * 1.2, 2)
        rows = sorted(by_size.items(), key=lambda kv: size_sort_key(kv[0]))
        rep = min((r for _, r in rows), key=vat)
        price, price_max = vat(rep), max(vat(r) for _, r in rows)
        entry = {
            'store': store, 'brand': brand, 'model': model, 'colour': colour,
            'price': price, 'shipping': 0, 'currency': 'GBP',
            'url': rep.get('aw_deep_link'), 'imageUrl': rep.get('aw_image_url'),
            'sizes': [s for s, _ in rows if s], 'eans': [],
        }
        if typ:
            entry['type'] = typ
        if price_max > price:
            entry['priceMax'] = price_max
        # Cada talla es otro producto de la tienda: su propio enlace.
        if len(rows) > 1:
            entry['sizePrices'] = [{'size': s, 'price': vat(r), 'url': r.get('aw_deep_link')} for s, r in rows]
        {'balls': balls, 'training': training, 'gloves': gloves}[dest].append(entry)
        n[dest] += 1
    print(f'{store}:', n)


# ---------- FUTBOL EMOTION (TradeTracker 2066871), 2026-12-29 ----------
# Hasta hoy solo entraban sus botas y camisetas; el feed trae además ~3.000
# prendas, guantes, balones y accesorios de fútbol de adulto. El título no dice
# qué es ("Nike Academy 25"), pero la URL sí ("comprar/pantalon-corto/nike/...").
# Fuera: calle (Lifestyle), gimnasio, merchandising sin sección (gorras, tazas),
# niño (estas secciones son de adulto) y las retro (van en camisetas).
FE_NOUNS = {  # sustantivo de la URL -> (sección, type, sustantivo del glosario de gearText.ts)
    'camiseta': ('apparel', 'tshirt', 'Camiseta'),
    'pantalon-corto': ('apparel', 'shorts', 'Pantalón corto'), 'bermuda': ('apparel', 'shorts', 'Pantalón corto'),
    'pantalon-largo': ('apparel', 'pants', 'Pantalón largo'),
    'sudadera': ('apparel', 'sweatshirt', 'Sudadera'), 'chaqueta': ('apparel', 'jacket', 'Chaqueta'),
    'cazadora': ('apparel', 'jacket', 'Chaqueta'), 'chaqueton': ('apparel', 'jacket', 'Parka'),
    'chubasquero': ('apparel', 'jacket', 'Chubasquero'), 'chaleco': ('apparel', 'jacket', 'Chaleco'),
    'polo': ('apparel', 'polo', 'Polo'), 'chandal': ('apparel', 'set', 'Chándal'),
    'medias': ('apparel', 'socks', 'Medias'), 'calcetines': ('apparel', 'socks', 'Calcetines'),
    'espinillera': ('apparel', 'shinguards', 'Espinilleras'),
    'mochila': ('apparel', 'bag', 'Mochila'), 'gymsack': ('apparel', 'bag', 'Bolsa'),
    'bolsa': ('apparel', 'bag', 'Bolsa'), 'bolsa-de-deporte': ('apparel', 'bag', 'Bolsa de deporte'),
    'brazalete': ('apparel', 'armband', 'Brazalete de capitán'),
    'malla': ('apparel', 'baselayer', 'Mallas'), 'malla-larga': ('apparel', 'baselayer', 'Mallas'),
    'malla-corta': ('apparel', 'baselayer', 'Mallas'),
    'guante-portero-futbol': ('gloves', None, 'Guantes de portero'), 'balon': ('balls', None, 'Balón de fútbol'),
    'peto': ('training', 'petos', 'Peto'), 'bomba': ('training', 'infladores', 'Bomba'),
}
FE_DEPARTMENTS = ('Fans > ', 'Training > ', 'Accesorios > ', 'Guantes de portero > ')
FE_SKIP_CAT_RE = re.compile(r'^Fans > Camisetas oficiales|^Training > Paseo > Ropa interior|^Accesorios > Salud')
# En "Fitness y Running" solo las líneas de fútbol.
FE_FOOTBALL_LINE_RE = re.compile(r'academy|\bstrike\b|\bpark\b|\btiro\b|squadra|entrada|estro|tabela|condivo|team(goal|cup|liga|final)', re.I)
FE_KIDS_RE = re.compile(r'\bni[ñn][oa]s?\b|\bjunior\b|\bjr\b|\bbaby\b|\bbeb[eé]s?\b|\binfantil\b|\bjuvenil\b|\bkids?\b', re.I)
FE_RETRO_RE = re.compile(r'score draw|\bretro\b|\b(19[3-9]\d|200\d)\b|\bicon', re.I)
FE_COLOURS = {'dorado': 'Amarillo', 'purpura': 'Violeta', 'multicolor': 'Multicolor'}


def fe_size(raw):
    """Talla de adulto normalizada, 'TU' si es única, o '' si es de niño o no se reconoce."""
    s = (raw or '').strip().upper()
    if s in ('', 'UNICA', 'ÚNICA', 'OSFA', 'OSFM', 'SENIOR'):
        return 'TU'
    if s == 'MINI':
        return 'mini'
    m = re.search(r'\b([2-5]\d)\s*-\s*([2-5]\d)\b', s)  # medias: "M [38 - 42]", "5 (46-48)", "41-45"
    if m:
        return f'{m[1]}/{m[2]}'
    m = re.fullmatch(r'([1-5]) \(\d+ CM\)', s)  # balón "4 (62 cm)"
    if m:
        return m[1]
    if re.fullmatch(r'\d{1,2}([.,]5)?', s):
        return dot_size(s)
    s = {'XXL': '2XL', 'XXXL': '3XL', 'XXS': '2XS'}.get(s, s).replace('-', '/')
    return s if re.fullmatch(r'(\dXS|XS|S|M|L|XL|\dXL)(/(XS|S|M|L|XL|\dXL))?', s) else ''


def fe_model(noun, brand, name, colour):
    """'<sustantivo> <marca> <resto> - <color>', como los de Foot-Store, para que gearText.ts lo traduzca."""
    rest = html.unescape(name).strip()
    while rest.lower().startswith(brand.lower() + ' '):
        rest = rest[len(brand):].strip()
    if noun == 'Camiseta térmica':  # el título repite el sustantivo: "Soka Térmica Soul"
        rest = re.sub(r'\b(t[ée]rmica|t[ée]cnica)\b\s*', '', rest, flags=re.I).strip()
    for rx, suf in ((r'\s*\bm/l\b', ' de manga larga'), (r'\s*\bm/c\b', ''), (r'\s*\bmujer\b', ' de mujer')):
        if re.search(rx, rest, re.I):
            rest = re.sub(rx, '', rest, count=1, flags=re.I).strip()
            if suf and _translatable(_norm(noun + suf)):
                noun += suf
    return re.sub(r'\s+', ' ', f'{noun} {brand} {rest}').strip() + (f' - {colour}' if colour != 'N/D' else '')


def mine_futbolemotion_gear(gloves, balls, apparel, training):
    path = f'{FEEDS}/futbolemotion_feed.csv'
    if not os.path.exists(path):
        print('FutbolEmotion: feed not found, skipped')
        return
    groups = {}
    with open(path, newline='', encoding='utf-8', errors='replace') as f:
        for row in csv.DictReader(f, delimiter=';'):
            cat, name = row.get('categoryPath') or '', (row.get('name') or '').strip()
            if not cat.startswith(FE_DEPARTMENTS) or FE_SKIP_CAT_RE.search(cat):
                continue
            if cat.startswith('Training > Fitness') and not FE_FOOTBALL_LINE_RE.search(name):
                continue
            if (row.get('availability') or 'in stock') != 'in stock' or not parse_price(row.get('price')):
                continue
            if not name or FE_KIDS_RE.search(name) or SPORT_EXCLUDE.search(name) or (row.get('stock') or '1').startswith(('0', '-')):
                continue
            m = re.search(r'comprar%2F([a-z-]+)%2F', row.get('productURL') or '')
            dest = FE_NOUNS.get(m[1]) if m else None
            if not dest or (dest[0] == 'gloves') != cat.startswith('Guantes de portero'):
                continue
            size = fe_size(row.get('size'))
            if not size or (dest[0] == 'gloves' and re.match(r'[1-5](\.5)?$', size)):  # guantes 3-5: niño
                continue
            groups.setdefault((row.get('product ID') or '').split('_')[0] or name, (dest, cat, []))[2].append((size, row))
    n = {}
    for (dest, typ, noun), cat, items in groups.values():
        rep = min((r for _, r in items), key=lambda r: parse_price(r['price']))
        brand, name = html.unescape(rep.get('brand') or '').strip(), rep['name'].strip()
        if dest == 'apparel' and typ == 'tshirt' and (brand in ('Score Draw', 'COPA') or FE_RETRO_RE.search(name)):
            continue  # réplicas retro: camisetas, no ropa
        if not brand or brand == 'Unbranded':
            continue
        if cat.startswith('Training > Ropa térmica') and dest == 'apparel' and typ in ('tshirt', 'sweatshirt'):
            typ, noun = 'baselayer', 'Camiseta térmica'
        by_size = {}
        for s, r in items:
            by_size.setdefault(s, r)
        if dest == 'balls' and set(by_size) == {'mini'}:
            noun = 'Minibalón'
        raw = _norm((rep.get('color') or '').split('/')[0])
        colour = FE_COLOURS.get(raw) or (adidas_cl_colour(raw) if raw else 'N/D')
        price = parse_price(rep['price'])
        price_max = max(parse_price(r['price']) for r in by_size.values())
        sizes = sorted((s for s in by_size if s != 'TU'), key=size_sort_key)
        entry = {
            'store': 'FutbolEmotion', 'brand': brand, 'model': fe_model(noun, brand, name, colour), 'colour': colour,
            'price': price, 'shipping': futbolemotion_shipping(price), 'currency': 'EUR',
            'url': rep['productURL'], 'imageUrl': rep.get('imageURL_large') or rep.get('imageURL'), 'sizes': sizes,
            'eans': _eans([r for _, r in items], 'GTIN'), 'mpns': _eans([r for _, r in items], 'MPN'),
        }
        if price_max > price:
            entry['priceMax'] = price_max
            entry['sizePrices'] = [{'size': s, 'price': parse_price(by_size[s]['price']), 'url': by_size[s]['productURL']} for s in sizes]
        if typ:
            entry['type'] = typ
        {'gloves': gloves, 'balls': balls, 'apparel': apparel, 'training': training}[dest].append(entry)
        n[typ or dest] = n.get(typ or dest, 0) + 1
    print('FutbolEmotion:', n)


# ---------- FUTBOL FACTORY (TradeTracker 32066), 2026-12-29 ----------
# Categoría de la tienda -> (sección, type, sustantivo de gearText.ts si el título no empieza por uno).
# Las tallas salen de futbolfactory_feed.py: sin ellas el producto no entra.
FF_CATS = {
    **{c: ('apparel', 'tshirt', 'Camiseta') for c in ('Camisetas para equipaciones', 'Camisetas para árbitros', 'Camiseta para porteros',
                                                     'Camisetas', 'Camiseta de entrenamiento')},
    **{c: ('apparel', 'shorts', 'Pantalón corto') for c in ('Pantalones para equipaciones', 'Pantalones cortos', 'Pantalones para porteros')},
    **{c: ('apparel', 'set', 'Conjunto') for c in ('Conjuntos para equipaciones', 'Conjuntos para porteros')},
    **{c: ('apparel', 'socks', 'Medias') for c in ('Medias para equipaciones', 'Medias de fútbol')},
    **{c: ('balls', None, 'Balón de fútbol') for c in ('Balones de fútbol 11', 'Balones de fútbol 7', 'Balones de fútbol sala')},
    'Sudaderas': ('apparel', 'sweatshirt', 'Sudadera'), 'Pantalones largos': ('apparel', 'pants', 'Pantalón largo'),
    'Chandals': ('apparel', 'set', 'Chándal'), 'Chaquetas': ('apparel', 'jacket', 'Chaqueta'),
    'Chubasqueros y cortavientos': ('apparel', 'jacket', 'Chubasquero'), 'Abrigos': ('apparel', 'jacket', 'Parka'),
    'Calcetines': ('apparel', 'socks', 'Calcetines'), 'Polos': ('apparel', 'polo', 'Polo'),
    'Mochilas': ('apparel', 'bag', 'Mochila'), 'Bolsas de deporte': ('apparel', 'bag', 'Bolsa de deporte'),
    'Camisetas interiores': ('apparel', 'baselayer', 'Camiseta térmica'), 'Mallas y leggins': ('apparel', 'baselayer', 'Mallas'),
    'Espinilleras': ('apparel', 'shinguards', 'Espinilleras'), 'Sujeta espinilleras': ('apparel', 'shinguards', 'Espinilleras'),
    'Brazaletes': ('apparel', 'armband', 'Brazalete de capitán'), 'Minibalones': ('balls', None, 'Minibalón'),
    'Guantes de portero': ('gloves', None, 'Guantes de portero'), 'Silbatos para árbitros': ('training', 'silbatos', 'Silbato'),
    'Hinchadores para balones': ('training', 'infladores', 'Bomba'), 'Petos de entrenamiento': ('training', 'petos', 'Peto'),
}
FF_STREET_RE = re.compile(r'street|sportswear|\bjordan\b|\bloco\b|\bcasual\b|algod[oó]n|skechers', re.I)


def ff_size(size, eq, dest, typ):
    if typ == 'socks' and (m := re.search(r'(\d\d)-(\d\d)', eq)):  # "M" + "EU (medias) 39-42"
        return f'{m[1]}/{m[2]}'
    return 'TU' if size == 'T.Unica' else fe_size(size)


def ff_model(noun, brand, name, colour):
    """El título real, ordenado '<sustantivo> <marca> <resto> - <color>' para que gearText.ts lo traduzca."""
    name = re.sub(r'\s+de (entrenamiento|training|juego)\b|\s+de f[uú]tbol( (11|7|sala))?\b', '', html.unescape(name), flags=re.I).strip()
    w = name.split()
    k = next((k for k in range(min(len(w), 6), 0, -1) if _translatable(_norm(' '.join(w[:k])))), 0)
    if k:
        noun, name = ' '.join(w[:k]), ' '.join(w[k:])
    name = re.sub(r'(?<!\w)' + re.escape(brand) + r'(?!\w)\s*', '', name, count=1, flags=re.I)
    return re.sub(r'\s+', ' ', f'{noun} {brand} {name}').strip() + (f' - {colour}' if colour != 'N/D' else '')


def mine_futbolfactory_gear(gloves, balls, apparel, training):
    snap, n = ff.load(), {}
    for r in ff.rows() if snap and os.path.exists(ff.FEED) else ():
        s, name, brand = snap.get(r['sku']), r['name'].strip(), (r['brand'] or '').strip()
        dest, typ, noun = FF_CATS.get(r['categories'], (None,) * 3)
        if not dest or not s or not brand or ff.is_kids(r) or 'Niñ' in (s['gender'] or '') or FE_KIDS_RE.search(name) or SPORT_EXCLUDE.search(name):
            continue
        if FF_STREET_RE.search(f'{brand} {name}') or ADIDAS_CL_LIFESTYLE_RE.search(name) or ADIDAS_ES_LIFESTYLE_RE.search(name):
            continue
        if typ == 'tshirt' and not is_team_shirt(name):
            continue  # las de club y selección van en products.ts
        if typ == 'shorts' and re.search(r'\blargo\b', name, re.I):
            typ, noun = 'pants', 'Pantalón largo'
        sizes = {x for a, eq in ff.adult_sizes(s) if (x := ff_size(a, eq, dest, typ))}
        if dest == 'balls':
            m = re.search(r'-T(\d)$', r['MPN'])
            one = 'mini' if noun == 'Minibalón' else m[1] if m else {'Balones de fútbol 11': '5', 'Balones de fútbol 7': '4'}.get(r['categories'], 'TU')
            sizes = {one} if s['sizes'] else set()
        if dest == 'gloves':
            sizes = {x for x in sizes if not re.match(r'[1-5](\.5)?$', x)}
        if not sizes:
            continue
        colour = adidas_cl_colour(r['color']) if r['color'] else 'N/D'
        price = ff.price_of(r)
        entry = {
            'store': 'Futbol Factory', 'brand': brand, 'model': ff_model(noun, brand, name, colour), 'colour': colour,
            'price': price, 'shipping': ff.shipping(price), 'currency': 'EUR', 'url': r['productURL'], 'imageUrl': r['imageURL'],
            'sizes': sorted(sizes - {'TU'}, key=size_sort_key), 'eans': [], 'mpns': [re.sub(r'-T\d$', '', r['MPN'].strip())],
        }
        if typ:
            entry['type'] = typ
        {'gloves': gloves, 'balls': balls, 'apparel': apparel, 'training': training}[dest].append(entry)
        n[typ or dest] = n.get(typ or dest, 0) + 1
    print('Futbol Factory:', n)


# ---------- MISMO CÓDIGO DE BARRAS (2026-12-29) ----------
# Prendas de equipo que ForumSport archiva en "ropa deportiva" y ropa de club de PlanetFoot: por
# categoría traerían moda y otros deportes, así que solo suman oferta a la ficha que ya tiene ese
# mismo EAN; nunca crean una.
def _forum_rows():
    with open(f'{FEEDS}/FORUMSPORT.csv', newline='', encoding='utf-8', errors='replace') as f:
        for r in csv.DictReader(f):
            if (r.get('stock_status') or 'in_stock') == 'in_stock' and r.get('Fashion:suitable_for') != 'INFANTIL':
                yield (r.get('parent_product_id') or r.get('merchant_product_id'), r.get('product_GTIN'), r.get('Fashion:size'), parse_price(r.get('search_price')),
                       parse_price(r.get('delivery_cost')) or 0, r.get('aw_deep_link'), r.get('aw_image_url'))


def _planetfoot_rows():
    with open(f'{FEEDS}/PLANETFOOT.csv', newline='', encoding='utf-8-sig', errors='replace') as f:
        for r in csv.DictReader(f):
            base, _, size = (r.get('title') or '').rpartition(' - ')
            price = parse_price((r.get('sale_price') or r.get('price') or '').replace(' EUR', ''))
            if r.get('availability') == 'in_stock' and not re.search(r'enfant|junior|b[ée]b[ée]', r.get('title') or '', re.I):
                known = bool(fe_size(size)) and base
                yield (r.get('item_group_id') or (base if known else r.get('title')), r.get('gtin'), size if known else '', price,
                       planetfoot_shipping(price or 0), r.get('aw_deep_link'), r.get('image_link'))


def odd_price(price, p):
    """Mismo código pero otra cosa: la camiseta vendida ya estampada, o el lote de 12 contra la unidad."""
    others = sorted(o['price'] for o in p['offers'] if o['currency'] == 'EUR')
    return bool(others) and not 0.3 <= price / others[len(others) // 2] <= 2.2


def attach_by_ean(products):
    by_ean = {e.lstrip('0'): p for p in products for e in p.get('eans', ())}
    for store, fname, reader in (('ForumSport', 'FORUMSPORT.csv', _forum_rows), ('PlanetFoot', 'PLANETFOOT.csv', _planetfoot_rows)):
        groups, n = {}, 0
        for gid, ean, size, price, ship, url, img in reader() if os.path.exists(f'{FEEDS}/{fname}') else ():
            if gid and price and url:
                groups.setdefault(gid, []).append(((ean or '').strip().lstrip('0'), fe_size(size), price, ship, url, img))
        for rows in groups.values():
            hit = {id(by_ean[r[0]]): by_ean[r[0]] for r in rows if r[0] in by_ean}
            rows = [r for r in rows if r[1]]  # sin las tallas de niño
            p = next(iter(hit.values())) if len(hit) == 1 else None
            if not p or not rows or any(o['store'] == store for o in p['offers']):
                continue
            rep = min(rows, key=lambda r: r[2])
            if odd_price(rep[2], p):
                continue
            by_size = {s: (pr, u) for _, s, pr, _, u, _ in rows if s != 'TU'}
            sizes = sorted(by_size, key=size_sort_key)
            offer = {'store': store, 'price': rep[2], 'shipping': rep[3], 'currency': 'EUR', 'url': rep[4], 'imageUrl': rep[5], 'sizes': sizes}
            if max(r[2] for r in rows) > rep[2]:
                offer['priceMax'] = max(r[2] for r in rows)
                offer['sizePrices'] = [{'size': s, 'price': by_size[s][0], 'url': by_size[s][1]} for s in sizes]
            p['offers'].append(offer)
            n += 1
        print(f'{store}: ofertas sumadas por EAN', n)


# Marcas cuyo código de fabricante identifica el color, no solo el modelo.
CODE_BRANDS = {'adidas', 'nike', 'puma', 'jordan', 'new balance', 'mizuno', 'under armour', 'joma', 'macron', 'reusch', 'uhlsport',
               'luanvi', 'hummel', 'munich', 'kappa'}
CODE_STORES = ('FutbolEmotion', 'AdidasES', 'Futbol Factory')
# Estas sí se funden por nombre; las que clash() separó buscan aquí la ficha de su código.
CODE_JOIN = CODE_STORES + ('AdidasMX', 'AdidasCO', 'AdidasCL', 'ForumSport')


def merge_by_code(products):
    """Tiendas de CODE_STORES con el mismo código que UNA sola ficha (los EAN no siempre coinciden:
    cada tienda publica las tallas que tiene). Va después de merge_by_ean."""
    def code(p):  # "108900-01" y "10890001" son el mismo
        cs = {re.sub(r'[^A-Z0-9]', '', m.upper()) for m in p.get('mpns', ())}
        return (p['brand'].lower(), p.get('type'), *cs) if len(cs) == 1 and p['brand'].lower() in CODE_BRANDS else None
    for store in CODE_JOIN:
        sells = lambda p: any(o['store'] == store for o in p['offers'])
        by = {}
        for p in products:
            if code(p) and not sells(p):
                by.setdefault(code(p), []).append(p)
        out, n = [], 0
        for p in products:
            hit = by.get(code(p), ()) if [o['store'] for o in p['offers']] == [store] else ()
            if len(hit) == 1 and not sells(hit[0]) and not (p['offers'][0]['currency'] == 'EUR' and odd_price(p['offers'][0]['price'], hit[0])):
                hit[0]['offers'] = hit[0]['offers'] + p['offers']
                hit[0]['eans'] = sorted(set(hit[0]['eans']) | set(p['eans']))
                n += 1
            else:
                out.append(p)
        print(f'{store}: fundidas por código', n)
        products = out
    return products


if __name__ == '__main__':
    print('=== GUANTES DE ARQUERO ===')
    mine_blaz_category('FOOTSTORE_ES.csv', 'FootStoreES', 'Gants de gardien', gloves_results)
    mine_blaz_category('SPORTISGOOD_ES.csv', 'SportIsGoodES', 'Gants de gardien', gloves_results)
    mine_google_shopping_category('FOOTSTORE_FR.csv', 'FootStoreFR', 'Gants de gardien', gloves_results)
    mine_google_shopping_category('SPORTISGOOD_FR.csv', 'SportIsGoodFR', 'Gants de gardien', gloves_results)
    mine_deporte_outlet_category(['guantes', 'portero'], 'DeporteOutlet', gloves_results)
    mine_gigasport_category('GIGASPORT_DE.csv', 'GigasportDE', ('Torwarthandschuhe',), gloves_results)
    mine_gigasport_category('GIGASPORT_CH.csv', 'GigasportCH', ('Torwarthandschuhe',), gloves_results)
    mine_gigasport_category('GIGASPORT_FR.csv', 'GigasportFR', ('Gants de gardien',), gloves_results)
    mine_forumsport_category({'fútbol > guantes portero'}, gloves_results, re.compile(r'\s*guantes? (de )?portero\s*', re.I), prefix='Guantes de portero')

    adidas_es_apparel = []  # al final: así la ficha que ya existía conserva su nombre y su id
    mine_adidas_es_gear(gloves_results, balls_results, adidas_es_apparel)
    mine_planetfoot_balls(balls_results)

    print('=== PELOTAS ===')
    mine_blaz_category('FOOTSTORE_ES.csv', 'FootStoreES', 'Ballon de football', balls_results)
    mine_blaz_category('SPORTISGOOD_ES.csv', 'SportIsGoodES', 'Ballon de football', balls_results)
    mine_google_shopping_category('FOOTSTORE_FR.csv', 'FootStoreFR', 'Ballon de football', balls_results)
    mine_google_shopping_category('SPORTISGOOD_FR.csv', 'SportIsGoodFR', 'Ballon de football', balls_results)
    mine_deporte_outlet_category(['balón', 'fútbol'], 'DeporteOutlet', balls_results, check_kids_gender=False)
    mine_gigasport_category('GIGASPORT_DE.csv', 'GigasportDE', ('Fußbälle > Matchbälle', 'Fußbälle > Trainingsbälle'), balls_results)
    mine_gigasport_category('GIGASPORT_CH.csv', 'GigasportCH', ('Fußbälle > Matchbälle', 'Fußbälle > Trainingsbälle'), balls_results)
    mine_gigasport_category('GIGASPORT_FR.csv', 'GigasportFR', ('Ballons de football > Ballons de match', 'Ballons de football > Ballons d\'entraînement'), balls_results)
    mine_forumsport_category({'fútbol > balon fútbol', 'fútbol > balon fútbol sala'}, balls_results, re.compile(r'\s*bal[oó]n( de)? f[uú]tbol( sala)?\s*', re.I), prefix='Balón')

    print('=== ROPA ===')
    mine_apparel_type('shorts', 'Short', apparel_results)
    mine_apparel_type('jacket', 'Veste', apparel_results)  # incluye 'Veste de survêtement'
    mine_apparel_type('pants', 'Pantalon de survêtement', apparel_results)
    mine_apparel_type('socks', 'Chaussettes', apparel_results)
    mine_apparel_type('sweatshirt', 'Sweatshirt', apparel_results)
    mine_apparel_type('polo', 'Polo', apparel_results)
    mine_apparel_type('set', 'Ensemble', apparel_results)
    mine_apparel_type('tshirt', 'T-shirt', apparel_results)
    # Camisetas lisas de equipación (Tiro, Estro, Squadra...), 2026-12-28. "Football > Maillot >" no
    # incluye las de hincha ("Boutique du supporter > Maillot"); las de club que se cuelan van aparte.
    team_shirts = []
    mine_apparel_type('tshirt', 'Football > Maillot >', team_shirts)
    for d in team_shirts:  # "Camisetaadidas", "Camisetaml Joma": pegado así en el feed
        d['model'] = re.sub(r'^Camiseta(?=(ml|adidas|nike|puma|joma)\b)', 'Camiseta ', d['model'], flags=re.I)
    apparel_results.extend(d for d in team_shirts if is_team_shirt(d['model']))
    # Accesorios (2026-09-21, pedido de ampliar catálogo): misma sección
    # "Ropa" (no hay una sección nueva), tipos extra. jacket suma las
    # chaquetas de abrigo que no se llaman "Veste".
    for kw in ('Doudoune', 'Coupe-vent', 'Parka'):
        mine_apparel_type('jacket', kw, apparel_results)
    mine_apparel_type('shinguards', 'Protège-tibias', apparel_results)
    for kw in ('Sac de sport', 'Sac à dos', 'Sac à ballon'):
        mine_apparel_type('bag', kw, apparel_results)
    mine_apparel_type('armband', 'Brassard', apparel_results)
    # 'Chasuble' (petos) salió de ropa el 2026-09-24 por pedido explícito
    # del usuario -- es equipamiento de entrenamiento, ahora se mina en la
    # sección Entrenamiento de abajo (type 'petos').
    for kw in ('Sous maillot', 'Legging', 'Cuissard', 'Manchon jambe'):
        mine_apparel_type('baselayer', kw, apparel_results)
    for feed in REEBOK_FEEDS:
        mine_reebok(apparel_results, *feed)
    mine_planetfoot_sets(apparel_results)
    for store in ADIDAS_LATAM:
        mine_adidas_latam(*store, gloves_results, balls_results, apparel_results)

    # ForumSport (Awin, es): ropa por product_type. Adultos solamente (los '... niño' no se piden).
    for t, key, pre in FORUMSPORT_APPAREL:
        mine_forumsport_category({t}, apparel_results, re.compile(r'\s*' + re.escape(t.split('> ', 1)[1]) + r'\s*$', re.I), type_key=key, prefix=pre)

    print('=== ENTRENAMIENTO ===')
    mine_training(training_results)
    mine_sportsafe(balls_results, training_results, gloves_results)
    mine_futbolemotion_gear(gloves_results, balls_results, apparel_results, training_results)
    apparel_results.extend(adidas_es_apparel)
    mine_futbolfactory_gear(gloves_results, balls_results, apparel_results, training_results)

    # 2026-11-10 (captura del dueño): 7 "Zeus Kit Pumero Balón de fútbol Conjunto de
    # fútbol 2 piezas" (camiseta+short, talla 2XS) de Deporte Outlet entraban como
    # pelotas porque el título dice "Balón de fútbol"; también futbolines ("Kicker
    # (x10)", 35 mm) y un pack con espinilleras. Se filtra por título ya fundido.
    before = len(balls_results)
    balls_results[:] = [b for b in balls_results if not NOT_A_BALL_RE.search(b.get('model') or '')]
    print(f'pelotas: {before - len(balls_results)} que no son balones, fuera por título')

    drop_no_image(gloves_results, 'guantes')
    drop_no_image(balls_results, 'pelotas')
    drop_no_image(apparel_results, 'ropa')
    drop_no_image(training_results, 'entrenamiento')
    canonicalize_brands(gloves_results)
    canonicalize_brands(balls_results)
    canonicalize_brands(apparel_results)
    canonicalize_brands(training_results)
    gloves_merged = merge_by_code(merge_by_ean(merge_mirror_locales(merge_by_model(gloves_results))))
    balls_merged = merge_by_code(merge_by_ean(merge_mirror_locales(merge_by_model(balls_results))))
    apparel_merged = merge_by_code(merge_by_ean(merge_mirror_locales(merge_by_model(apparel_results))))
    training_merged = merge_by_code(merge_by_ean(merge_mirror_locales(merge_by_model(training_results))))
    attach_by_ean(gloves_merged + balls_merged + apparel_merged + training_merged)
    for _lbl, _m in (('guantes', gloves_merged), ('pelotas', balls_merged), ('ropa', apparel_merged), ('entrenamiento', training_merged)):
        print(f'{_lbl}: {disambiguate_models(_m)} nombres repetidos con código de fabricante')
    print('TOTAL guantes:', len(gloves_results), '->', len(gloves_merged), 'productos tras fundir por tienda')
    print('TOTAL pelotas:', len(balls_results), '->', len(balls_merged), 'productos tras fundir por tienda')
    print('TOTAL ropa:', len(apparel_results), '->', len(apparel_merged), 'productos tras fundir por tienda')
    print('TOTAL entrenamiento:', len(training_results), '->', len(training_merged), 'productos tras fundir por tienda')
    with open(GLOVES_OUT, 'w') as f:
        json.dump(gloves_merged, f, ensure_ascii=False, indent=1)
    with open(BALLS_OUT, 'w') as f:
        json.dump(balls_merged, f, ensure_ascii=False, indent=1)
    with open(APPAREL_OUT, 'w') as f:
        json.dump(apparel_merged, f, ensure_ascii=False, indent=1)
    with open(TRAINING_OUT, 'w') as f:
        json.dump(training_merged, f, ensure_ascii=False, indent=1)
