#!/usr/bin/env python3
"""Tallas con stock, precio y público de Futbol Factory (TradeTracker 32066) -> ~/fc-data/feeds/FUTBOLFACTORY_STOCK.json

Por qué (2026-12-29): su feed (FUTBOLFACTORY.csv) no trae tallas ni agotados, así que solo usábamos 78
ofertas con un "S-XXL" fijo. La tienda publica un servicio para asistentes (/.well-known/ai-catalog.json ->
api.futbolfactory.es/api/es/mcp, sin cuenta, solo lectura) que da cada talla con su estado. La web en sí
devuelve 403 a los robots: no se toca.

Límite de la tienda: 60 consultas/minuto (x-ratelimit-limit). Se va a ~50 y se corta al tercer rechazo.
Cada corrida mira primero lo nunca visto y luego lo más viejo; con --max 1900 (~40 min) todo se
renueva en dos noches. Lo que consumen: load() descarta lo de hace más de MAX_DAYS días.

Uso: python3 scripts/catalog-mining/futbolfactory_feed.py [--max N] [--test]
"""
import csv, datetime, json, os, re, sys, threading, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

FEEDS = os.path.expanduser("~/fc-data/feeds")
FEED = os.path.join(FEEDS, "FUTBOLFACTORY.csv")
OUT = os.path.join(FEEDS, "FUTBOLFACTORY_STOCK.json")
URL = "https://api.futbolfactory.es/api/es/mcp"
MAX_DAYS = 4
PACE = 1.2  # segundos entre consultas: 50 por minuto
# Calle, regalos y ropa interior: no son de ninguna sección.
SKIP_CATS = {"Zapatillas", "Gorras", "Gorros", "Calzoncillos", "Bañadores", "Vestidos", "Faldas", "Camisas", "Jerseys", "Tazas",
             "Llaveros", "Monederos y carteras", "Riñoneras", "Bandoleras", "Bolsos", "Toallas", "Trofeos", "Tarjeta Regalo", "Mascarillas",
             "Chanclas y sandalias", "Cuidado del material", "Botiquines", "Muñequeras", "Cintas de pelo", "Bufandas y bragas", "Guantes",
             "Botellas, bidones y cantimploras"}


def sku_of(row):
    m = re.search(r"-(\d+)/?$", row.get("productURL") or "")
    return m[1] if m else None


def is_kids(row):
    return bool(re.search(r"-(nino|nina|bebe|junior)-", row.get("productURL") or ""))


def rows():
    """Filas del feed que valen: una por código y público. Las camisetas con dorsal comparten el código
    con la lisa y alargan su título ("... 2026/2027 Lookman"): se queda la de título más corto."""
    best = {}
    with open(FEED, newline="", encoding="utf-8-sig", errors="replace") as f:
        for r in csv.DictReader(f, delimiter=";"):
            sku = sku_of(r)
            if not sku or r.get("categories") in SKIP_CATS or not (r.get("MPN") or "").strip():
                continue
            k = (re.sub(r"[^A-Z0-9]", "", r["MPN"].upper()), is_kids(r))
            if k not in best or len(r["name"]) < len(best[k]["name"]):
                best[k] = dict(r, sku=sku)
    return list(best.values())


