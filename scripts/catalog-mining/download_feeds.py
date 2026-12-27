#!/usr/bin/env python3
"""Descarga los feeds conectados a FEED_DIR (/tmp/feeds), sin LLM.

Hasta el 2026-10-09 la descarga la hacía la sesión de Claude del scan diario:
si Claude no arrancaba (OAuth caducado, límite semanal, 16 de 62 noches) no se
bajaba nada y no se refrescaba nada. Esto la hace en Python puro, antes de
invocar a Claude (scripts/daily_refresh.sh).

Qué baja: cada `AWIN_FEED_URL_<NOMBRE>` de .env.local -> <NOMBRE>.csv (menos
TICKETNET_DE: el programa cerró el 2026-09-01) y los tres feeds TradeTracker
que ya se bajaban (FUTBOLFACTORY, SHOPREALBETIS, futbolemotion_feed). Las dos
FR se traducen al esquema Google (ver GOOGLE). Al final avisa "STALE <NOMBRE>
<N> días" por cada archivo de más de 48 h.

Guarda: cada archivo se baja a <nombre>.csv.tmp y solo reemplaza al anterior
si trae cabecera y al menos el 80 % de las líneas del anterior. Si no, el
anterior se queda (con su fecha vieja, así refresh_offers.py lo ve como "no
descargado hoy" y no toca esa tienda). Nunca deja un archivo a medias.

Uso: python3 scripts/catalog-mining/download_feeds.py [NOMBRE ...]
"""
import concurrent.futures, csv, glob, gzip, http.client, os, re, shutil, sys, time, urllib.error, urllib.parse, urllib.request

csv.field_size_limit(1 << 27)
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
FEED_DIR = os.environ.get("FEED_DIR", "/tmp/feeds")
# TICKETNET_DE: el anunciante se llama "CLOSED 01.09.2026" (cerró el 2026-09-01); Awin sigue
# sirviendo su feed (2.683 filas EUR, tracking vivo) pero no consta que aún pague comisión.
# Para volver a bajarlo: TICKETNET_DE=1 (y mine_tickets.py lo lee con la misma variable).
SKIP = set() if os.environ.get("TICKETNET_DE") == "1" else {"TICKETNET_DE"}
# FOOTSTORE_FR / SPORTISGOOD_FR venían de un feed "darwin" de Awin con esquema Google
# Shopping (F4134/F4137), que da 404 desde el 2026-10-27. Ahora se bajan del feed estándar
# (fid 86405/87833) y aquí se traducen al esquema Google de siempre, para que
# refresh_offers, mine_boots, mine_gear, refresh_gear, mine_women y update_gtins no cambien.
# Comprobado contra el darwin del 10-26 (Sport Is Good, mismos datos): link, aw_deep_link
# (cread con ued=link), gtin, mpn, talla, color, item_group_id, precios y foto salen idénticos
# en >99,8 % de las filas. Diferencia que queda: la descripción viene cortada a ~1.000
# caracteres y con tildes.
GOOGLE = {"FOOTSTORE_FR", "SPORTISGOOD_FR"}
GOOGLE_COLS = ["advertiser_id", "advertiser_name", "id", "title", "description", "link", "image_link",
               "aw_deep_link", "product_type", "gtin", "mpn", "brand", "availability", "price",
               "sale_price", "condition", "color", "gender", "size", "item_group_id", "shipping"]
# ADIDAS_MX / ADIDAS_CO (Awin 79918 / 79924, aprobados 2026-10-28): esquema distinto al de adidas CL; se
# traducen al de CL al bajarlos para que toda la minería los lea con el mismo código (adidas_latam_feed.py).
ADIDAS_LATAM = {"ADIDAS_MX", "ADIDAS_CO"}
# Subside Sports DE: feed en alemán con su marca propia (Retake) y dorsales; subside_feed.py deja
# solo camisetas oficiales con títulos en inglés (2026-12-03).
SUBSIDE = {"SUBSIDE_DE"}
# impact.com (FTP de catálogos, usuario creado 2026-11-18): Umbro UK, programa 60189,
# catálogo 39004 en formato Google Merchant TXT (tabulado). Se traduce al esquema Google
# de GOOGLE_COLS. Su availability viene vacía en todas las filas: el feed solo lista lo
# que se vende, así que estar en el feed = en stock. sale_price va siempre lleno (precio
# cobrado), porque pick.py lee una sola columna de precio. Envío medido en umbro.co.uk
# (customer-care/delivery-information, 2026-11-18): Evri 3,99 GBP, gratis desde 60 GBP.
IMPACT = {"UMBRO_UK": "Umbro/impact-Google-Shopping_GOOGLE_TXT.txt.gz"}
TT = "https://pf.tradetracker.net/?aid=514692&encoding=utf-8&type=csv&fid={}&categoryType=2&additionalType=2&csvDelimiter=%3B&csvEnclosure=%22&filter_extended=1"
TRADETRACKER = {"FUTBOLFACTORY": TT.format(2551751), "SHOPREALBETIS": TT.format(2291247),
                "futbolemotion_feed": TT.format(2066871)}


