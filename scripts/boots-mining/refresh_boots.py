#!/usr/bin/env python3
"""Refresca precios/tallas/fotos de las botas minadas de los feeds Awin
(adidas ES, Sport is Good ES, Foot-Store ES, Decathlon Irlanda) -- pensado
para correr todas las noches junto al scan diario de camisetas, la misma
razón por la que products.ts nunca queda con precios viejos.

Uso: python3 scripts/boots-mining/refresh_boots.py
(asume que /tmp/feeds/*.csv ya está poblado por el paso de descarga de
feeds del scan diario -- mismo cache que usa el resto del pipeline de
camisetas, no hace su propia descarga).

Qué hace, en orden:
1. Corre mine_boots.py contra el feed cache fresco de hoy.
2. Lee src/data/boots.ts, separa en el marcador
   "===AUTO-GENERATED-BOOTS-BELOW===": todo lo de ARRIBA (header, tipos)
   se deja intacto. Todo lo de ABAJO se tira y se reconstruye entero con
   el mine de hoy, salvo las ofertas de NikeCL/NikeAR/PumaAR (sin feed,
   solo se refrescan desde Chrome): se arrastran con soicos_offers().
3. Ids deterministas (slugify(tienda-marca-modelo-terreno)) -- un mismo
   producto real conserva el mismo id de un día al otro mientras la
   tienda lo siga vendiendo, así que "reconstruir todo de cero" termina
   siendo, en la práctica, un update in-place: mismo id -> precio/talles/
   foto de hoy. Un producto nuevo en el feed de hoy que no coincide con
   ningún id existente entra como alta nueva.
4. Reclasifica Tier/Horma (src/data/bootTierData.json) sobre el archivo
   YA reconstruido -- barato, es texto, no imágenes, se re-hace entero
   sin problema.
5. Llama a extract_boot_colors.mjs (incremental -- sólo pide la foto real
   de un id si no está ya en bootDominantColors.json de una corrida
   anterior, para no re-descargar/analizar miles de fotos sin cambios
   cada noche).

Stock y tallas (2026-09-21): los feeds Awin sólo traen filas EN STOCK
(una por talla), así que reconstruir cada noche ya saca lo agotado y deja
sólo las tallas que quedan. Los huecos reales eran (a) FutbolEmotion, cuyo
snapshot manual se quedaba viejo -> ahora se descarga acá mismo cada
corrida, (b) los 71 originales, congelados -> desde 2026-12-28 se minan
como las demás, (c) ProSoccer, que no traía tallas -> ahora sí. NikeCL/
NikeAR/PumaAR (minadas a mano) no
tienen feed ni tallas y no se pueden refrescar sin Chrome real.
"""
import json, re, os, subprocess, sys, unicodedata
from collections import Counter
from urllib.parse import unquote

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "..", "catalog-mining"))
import futbolfactory_feed as ff
import shopify_feed_to_csv as shop

FEEDS = os.environ.get("FEED_DIR", "/tmp/feeds")
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
BOOTS_PATH = os.path.join(REPO_ROOT, "src", "data", "boots.ts")
TIER_OUT_PATH = os.path.join(REPO_ROOT, "src", "data", "bootTierData.json")
MINED_JSON_PATH = os.path.join(SCRIPT_DIR, "mined_boots.json")
PAIRS_JSON_PATH = os.path.join(SCRIPT_DIR, "boot_image_pairs.json")
SENTINEL = "// ===AUTO-GENERATED-BOOTS-BELOW==="
CHUNK_SIZE = 180
# Sin comisión: no vienen de lo minado, las cuelga attach_nocommission.py --gear.
NO_COMMISSION = {"Futbolmania", "Unisport", "Newsport", "Open Sports", "Sporting", "Sportotal", "Dexter", "Stock Center"}


def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode('ascii')
    s = re.sub(r'[^a-zA-Z0-9]+', '-', s).strip('-').lower()
    return s


def ts_string(s):
    return json.dumps(s, ensure_ascii=False)