def load(today=None):
    """{sku: {price, old, gender, sizes: [[talla, equivalencias, plazo]]}} visto hace <= MAX_DAYS días."""
    try:
        d = json.load(open(OUT, encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    today = today or datetime.date.today()
    return {k: v for k, v in d.items() if (today - datetime.date.fromisoformat(v["seen"])).days <= MAX_DAYS}


def price_of(row):
    """price viene en 0.00 cuando no hay rebaja: el precio está en fromPrice."""
    return float(row.get("price") or 0) or float(row.get("fromPrice") or 0)


def shipping(price):
    """España peninsular a domicilio: 4,50, gratis desde 60 (ayuda de la tienda "opciones-costes", 2026-12-29)."""
    return 0 if price >= 60 else 4.5


def ages(eq):
    """'EDAD 6-7A · US XS' -> '6-7'; 'EDAD 8A' -> '7-8' (escala de tallas de niño del catálogo); '' si es de adulto."""
    m = re.search(r"EDAD (\d+)(?:-(\d+))?A", eq)
    return "" if not m else f"{int(m[1])}-{int(m[2])}" if m[2] else f"{int(m[1]) - 1}-{int(m[1])}"


def adult_sizes(snap):
    """[(talla, equivalencias)] sin las de niño: las suyas también se llaman XS-XL, las delata la edad."""
    return [(s, eq) for s, eq, _ in snap["sizes"] if not ages(eq) and not re.search(r"\bcm\b", s)]


class Mcp:
    def __init__(self):
        self.sid, self.n = None, 0
        self.call("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "price-check", "version": "1.0"}})

    def call(self, method, params):
        self.n += 1
        h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
             "User-Agent": "price-check/1.0", "MCP-Protocol-Version": "2025-06-18", **({"Mcp-Session-Id": self.sid} if self.sid else {})}
        body = json.dumps({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params}).encode()
        with urllib.request.urlopen(urllib.request.Request(URL, body, h), timeout=30) as r:
            self.sid = r.headers.get("mcp-session-id") or self.sid
            raw = r.read().decode()
        return json.loads(raw if raw.startswith("{") else raw.split("data: ", 1)[1])

    def product(self, sku):
        res = self.call("tools/call", {"name": "get_product", "arguments": {"sku": int(sku)}}).get("result") or {}
        out = res.get("structuredContent") or {}
        if out.get("product"):
            return out["product"]
        if out.get("error") == "product_not_found":
            return None
        raise ValueError(f"respuesta rara: {json.dumps(res)[:200]}")  # un fallo nunca se lee como "agotado"


def slim(p, today):
    # Preventa: hoy no se recibe, esa talla no cuenta (misma regla que Futbol Emotion). El pedido a
    # fabricante (7-10 días) sí se compra ya; el plazo queda guardado en el tercer campo.
    return {"seen": today, "price": p["price"], "old": p.get("originalPrice"), "gender": p.get("gender"),
            "sizes": [[s["size"], s.get("equivalences") or "", s.get("delivery") or ""] for s in p.get("sizes") or []
                      if s.get("status") in ("disponible", "últimas unidades") and not re.search(r"preventa|lanzamiento", s.get("delivery") or "", re.I)]}


def main(limit):
    today = datetime.date.today().isoformat()
    try:
        data = json.load(open(OUT, encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    todo = rows()
    alive = {r["sku"] for r in todo}
    data = {k: v for k, v in data.items() if k in alive}
    todo = sorted((r["sku"] for r in todo if data.get(r["sku"], {}).get("seen") != today), key=lambda s: data.get(s, {}).get("seen", ""))[:limit]
    print(f"futbolfactory_feed: {len(alive)} productos, {len(todo)} por mirar", flush=True)

    def save():
        json.dump(data, open(OUT + ".tmp", "w", encoding="utf-8"), ensure_ascii=False)
        os.replace(OUT + ".tmp", OUT)

    # Tres a la vez porque cada respuesta tarda ~2 s; el ritmo lo marca PACE, no los hilos.
    local, lock, state = threading.local(), threading.Lock(), {"next": 0.0, "fails": 0, "gone": 0, "done": 0}

    def one(sku):
        with lock:
            if state["fails"] >= 3:
                return
            wait = max(0, state["next"] - time.time())
            state["next"] = max(state["next"], time.time()) + PACE
        time.sleep(wait)
        try:
            if not hasattr(local, "mcp"):
                local.mcp = Mcp()
            p = local.mcp.product(sku)
        except (urllib.error.URLError, OSError, ValueError, KeyError) as e:
            with lock:
                state["fails"] += 1
                state["next"] = time.time() + 60
                print(f"  {sku}: {e}" + (" -- tres fallos seguidos: se corta aquí" if state["fails"] == 3 else ""), flush=True)
            return
        with lock:
            state["fails"] = 0
            data[sku] = slim(p, today) if p else {"seen": today, "price": 0, "old": None, "gender": None, "sizes": []}
            state["gone"] += not p  # la tienda dice que ya no existe: sin tallas
            state["done"] += 1
            if state["done"] % 100 == 0:
                save()
                print(f"  {state['done']}/{len(todo)}", flush=True)

    with ThreadPoolExecutor(3) as ex:
        list(ex.map(one, todo))
    save()
    print(f"futbolfactory_feed: {len(data)} guardados, {sum(1 for v in data.values() if v['sizes'])} con stock, {state['gone']} ya no existen")


def _test():
    r = {"productURL": "https://tc.tradetracker.net/?c=1&u=https%3A%2F%2Fwww.futbolfactory.es%2Fcomprar-x-nino-joma-verde-258076"}
    assert sku_of(r) == "258076" and is_kids(r)
    p = {"price": 9.95, "sizes": [{"size": "M", "status": "agotada"}, {"size": "8 US", "status": "disponible", "equivalences": "EU 41 · UK 7"},
                                     {"size": "L", "status": "disponible", "delivery": "preventa, envío el 3 de febrero"}]}
    assert slim(p, "2026-12-29")["sizes"] == [["8 US", "EU 41 · UK 7", ""]]
    assert ages("EDAD 6-7A · US XS") == "6-7" and ages("EDAD 8A") == "7-8" and ages("US 34") == ""
    assert adult_sizes({"sizes": [["M", "EDAD 10-11A", ""], ["128 cm", "", ""], ["M", "US 38", ""]]}) == [("M", "US 38")]
    assert price_of({"price": "0.00", "fromPrice": "139.95"}) == 139.95 and shipping(59.95) == 4.5 and shipping(60) == 0
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        _test()
    else:
        main(int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 10 ** 6)