def feeds():
    env = open(os.environ.get("ENV_FILE", os.path.join(REPO, ".env.local")), encoding="utf-8").read()
    out = {m.group(1): m.group(2).strip().strip('"')
           for m in re.finditer(r"^AWIN_FEED_URL_([A-Z0-9_]+)=(.+)$", env, re.M) if m.group(1) not in SKIP}
    out.update(TRADETRACKER)
    ftp = {k: m.group(1).strip().strip("'\"") for k in ("HOST", "USER", "PASSWORD")
           if (m := re.search(rf"^IMPACT_FTP_{k}=(.+)$", env, re.M))}
    if len(ftp) == 3:
        q = lambda x: urllib.parse.quote(x, safe="")
        out.update({n: f"ftp://{q(ftp['USER'])}:{q(ftp['PASSWORD'])}@{ftp['HOST']}/{p}" for n, p in IMPACT.items()})
    return out


def lines(path):
    n = 0
    with open(path, "rb") as f:
        while b := f.read(1 << 22):
            n += b.count(b"\n")
    return n


def rows(path):
    """Productos (filas CSV), no líneas: una descripción puede traer saltos de línea."""
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as f:
        d = ";" if f.readline().count(";") > 4 else ","
        return sum(1 for _ in csv.reader(f, delimiter=d))


# Las partes 2 y 3 de Sport Is Good FR (fid 119715/119717) no traen delivery_cost; la parte 1
# dice 7,99 en el 99,8 % de sus filas de fútbol (2026-11-30), sin un umbral de envío gratis claro.
SHIP = {"61919": "7.99"}


def to_google(src, dst):
    """Feed estándar de Awin (cabecera aw_product_id...) -> esquema Google del feed darwin."""
    with open(src, newline="", encoding="utf-8-sig") as f, open(dst, "w", newline="", encoding="utf-8-sig") as g:
        w = csv.writer(g)
        w.writerow(GOOGLE_COLS)
        for r in csv.DictReader(f):
            link = r["merchant_deep_link"].split("?")[0]  # el estándar añade ?variant=<talla>
            aff = re.search(r"[?&]a=(\d+)", r["aw_deep_link"]).group(1)
            cur, now = r["currency"] or "EUR", r["search_price"]
            try:
                was = r["rrp_price"] if r["rrp_price"] and float(r["rrp_price"]) > float(now) else now
            except ValueError:  # fila con comillas rotas en la descripción: columnas desplazadas (2026-11-13)
                continue
            # El darwin traía la marca con la grafía del título ("adidas", "Erima"); el
            # estándar a veces no ("Adidas", "erima").
            brand = r["brand_name"]
            i = r["product_name"].lower().find(brand.lower()) if brand else -1
            # El darwin dejaba vacío el EAN que no pasa el dígito de control (~1.300 filas,
            # códigos internos de 11 dígitos): igual aquí, que el EAN fusiona botas entre tiendas.
            ean = r["ean"]
            ok = ean.isdigit() and len(ean) in (8, 12, 13, 14) and \
                sum(int(x) * (1 + 2 * (k % 2)) for k, x in enumerate(reversed(ean))) % 10 == 0
            # La misma redirección 301 que hace el CDN (catalog/X.jpg -> 1800/X.webp): el darwin
            # traía la URL final. El nombre del archivo (ancla de gear_ids.json) no cambia.
            img = r["merchant_image_url"]
            if img.startswith(BLAZ := "https://cdn.blazimg.com/catalog/"):
                img = "https://cdn.blazimg.com/1800/" + re.sub(r"\.jpg$", ".webp", img[len(BLAZ):])
            w.writerow([
                r["merchant_id"], r["merchant_name"], r["merchant_product_id"], r["product_name"],
                r["description"], link, img,
                f"https://www.awin1.com/cread.php?awinmid={r['merchant_id']}&awinaffid={aff}"
                f"&ued={urllib.parse.quote(link, safe='')}",
                r["merchant_category"], ean if ok else "", r["mpn"],
                r["product_name"][i:i + len(brand)] if i >= 0 else brand,
                "in_stock" if r["in_stock"] == "1" else "out_of_stock",
                f"{was} {cur}", f"{now} {cur}" if was != now else "", "new", r["colour"],
                r["custom_2"].lower(), r["custom_1"], r["parent_product_id"],
                f"FR:::{ship} {cur}" if (ship := r["delivery_cost"] or SHIP.get(r["merchant_id"])) else ""])