def ts_entry(e, indent=2):
    pad = " " * indent
    lines = [pad + "{"]
    lines.append(f"{pad}  id: {ts_string(e['id'])},")
    lines.append(f"{pad}  brand: {ts_string(e['brand'])},")
    lines.append(f"{pad}  model: {ts_string(e['model'])},")
    lines.append(f"{pad}  groundType: {ts_string(e['groundType'])},")
    if e.get('ageGroup'):
        lines.append(f"{pad}  ageGroup: {ts_string(e['ageGroup'])},")
    lines.append(f"{pad}  offers: [")
    for o in e['offers']:
        lines.append(f"{pad}    {{")
        lines.append(f"{pad}      store: {ts_string(o['store'])},")
        lines.append(f"{pad}      price: {o['price']},")
        if o.get('priceMax'):
            lines.append(f"{pad}      priceMax: {o['priceMax']},")
        lines.append(f"{pad}      shipping: {o['shipping']},")
        lines.append(f"{pad}      currency: {ts_string(o['currency'])},")
        lines.append(f"{pad}      url: {ts_string(o['url'])},")
        lines.append(f"{pad}      imageUrl: {ts_string(o['imageUrl'])},")
        sizes_str = ", ".join(ts_string(s) for s in o['sizes'])
        lines.append(f"{pad}      sizes: [{sizes_str}],")
        if o.get('sizePrices'):
            lines.append(f"{pad}      sizePrices: [")
            for sp in o['sizePrices']:
                lines.append(
                    f"{pad}        {{ size: {ts_string(sp['size'])}, price: {sp['price']}, url: {ts_string(sp['url'])} }},"
                )
            lines.append(f"{pad}      ],")
        lines.append(f"{pad}    }},")
    lines.append(f"{pad}  ],")
    lines.append(pad + "},")
    return "\n".join(lines)


FUTBOLEMOTION_FEED_URL = (
    "https://pf.tradetracker.net/?aid=514692&encoding=utf-8&type=csv&fid=2066871"
    "&categoryType=2&additionalType=2&csvDelimiter=%3B&csvEnclosure=%22&filter_extended=1"
)
FUTBOLEMOTION_PATH = os.environ.get("FUTBOLEMOTION_FEED_PATH", "/tmp/feeds/futbolemotion_feed.csv")


def download_futbolemotion():
    """FutbolEmotion (TradeTracker) no pasa por la descarga Awin del scan
    diario y su snapshot manual del 09-12 se quedó 9 dias viejo: 569
    variantes de talla ya vendidas seguian apareciendo. El feed es una URL
    publica sin login (~35MB, ~1 min). Si la descarga falla o viene
    truncada se conserva el archivo anterior (mejor viejo que nada)."""
    import urllib.request
    tmp = FUTBOLEMOTION_PATH + ".tmp"
    try:
        with urllib.request.urlopen(FUTBOLEMOTION_FEED_URL, timeout=300) as r, open(tmp, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
        head = open(tmp, encoding="utf-8", errors="replace").readline()
        rows = sum(1 for _ in open(tmp, "rb"))
        if "product ID" not in head or rows < 5000:
            raise ValueError(f"feed sospechoso (header={head[:40]!r}, lineas={rows})")
        os.replace(tmp, FUTBOLEMOTION_PATH)
        print(f"FutbolEmotion feed descargado ({rows} lineas)")
    except Exception as e:  # noqa: BLE001 -- cualquier falla de red/formato cae al snapshot previo
        print(f"WARNING: no se pudo refrescar el feed de FutbolEmotion ({e}); se usa el snapshot anterior")
        if os.path.exists(tmp):
            os.remove(tmp)


def run_mine_boots():
    print("--- running mine_boots.py ---")
    subprocess.run([sys.executable, os.path.join(SCRIPT_DIR, "mine_boots.py")], check=True, cwd=SCRIPT_DIR)


def split_boots_ts():
    src = open(BOOTS_PATH, encoding="utf-8").read()
    idx = src.find(SENTINEL)
    if idx == -1:
        raise SystemExit(
            f"No se encontró el marcador {SENTINEL!r} en {BOOTS_PATH} -- "
            "no se puede regenerar sin riesgo de pisar los tipos. Revisar a mano."
        )
    # el prefijo incluye la línea del marcador y su comentario explicativo
    marker_end = src.find("\n\n", idx)
    prefix = src[: marker_end + 2] if marker_end != -1 else src[:idx] + SENTINEL + "\n\n"
    return prefix


AGE_FIELD = '  ageGroup?: "kids";\n'


def ensure_age_field(prefix):
    """El header de boots.ts (que este script nunca reescribe) tiene que
    declarar `ageGroup` en BootProduct antes de que se escriba la primera
    bota de niño, o el build falla con "Object literal may only specify
    known properties". Se agrega solo si falta: idempotente."""
    if AGE_FIELD in prefix:
        return prefix
    anchor = "  groundType: string;\n  offers: BootOffer[];\n}"
    if anchor not in prefix:
        raise SystemExit("No encuentro la interfaz BootProduct en el header de boots.ts para declarar ageGroup.")
    return prefix.replace(
        anchor,
        '  groundType: string;\n'
        '  // Botas de niño (2026-10-09, ver mine_boots.py): ausente = adulto.\n'
        + AGE_FIELD + "  offers: BootOffer[];\n}",
        1,
    )


SOICOS_OFFER = re.compile(
    r'store: "(NikeCL|NikeAR|PumaAR)",\s+price: ([\d.]+),\s+shipping: ([\d.]+),\s+currency: "([^"]+)",\s+'
    r'url: "([^"]+)",\s+imageUrl: "([^"]*)",\s+sizes: \[([^\]]*)\]')


def soicos_style(url):
    """Código de fabricante en la URL de Nike CL/AR ("hj2146-600") o Puma AR ("109146.html?color=01")."""
    u = unquote(url)
    m = re.search(r"\b([a-z]{2}\d{4}-\d{3})\b", u, re.I) or re.search(r"/(\d{6})\.html\?color=(\d{2})", u)
    return "-".join(m.groups()).upper() if m else ""


def soicos_offers(src):
    """Nike CL/AR y Puma AR no tienen feed: sus ofertas pasan de un boots.ts al
    siguiente tal cual (las refresca soicos_apply.py desde Chrome, y boots.ts no
    publica las vencidas). Entran a la fusión como una tienda más, con su código."""
    out = []
    for b in re.split(r'\n  \{\n(?=    id: ")', src)[1:]:
        f = {k: (re.search(rf'\n    {k}: "([^"]*)"', b) or [None, ""])[1] for k in ("brand", "model", "groundType", "ageGroup")}
        for store, price, ship, cur, url, img, sizes in SOICOS_OFFER.findall(b):
            out.append({"store": store, **{k: v for k, v in f.items() if v or k != "ageGroup"}, "price": float(price),
                        "shipping": float(ship) or 0, "currency": cur, "url": url, "imageUrl": img,
                        "sizes": re.findall(r'"([^"]+)"', sizes), "style": soicos_style(url)})
    return out


IMAGE_OK_PATH = os.path.join(SCRIPT_DIR, "image_ok.json")
# md5 del JPEG de 959 bytes "No image available" que images2.productserve.com
# devuelve con HTTP 200 cuando la foto original ya no existe.
PRODUCTSERVE_PLACEHOLDER_MD5 = "84fe74f622f163b924b962997adda0e1"


def drop_dead_images(mined):
    """Saca las ofertas cuya foto es el placeholder de productserve (el
    producto ya no existe en la tienda: ProSoccer/Decathlon dieron 181 y 3
    cards con "No image available", 2026-09-21). Las URLs con foto real se
    cachean en image_ok.json para chequear sólo las nuevas cada noche. Si
    la red falla no se descarta nada (sólo se descarta lo confirmado)."""
    import hashlib, urllib.request, concurrent.futures as cf
    ok = set(json.load(open(IMAGE_OK_PATH))) if os.path.exists(IMAGE_OK_PATH) else set()
    todo = sorted({d["imageUrl"] for d in mined if "images2.productserve.com" in (d.get("imageUrl") or "")} - ok)

    def check(u):
        try:
            body = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read()
            return u, hashlib.md5(body).hexdigest() != PRODUCTSERVE_PLACEHOLDER_MD5
        except Exception:  # noqa: BLE001 -- red caída/timeout: no es evidencia de foto muerta
            return u, None

    dead = set()
    with cf.ThreadPoolExecutor(16) as ex:
        for u, good in ex.map(check, todo):
            if good:
                ok.add(u)
            elif good is False:
                dead.add(u)
    json.dump(sorted(ok), open(IMAGE_OK_PATH, "w"), indent=0)
    print(f"image check: {len(todo)} new urls, {len(dead)} dead-photo offers dropped")
    return [d for d in mined if d.get("imageUrl") not in dead]


def _image_key(url):
    # Foot-Store/Sport is Good ES+FR son tiendas espejo del mismo backend
    # (mismo archivo real en cdn.blazimg.com para el mismo colorway) --
    # esa foto es la identidad real de "misma bota, mismo color" entre
    # tiendas. Sin foto de ese CDN no se funde nada (key None).
    m = re.search(r'blazimg\.com/\d+/product/([^&?]+)', unquote(url or ""))
    return m.group(1) if m else None


def merge_mirror_offers(mined):
    """Funde ofertas del MISMO colorway real vendido en varias tiendas
    espejo (2026-09-19, ~1000 cards repetidas en botas). Key: marca +
    modelo + terreno + foto real -- la foto evita repetir el bug de
    colorways de precio distinto fundidos en uno."""
    order, groups = [], {}
    for d in mined:
        ik = _image_key(d.get("imageUrl"))
        key = (d["brand"].lower(), d["model"].lower(), d["groundType"], d.get("ageGroup"), ik) if ik else ("solo", len(order))
        # una tienda no puede aportar dos ofertas al mismo producto (la
        # UI las identifica por tienda) -- si ya está, queda aparte.
        if key in groups and any(x["store"] == d["store"] for x in groups[key]):
            key = ("dup", len(order))
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append(d)
    return merge_by_code([groups[k] for k in order])


def _codes(d):
    """EANs de la oferta + su código de fabricante (estilo-color)."""
    codes = {e.lstrip("0") for e in d.get("eans", ())}
    # Sin guiones: Puma "108900-01" es "10890001" en otra tienda. Con la marca:
    # hay códigos solo numéricos ("015110") que otra marca podría repetir.
    style = re.sub(r"[^A-Z0-9]", "", (d.get("style") or "").upper())
    if len(style) >= 5:
        codes.add(f"style:{re.sub(r'[^a-z]', '', (d.get('brand') or '').lower())}:{style}")
    return codes


def _same_style(a, b):
    """False si dos grupos traen códigos de fabricante que no tienen nada que ver: Futbol Emotion
    repite en una Diadora de 90 EUR el EAN de otra de 236 (2026-12-30). "UF3F51W" sí es "UF3FV9UF3F51W"."""
    sa, sb = ({re.sub(r"[^A-Z0-9]", "", (d.get("style") or "").upper()) for d in g} - {""} for g in (a, b))
    return not sa or not sb or any(x in y or y in x for x in sa for y in sb)


def merge_by_code(groups):
    """Segunda pasada (2026-09-30): funde grupos que venden EXACTAMENTE la
    misma bota, por dos llaves:
    - EAN: código de barras de una talla de un colorway. Pero cada tienda
      solo lista los talles que tiene en stock, así que dos tiendas con la
      misma bota muchas veces no comparten ningún EAN.
    - Código de fabricante estilo-color (Nike "FJ2586-002", adidas "IH7161"),
      igual para todos los talles: el `mpn` de Foot-Store / Sport is Good, el
      prefijo del id de adidas y una etiqueta de Pro:Direct.
    Primer caso real: Nike Phantom GX II Elite SG FJ2586-002, 269 EUR en
    Foot-Store y 90 EUR en Pro:Direct. La foto (`_image_key`) solo sirve entre
    tiendas espejo; esto sirve entre cualquiera. Nunca junta dos ofertas de
    la misma tienda en una ficha."""
    out, by_code = [], {}
    for g in groups:
        codes = set().union(*(_codes(d) for d in g))
        stores = {d["store"] for d in g}
        # niño con adulto nunca (tallas distintas), aunque un código coincida
        age = g[0].get("ageGroup")
        # Primero EAN y en orden fijo: el código es igual en bebé y niño, y recorrer el set tal cual
        # elegía al azar en cada corrida (Hummel Top Star 216568-6429, 2026-12-30).
        target = next((by_code[c] for c in sorted(codes, key=lambda c: (c.startswith("style:"), c)) if c in by_code
                       and out[by_code[c]][0].get("ageGroup") == age and _same_style(g, out[by_code[c]])
                       and not stores & {d["store"] for d in out[by_code[c]]}), None)
        if target is None:
            target = len(out)
            out.append([])
        out[target].extend(g)
        for c in codes:
            by_code.setdefault(c, target)
    return out


def old_ids_by_url(auto_section_src):
    """url de oferta -> id de la ficha que la tenía ayer."""
    out, cur = {}, None
    for m in re.finditer(r'\bid: "([^"]+)"|\burl: "([^"]+)"', auto_section_src):
        if m.group(1):
            cur = m.group(1)
        elif cur:
            out.setdefault(m.group(2), cur)
    return out


def build_entries(mined, used_ids, old_id_by_url=None):
    entries = []
    seen_ids = set(used_ids)
    old_id_by_url = old_id_by_url or {}
    # Los feeds no vienen en un orden estable entre dias. Sin ordenar aca,
    # boots.ts se reescribe casi entero cada scan (303 ids solo movidos de
    # sitio en el pase del 2026-09-21) y -- peor -- el sufijo "-2" que
    # desempata ids repetidos se reparte distinto cada dia, asi que un id
    # puede saltar entre "x" y "x-2" sin que el producto cambie. Los ids
    # cargan favoritos (ver "Product id stability" en catalog-mining).
    groups = sorted(
        merge_mirror_offers(mined),
        key=lambda g: (slugify(f"{g[0]['store']}-{g[0]['brand']}-{g[0]['model']}-{g[0]['groundType']}"), g[0]['url']),
    )
    def base_of(g):
        d = g[0]
        # "-ninos" en las de niño: adidas ES titula igual la de niño y la de
        # adulto, y sin el sufijo su id competiría con el de la adulta
        # (que pasaría a "-<estilo>" y perdería su URL).
        kids = "-ninos" if d.get("ageGroup") == "kids" else ""
        return slugify(f"{d['store']}-{d['brand']}-{d['model']}-{d['groundType']}") + kids

    base_count = {}
    for g in groups:
        base_count[base_of(g)] = base_count.get(base_of(g), 0) + 1
    # La ficha conserva la URL de ayer si alguna de sus ofertas ya estaba en
    # ella: si no, una tienda que se suma (Sport is Good ES pasó de 7.700 a
    # 23.000 filas de fútbol el 2026-11-30) le cambiaba el prefijo del id a
    # ~1.000 fichas indexadas. Se reservan antes que los ids calculados, para
    # que uno calculado no le quite a otra ficha el suyo de ayer.
    sticky = {}
    # Si una ficha se partió en dos, la URL es de la mitad con más ofertas de ayer.
    votes = {}
    for k, g in enumerate(groups):
        for x in g:
            if o := old_id_by_url.get(x["url"]):
                votes.setdefault(o, Counter())[k] += 1
    owner = {o: max(v, key=lambda k: (v[k], -k)) for o, v in votes.items()}
    for k, g in enumerate(groups):
        o = next((o for x in g if (o := old_id_by_url.get(x["url"])) and o not in seen_ids and owner[o] == k), None)
        if o:
            sticky[k] = o
            seen_ids.add(o)
    for k, group in enumerate(groups):
        d = group[0]
        base = base_of(group)
        # Varios colorways con el mismo nombre: el sufijo es su código de
        # fabricante ("-ih7161"), que no cambia, en vez de un contador que
        # dependía del orden del feed y podía hacer que "-4" mostrara otra
        # bota al día siguiente (2026-09-30). El contador queda solo para los
        # que no traen código.
        style = next((slugify(x["style"]) for x in group if x.get("style")), "")
        sid = f"{base}-{style}" if base_count[base] > 1 and style else base
        if k in sticky:
            sid = sticky[k]
        else:
            i = 2
            while sid in seen_ids:
                sid = f"{base}-{i}"
                i += 1
            seen_ids.add(sid)
        entries.append({
            "id": sid,
            "brand": d["brand"],
            "model": d["model"],
            "groundType": d["groundType"],
            **({"ageGroup": d["ageGroup"]} if d.get("ageGroup") else {}),
            "offers": [{
                "store": g["store"],
                "price": g["price"],
                **({"priceMax": g["priceMax"]} if g.get("priceMax") else {}),
                "shipping": g["shipping"],
                "currency": g["currency"],
                "url": g["url"],
                "imageUrl": g["imageUrl"],
                "sizes": g["sizes"],
                **({"sizePrices": g["sizePrices"]} if g.get("sizePrices") else {}),
            } for g in group],
        })
    return entries


def old_prices_by_id(auto_section_src):
    """Precio actual por id en la sección auto-generada VIEJA (antes de
    este refresh), para poder reportar cuántos precios cambiaron de
    verdad -- sólo para el log, no se guarda en ningún lado."""
    prices = {}
    for m in re.finditer(
        r'id: "([^"]+)".*?price: ([\d.]+),',
        auto_section_src,
        re.S,
    ):
        boot_id, price = m.group(1), m.group(2)
        if boot_id not in prices:
            prices[boot_id] = float(price)
    return prices


def write_boots_ts(prefix, entries):
    chunks = [entries[i:i + CHUNK_SIZE] for i in range(0, len(entries), CHUNK_SIZE)]
    out = [prefix]
    chunk_names = []
    for idx, chunk in enumerate(chunks, start=1):
        name = f"minedBootProductsChunk{idx}"
        chunk_names.append(name)
        out.append(f"const {name}: BootProduct[] = [\n")
        for e in chunk:
            out.append(ts_entry(e) + "\n")
        out.append("];\n\n")

    out.append("export const bootProducts: BootProduct[] = [\n")
    for name in chunk_names:
        out.append(f"  ...{name},\n")
    out.append("].flatMap(soicosFresh);\n")  # vencimiento Soicos: no quitarlo

    with open(BOOTS_PATH, "w", encoding="utf-8") as f:
        f.write("".join(out))


def run_tier_classification():
    """Misma lógica que classify_boot_tier.py (real, transcripta de la
    hoja de referencia del usuario) -- se re-corre entera sobre el
    boots.ts ya reconstruido. Es sólo texto (sin red),
    así que no hace falta hacerla incremental."""
    print("--- classifying Tier/Horma ---")
    src = open(BOOTS_PATH, encoding="utf-8").read()
    entry_re = re.compile(
        r'\{\s*\n\s*id: "([^"]+)",\s*\n\s*brand: "([^"]+)",\s*\n\s*model: "([^"]+)",'
    )
    img_re = re.compile(r'imageUrl: "([^"]+)"')

    entries = []
    for m in entry_re.finditer(src):
        boot_id, brand, model = m.group(1), m.group(2), m.group(3)
        rest = src[m.end():m.end() + 4000]
        img_m = img_re.search(rest)
        image_url = img_m.group(1) if img_m else None
        entries.append({"id": boot_id, "brand": brand, "model": model, "imageUrl": image_url})

    print(f"entries found: {len(entries)}")

    BRAND_RULES = {
        "adidas": [
            ("1+", ["elite+", "elite ft", "elite plus"]),
            ("1", ["elite"]),
            ("2", ["pro"]),
            ("3", ["league"]),
            ("4", ["club"]),
        ],
        "nike": [
            ("1+", ["elite se", "blueprint"]),
            ("1", ["elite"]),
            ("2", ["pro"]),
            ("3", ["academy"]),
            ("4", ["club"]),
        ],
        "puma": [
            ("1+", ["ultimate se", "ultimate carbon"]),
            ("1", ["ultimate"]),
            ("2", ["pro"]),
            ("3", ["match"]),
            ("4", ["play"]),
        ],
        "mizuno": [
            ("1+", ["japan", "mij", "beta japan"]),
            ("1", ["elite"]),
            ("2", ["pro"]),
            ("3", ["select"]),
            ("4", ["club"]),
        ],
        "new balance": [
            ("1", ["elite", "pro"]),
            ("2", ["team"]),
            ("3", ["magique"]),
            ("4", ["academy"]),
        ],
        "skechers": [
            ("1", ["elite"]),
            ("2", ["pro"]),
            ("3", ["academy"]),
            ("4", ["club"]),
        ],
        "joma": [
            ("1+", ["aguila pro"]),
            ("2", ["propulsion", "top flex"]),
            ("3", ["aguila col", "prop lite", "prop.lite"]),
            ("4", ["toledo", "dribling"]),
        ],
        # Reebok: Elite (Pro:Direct la llama "Premier") > Pro > League
        # (Pro:Direct: "Club", mismo EAN) > Touch (de entrada, 50 EUR).
        "reebok": [
            ("1", ["elite", "premier"]),
            ("2", ["pro"]),
            ("3", ["league", "club"]),
            ("4", ["touch"]),
        ],
        "kipsta": [
            ("1+", ["viralto iv", "traxium"]),
            ("1", ["viralto iv"]),
            ("2", ["viralto iii"]),
            ("3", ["viralto ii"]),
            ("4", ["viralto i", "agility"]),
        ],
    }
    BRAND_HORMA = {
        "adidas": "Media/Estandar",
        "nike": "Estrecha/Media",
        "puma": "Media (bimodal: Ultra estrecha, Future ancha)",
        "mizuno": "Media/Ancha (anatomica de precision)",
        "new balance": "Media/Ancha (ofrece Wide)",
        "skechers": "Media/Ancha",
        "joma": "Media/Estandar",
        "kipsta": "Ancha/Comoda",
    }
    BRAND_ALIASES = {
        "kipsta": "kipsta",
        "decathlon": "kipsta",
        "new balance": "new balance",
        "newbalance": "new balance",
    }
    ADIDAS_NUMBERED_RE = re.compile(r'\.([1-4])\b')

    def normalize(s):
        s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
        return s.lower()

    def classify(brand, model):
        b = normalize(brand)
        b = BRAND_ALIASES.get(b, b)
        rules = BRAND_RULES.get(b)
        if not rules:
            return None, None
        m = normalize(model)
        for tier, keywords in rules:
            for kw in keywords:
                if re.search(r'(?<![a-z])' + re.escape(kw) + r'(?![a-z])', m):
                    return tier, BRAND_HORMA.get(b)
        if b == "adidas":
            num_m = ADIDAS_NUMBERED_RE.search(m)
            if num_m:
                return num_m.group(1), BRAND_HORMA.get(b)
        return None, BRAND_HORMA.get(b)

    tier_data = {}
    matched = 0
    by_brand_unmatched = {}
    for e in entries:
        tier, horma = classify(e["brand"], e["model"])
        if tier:
            matched += 1
            tier_data[e["id"]] = {"tier": tier, "horma": horma}
        else:
            b = normalize(e["brand"])
            by_brand_unmatched[b] = by_brand_unmatched.get(b, 0) + 1

    print(f"matched: {matched}/{len(entries)}")
    print("unmatched by brand:", by_brand_unmatched)

    with open(TIER_OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(tier_data, f, ensure_ascii=False, separators=(",", ":"))

    with open(PAIRS_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump([{"id": e["id"], "imageUrl": e["imageUrl"]} for e in entries if e["imageUrl"]], f)


def run_color_extraction():
    print("--- extracting dominant colors (incremental) ---")
    subprocess.run(["node", os.path.join(SCRIPT_DIR, "extract_boot_colors.mjs")], check=True)


ALIASES_PATH = os.path.join(SCRIPT_DIR, "..", "..", "src", "data", "bootAliases.json")


def update_aliases(old_auto_section, entries):
    """Id que desaparece -> id de la ficha que hoy tiene alguna de sus mismas
    ofertas (misma URL de tienda). Pasa cuando merge_by_code funde dos fichas
    en una: sin esto, la URL vieja (indexada, en favoritos) daría 404. Se
    acumula entre corridas; nunca se guarda un alias de un id vivo y las
    cadenas (a -> b -> c) se resuelven a su destino final."""
    aliases = json.load(open(ALIASES_PATH)) if os.path.exists(ALIASES_PATH) else {}
    live = {e["id"] for e in entries}
    url_to_id = {o["url"]: e["id"] for e in entries for o in e["offers"]}
    added = 0
    for m in re.finditer(r'\n  \{\n    id: "([^"]+)"(.*?)(?=\n  \{\n    id: "|\Z)', old_auto_section, re.S):
        old_id = m.group(1)
        if old_id in live:
            continue
        target = next((url_to_id[u] for u in re.findall(r'url: "([^"]+)"', m.group(2)) if u in url_to_id), None)
        if target and aliases.get(old_id) != target:
            aliases[old_id] = target
            added += 1
    for k in list(aliases):
        seen = {k}
        while aliases.get(k) in aliases and aliases[k] not in seen:
            seen.add(aliases[k])
            aliases[k] = aliases[aliases[k]]
        if k in live:
            del aliases[k]
    with open(ALIASES_PATH, "w", encoding="utf-8") as f:
        json.dump(dict(sorted(aliases.items())), f, ensure_ascii=False, indent=0)
    return added


# El código de suela escrito en el NOMBRE manda sobre lo que infirió cada
# minero (categoría de la tienda, frases de la descripción). Auditoría
# 2026-12-17: 329 "FG/MG" guardadas como FG, 232 "Turf" sin suela o como AG,
# "Morelia Neo IV Pro FG" como AG. Sin código en el nombre, queda lo inferido;
# las de sala (IC) no se tocan.
SOLE_CODES = (("FG", r"\bFG\b"), ("AG", r"\bAG\b"), ("SG", r"\bSG\b"),
              ("MG", r"\b(?:MG|FxG)\b"), ("TF", r"\b(?:TF|[Tt]urf|TURF)\b"))


def ground_from_name(name):
    return "/".join(code for code, pat in SOLE_CODES if re.search(pat, name or ""))


def main():
    assert ground_from_name("Nike Phantom 6 Academy FG/MG Niño") == "FG/MG"
    assert ground_from_name("adidas F50 League LL Turf") == "TF"
    assert ground_from_name("Viralto I Turf TF - Orange") == "TF"
    assert ground_from_name("adidas F50 FxG") == "MG"
    assert ground_from_name("Predator Club IN") == ""
    download_futbolemotion()
    run_mine_boots()
    mined = json.load(open(MINED_JSON_PATH, encoding="utf-8"))

    prefix = ensure_age_field(split_boots_ts())

    # Precios viejos de la sección auto-generada (para el reporte de abajo),
    # leídos ANTES de sobreescribir el archivo.
    full_old_src = open(BOOTS_PATH, encoding="utf-8").read()
    old_auto_section = full_old_src[full_old_src.index("BootProduct[] = ["):]
    mined += soicos_offers(old_auto_section)
    old_prices = old_prices_by_id(old_auto_section)
    old_auto_ids = set(old_prices.keys())

    mined = drop_dead_images(mined)
    for d in mined:
        # Sala (IC) se respeta: tag() la marca a propósito sobre lo inferido.
        # "AG-PRO" ya es más preciso que el "AG" que da el nombre.
        new = ground_from_name(d.get("model"))
        if d["groundType"] != "IC" and new and not d["groundType"].startswith(new):
            d["groundType"] = new

    # Una tienda que HOY no aporta ni una oferta, pero que ayer tenia ofertas
    # en boots.ts, casi nunca significa "se quedo sin stock": significa que su
    # feed no estaba. mine_boots.py imprime "<tienda>: feed not found, skipped"
    # y sigue, y como boots.ts se reconstruye entero desde lo minado, esa
    # tienda desaparece del catalogo sin que nada falle.
    # Paso de verdad el 2026-10-03: /tmp estaba vacio (se limpia al reiniciar),
    # faltaba /tmp/feeds/PRODIRECT_ES_BOOTS.json, y la corrida borro las 1.104
    # ofertas de Pro:Direct ES y 692 fichas enteras -- sin un solo error.
    # FutbolEmotion ya tenia su propia red (usa el snapshot anterior y avisa);
    # esto es la misma idea para cualquier tienda: antes que publicar un
    # catalogo mutilado, parar y decir cual feed falta.
    old_stores = set(re.findall(r'store: "([^"]+)"', old_auto_section))
    today_stores = {b["store"] for b in mined if b.get("store")}
    # Las tiendas sin comisión no vienen de lo minado: las cuelga
    # después attach_nocommission.py --gear, así que nunca "aportan" nada aquí.
    vanished = old_stores - today_stores - NO_COMMISSION
    # Pro:Direct oculta a propósito (bloqueo de 7+ días), no feed perdido.
    if shop.prodirect_boots_hidden(os.path.join(FEEDS, "PRODIRECT_ES_BOOTS.json")):
        vanished.discard("Pro:Direct ES")
    # Futbol Factory depende de su lectura de tallas: si caducó, sus botas se quitan y el resto sigue.
    if "Futbol Factory" in vanished and not ff.load():
        print("WARNING: Futbol Factory sin tallas recientes (futbolfactory_feed.py): sus botas salen hoy")
        vanished.discard("Futbol Factory")
    if vanished:
        sys.exit(
            "ABORTADO: estas tiendas tenian ofertas en boots.ts y hoy aportaron CERO: "
            f"{sorted(vanished)}.\nCasi seguro falta su feed en /tmp/feeds (mira las lineas "
            "'feed not found, skipped' de arriba). No se reescribe boots.ts: publicarlo "
            "borraria esas ofertas del sitio. Reconstrui el feed que falte y volve a correr."
        )

    entries = build_entries(mined, set(), old_ids_by_url(old_auto_section))
    write_boots_ts(prefix, entries)

    new_ids = {e["id"] for e in entries}
    n_alias = update_aliases(old_auto_section, entries)
    added = new_ids - old_auto_ids
    removed = old_auto_ids - new_ids
    price_changed = 0
    for e in entries:
        old_p = old_prices.get(e["id"])
        new_p = e["offers"][0]["price"]
        if old_p is not None and old_p != new_p:
            price_changed += 1

    run_tier_classification()
    run_color_extraction()

    print("\n=== refresh_boots.py summary ===")
    print(f"total mined offers today: {len(entries)}")
    print(f"new products (not seen before): {len(added)}")
    print(f"products missing from today's feed (dropped, see docstring): {len(removed)}")
    print(f"existing products with a price change: {price_changed}")
    print(f"fichas fundidas con otra (URL vieja -> redirección 308): {n_alias}")


if __name__ == "__main__":
    main()