def impact_to_google(src, dst):
    """Google Merchant TXT de impact.com (tabulado) -> esquema Google de GOOGLE_COLS."""
    with open(src, newline="", encoding="utf-8-sig") as f, open(dst, "w", newline="", encoding="utf-8-sig") as g:
        w = csv.writer(g)
        w.writerow(GOOGLE_COLS)
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            aff = r["link"]  # ya es el enlace con seguimiento (umbro.onepath.io/c/...)
            link = urllib.parse.parse_qs(urllib.parse.urlparse(aff).query).get("u", [aff])[0].split("?")[0]
            was, now = r["price"], r["sale_price"] or r["price"]
            try:
                charged = float(now.split()[0])
            except (ValueError, IndexError):
                continue
            cur = now.split()[-1]
            w.writerow(["impact", "Umbro UK", r["id"], r["title"], r["description"], link, r["image_link"],
                        aff, r["product_type"], r["gtin"], r["mpn"], r["brand"], "in_stock",
                        was, now, r["condition"] or "new", r["color"], r["gender"],
                        r["size"], r["item_group_id"], f"GB:::{0 if charged >= 60 else 3.99} {cur}"])


def download(name, url):
    dst = os.path.join(FEED_DIR, f"{name}.csv")
    tmp = dst + ".tmp"
    try:
        # Varias URLs separadas por espacio = un feed partido en trozos con la misma cabecera
        # (Sport Is Good FR desde 2026-11: fid 87833/119715/119717, ~950k filas cada uno,
        # sin productos repetidos entre partes). Se pegan en un solo <NOMBRE>.csv.
        head0 = None
        with open(tmp, "w+b") as out:
            for part in url.split():
                req = urllib.request.Request(part, headers={"User-Agent": "Mozilla/5.0"})
                # 3 intentos: las partes de ~1 GB de Sport is Good FR se cortan a veces
                # (IncompleteRead 12-11, DNS 12-07) y un corte dejaba el feed 1 día viejo.
                for intento in range(3):
                    try:
                        with urllib.request.urlopen(req, timeout=900) as r, open(tmp + ".raw", "wb") as f:  # Awin tarda en generar un feed grande
                            shutil.copyfileobj(r, f, 1 << 20)
                        break
                    except (http.client.IncompleteRead, urllib.error.URLError, ConnectionError, TimeoutError):
                        if intento == 2:
                            raise
                        time.sleep(60)
                gz = open(tmp + ".raw", "rb").read(2) == b"\x1f\x8b"
                # gzip.open lee los gzip de varios miembros (Awin los manda así) y
                # lanza EOFError si el archivo viene cortado.
                with (gzip.open(tmp + ".raw") if gz else open(tmp + ".raw", "rb")) as g:
                    h = g.readline()
                    if head0 is None:
                        head0 = h
                        out.write(h)
                    elif h != head0:
                        raise ValueError(f"parte con otra cabecera: {h[:60]!r}")
                    shutil.copyfileobj(g, out, 1 << 20)
                out.seek(-1, 2)
                if out.read(1) != b"\n":  # la parte siguiente no puede pegarse a la última fila
                    out.write(b"\n")
                os.remove(tmp + ".raw")
        head = open(tmp, encoding="utf-8", errors="replace").readline()
        if name in GOOGLE and "aw_product_id" in head:
            to_google(tmp, tmp + ".raw")
            os.replace(tmp + ".raw", tmp)
            head = open(tmp, encoding="utf-8", errors="replace").readline()
        if name in IMPACT and head.startswith("id\t"):
            impact_to_google(tmp, tmp + ".raw")
            os.replace(tmp + ".raw", tmp)
            head = open(tmp, encoding="utf-8", errors="replace").readline()
        if name in ADIDAS_LATAM and "custom_1" in head:
            sys.path.insert(0, HERE)
            from adidas_latam_feed import translate
            translate(tmp, tmp + ".raw")
            os.replace(tmp + ".raw", tmp)
        if name in SUBSIDE and "merchant_category" in head:
            sys.path.insert(0, HERE)
            from subside_feed import translate as subside_translate
            subside_translate(tmp, tmp + ".raw")
            os.replace(tmp + ".raw", tmp)
        n, prev = lines(tmp), (lines(dst) if os.path.exists(dst) else 0)
        if len(re.split(r"[,;]", head)) < 5:
            raise ValueError(f"cabecera rara: {head[:60]!r}")
        # Menos líneas no es menos productos: Sportsafe UK acortó sus descripciones el 2026-12-24
        # (3.504 -> 2.351 líneas, los mismos 2.140 productos) y quedó 4 días sin refrescar.
        # Contar filas es lento en los feeds de ~1 GB: solo cuando las líneas no alcanzan.
        if n < 10 or (prev and n < 0.8 * prev and (a := rows(tmp)) < 0.8 * (b := rows(dst))):
            raise ValueError(f"{n} líneas (el anterior tenía {prev})" + (f"; {a} productos contra {b}" if n >= 10 else ""))
        os.replace(tmp, dst)
        return f"OK {name} {n} líneas"
    except Exception as e:  # noqa: BLE001 -- cualquier fallo deja el archivo anterior
        for p in (tmp, tmp + ".raw"):
            if os.path.exists(p):
                os.remove(p)
        return f"FAIL {name}: {type(e).__name__}: {e} (se conserva el archivo anterior)"


def restore_prodirect():
    """Los feeds de Pro:Direct se generan por cron (semanal/nocturno, ver crontab) y viven
    en /tmp, que es tmpfs: un reinicio los borra y la minería los daba por "no hay feed"
    (2026-10-03 se perdieron 1.104 ofertas de botas). Cada cron deja una copia en
    STATE_DIR con su fecha original (copy2); si falta en FEED_DIR, se restaura. La regla
    de "menos de 24 h" del scan sigue mirando la fecha real, así que no se mina dos veces."""
    state = os.path.expanduser("~/.local/state/fc-feeds")
    for name in os.listdir(state) if os.path.isdir(state) else []:
        dst = os.path.join(FEED_DIR, name)
        if name.startswith("PRODIRECT_") and not os.path.exists(dst):
            shutil.copy2(os.path.join(state, name), dst)
            print(f"RESTORED {name} desde {state}")


def main(only):
    os.makedirs(FEED_DIR, exist_ok=True)
    restore_prodirect()
    todo = {k: v for k, v in feeds().items() if not only or k in only}
    with concurrent.futures.ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda kv: download(*kv), todo.items()))
    for line in sorted(res):
        print(line)
    bad = [r for r in res if r.startswith("FAIL")]
    print(f"=== download_feeds: {len(res) - len(bad)} OK, {len(bad)} FAIL ===")
    # Un FAIL conserva el archivo viejo y nadie se entera (FR: 404 desde el 10-27, visto el
    # 10-28): la fecha del archivo es la señal. daily_scan.sh manda mail si hay líneas STALE.
    for name in sorted(feeds()):
        p = os.path.join(FEED_DIR, f"{name}.csv")
        age = time.time() - os.path.getmtime(p) if os.path.exists(p) else 0
        if age > 48 * 3600:
            print(f"STALE {name} {int(age // 86400)} días")
    # Pro:Direct: camisetas ES/UK por cron DIARIO desde 2026-12-11 (aviso a los 2
    # días); botas por cron semanal del sábado (aviso a los 9). Cloudflare a veces da 429.
    for p in glob.glob(os.path.join(FEED_DIR, "PRODIRECT_*")):
        if p.endswith(".tmp"):
            continue
        age = time.time() - os.path.getmtime(p)
        if age > (9 if "BOOTS" in p else 2) * 86400:
            print(f"STALE {os.path.basename(p)} {int(age // 86400)} días (motivo en scripts/prodirect_*.log)")
    return 0


if __name__ == "__main__":
    sys.exit(main(set(sys.argv[1:])))
