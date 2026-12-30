import re, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from manual_exclusions import is_manually_excluded
from refresh_offers import FREE_FROM

ID_RE = re.compile(r'^    id: "([^"]+)",$', re.M)
TEAM_RE = re.compile(r'^    teamKey: "([a-z0-9]+)",$', re.M)
TYPE_RE = re.compile(r'^    typeKey: "([a-z]+)",$', re.M)

def split_blocks(content):
    """Split the products array into individual '  {...},\n' block strings
    by tracking brace depth, instead of one fragile regex over the whole
    file (which silently failed to match some blocks)."""
    start_marker = "const productsData = [\n"
    start = content.index(start_marker) + len(start_marker)
    end = content.index("\n];", start) + 1
    body = content[start:end]

    blocks = []
    depth = 0
    cur_start = None
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == "{":
            if depth == 0:
                cur_start = i
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0 and cur_start is not None:
                # incluir la coma y salto de línea final "},\n"
                j = i + 1
                while j < len(body) and body[j] in ",\n":
                    j += 1
                blocks.append(body[cur_start:j])
                cur_start = None
        i += 1
    return content[:start], blocks, content[end:]

_SEASON_FIELD = re.compile(r'season: "([^"]+)"')


def _only_same_season(indices, blocks, pick):
    """El unico indice cuya temporada coincide con la del titulo del pick, o
    None si no hay exactamente uno (sin temporada detectable, o varias fichas
    de esa misma temporada -- colorways --, que siguen siendo ambiguas de
    verdad y no se adivinan)."""
    from split_picks import explicit_season
    season = explicit_season(pick.get("title") or "")
    if not season:
        return None
    same = [i for i in indices
            if (m := _SEASON_FIELD.search(blocks[i])) and m.group(1) == season]
    return same[0] if len(same) == 1 else None


def refresh(products_ts_path, picks_json_path, store_name, currency="EUR", dry_run=True, exclude_keys=None, kids=False, age_group=None, insert_only=False):
    content = open(products_ts_path, encoding="utf-8").read()
    picks = json.load(open(picks_json_path, encoding="utf-8"))
    exclude_keys = exclude_keys or set()

    head, blocks, tail = split_blocks(content)

    # A (team, type) key isn't unique to one product id -- color/season/style
    # variant splits (e.g. "bay-goalkeeper-202526" vs "bay-goalkeeper-green-202526")
    # both carry the same teamKey+typeKey. Blindly applying a store's single
    # picked offer to every block matching the key duplicates it across all
    # variants (real bug hit 2026-08-14: 91 offers inserted into 2-5 products
    # apiece). Only ever touch a block unambiguously: a plain replace when
    # exactly one matching block already carries this store, or an insert when
    # exactly one block matches at all. Anything more ambiguous than that is
    # skipped and reported rather than guessed at.
    store_offer_re = re.compile(r'      \{ store: "' + re.escape(store_name) + r'", .*?\},\n')

    def block_key(block):
        team_m = TEAM_RE.search(block)
        type_m = TYPE_RE.search(block)
        if not team_m or not type_m:
            return None
        # Un producto de niños comparte team|type con el adulto, así que
        # cada corrida toca solo uno de los dos mundos: sin kids=True los
        # bloques de niños se saltean (comportamiento de siempre); con
        # kids=True (--kids, picks de kids_picks.json) SOLO se tocan los
        # de niños -- antes sus precios quedaban viejos para siempre
        # (hueco reportado por el scan del 2026-09-20).
        # age_group generaliza el flag kids a cualquier dimension (hoy
        # tambien "women"): cada corrida toca UN mundo y solo uno.
        want = age_group or ("kids" if kids else None)
        b_age = re.search(r'ageGroup: "([a-z]+)"', block)
        if (b_age.group(1) if b_age else None) != want:
            return None
        return f"{team_m.group(1)}|{type_m.group(1)}"

    key_to_indices = {}
    for i, block in enumerate(blocks):
        key = block_key(block)
        if key is None:
            continue
        key_to_indices.setdefault(key, []).append(i)

    inserted = 0
    replaced = 0
    skipped_ambiguous = []
    found_keys = set(key_to_indices.keys())
    target_index = {}  # key -> block index to touch, or None to skip
    from attach_feeds import STORES as CODE_STORES  # aquí: attach_feeds importa este módulo
    from split_picks import explicit_season, seasons_equivalent
    skipped_season = []
    for key, indices in key_to_indices.items():
        if key not in picks or key in exclude_keys:
            continue
        if is_manually_excluded(picks[key].get("link"), picks[key].get("image")):
            continue
        # Entrenamiento y prepartido: cada club saca varias por temporada y el título no
        # dice cuál, así que "la del equipo y tipo" mezclaba colores (68 fichas, 2026-12-30).
        # Las tiendas con código las cuelga attach_feeds.py, por código.
        if key.split("|")[1] in ("training", "prematch") and store_name in CODE_STORES:
            continue
        # Si el título dice la temporada, la oferta solo puede ir a una ficha
        # de ESA temporada. Sin esto, en cuanto salía la camiseta 26/27 el
        # refresco nocturno reescribía la oferta que la tienda tenía en la
        # ficha 25/26 con la camiseta nueva: 61 fichas quedaron mostrando la
        # camiseta del año siguiente (hallado por código de fabricante el
        # 2026-09-30, ej. ajax-home-202526 con "Ajax 2026/27" a 100 EUR). Si
        # no hay ficha de esa temporada, split_picks la manda a crear.
        # Las fichas de niños no tienen temporada real (una por equipo y tipo,
        # siempre "2026", ver gen_kids_teams.py): ahí no se filtra.
        pick_season = None if (age_group or ("kids" if kids else None)) == "kids" else \
            explicit_season(picks[key].get("title") or "")
        if pick_season:
            indices = [i for i in indices
                       if (m := _SEASON_FIELD.search(blocks[i])) and seasons_equivalent(m.group(1), pick_season)]
            if not indices:
                skipped_season.append(key)
                continue
        with_store = [i for i in indices if store_offer_re.search(blocks[i])]
        if len(with_store) == 1:
            target_index[key] = with_store[0]
        elif len(with_store) == 0 and len(indices) == 1:
            target_index[key] = indices[0]
        elif len(with_store) == 0 and (season_hit := _only_same_season(indices, blocks, picks[key])) is not None:
            # Varias fichas del mismo equipo y tipo -- lo normal en septiembre,
            # cuando conviven la 25/26 y la 26/27 -- y antes TODAS se saltaban
            # como ambiguas, para todas las tiendas y todas las noches. Si la
            # temporada que dice el titulo de la oferta deja una sola ficha,
            # es esa. Medido el 2026-09-29 con Pro:Direct: de 153 ofertas, 101
            # quedaban afuera por esto.
            target_index[key] = season_hit
        else:
            target_index[key] = None
            skipped_ambiguous.append((key, [ID_RE.search(blocks[i]).group(1) if ID_RE.search(blocks[i]) else "?" for i in indices]))

    new_blocks = []
    for i, block in enumerate(blocks):
        key = block_key(block)
        if key is None or key not in picks or key in exclude_keys or target_index.get(key) != i:
            new_blocks.append(block)
            continue
        d = picks[key]
        if not (d.get("image") or "").strip():
            # sin foto real la card sale como caja beige vacía (pedido
            # explícito del usuario, 2026-09-22) -- normalmente ya se
            # filtró en split_picks.py, pero refresh.py también se llama
            # directo con picks sin pasar por ahí (ej. kids_picks.json vía
            # --kids en el scan diario), así que se repite acá: no se
            # inserta/reemplaza esta oferta puntual, el resto del bloque
            # (producto + otras ofertas) queda intacto.
            new_blocks.append(block)
            continue
        sizes_ts = ", ".join(f'"{s}"' for s in d["sizes"])
        price = d["price"]
        shipping = d["shipping"]
        if store_name in FREE_FROM and price is not None:  # delivery_cost del feed falso
            shipping = 0.0 if price >= FREE_FROM[store_name][0] else FREE_FROM[store_name][1]
        link = d["link"].replace('"', '\\"')
        image = (d["image"] or "").replace('"', '\\"')
        title_esc = (d.get("title") or "").replace('"', '\\"')
        title_part = f'title: "{title_esc}", ' if title_esc else ""
        offer_line = (
            f'      {{ store: "{store_name}", price: {price}, shipping: {shipping}, '
            f'currency: "{currency}", url: "{link}", {title_part}inStock: true, '
            f'sizes: [{sizes_ts}], imageUrl: "{image}" }},\n'
        )
        if store_offer_re.search(block) and insert_only:
            # --insert-only (scan diario): refresh_offers.py ya refrescó por URL las
            # ofertas existentes; un Replace aquí cambia de variante sin revisión.
            new_blocks.append(block)
            continue
        if store_offer_re.search(block):
            block = store_offer_re.sub(offer_line, block, count=1)
            replaced += 1
        else:
            block = re.sub(r'(    \],\n  \},\n?)$', offer_line + r'\1', block)
            inserted += 1
            print(f"INSERT {ID_RE.search(block).group(1) if ID_RE.search(block) else '?'} <- {store_name} {price} {currency} | {d.get('title')} | {image}")
        new_blocks.append(block)

    missing_product = [k for k in picks if k not in found_keys and k not in exclude_keys]
    print(f"Inserted: {inserted}, Replaced: {replaced}, blocks found: {len(blocks)}, No matching product: {missing_product}")
    if skipped_season:
        print(f"Skipped (no hay ficha de la temporada que dice el título -- va por NEW): {skipped_season}")
    if skipped_ambiguous:
        print(f"Skipped (ambiguous -- multiple products share this team+type, none or several already carry {store_name}):")
        for key, ids in skipped_ambiguous:
            print(f"   {key}: {ids}")

    new_content = head + "".join(new_blocks) + tail
    if not dry_run:
        open(products_ts_path, "w", encoding="utf-8").write(new_content)
    return new_content

if __name__ == "__main__":
    products_path = sys.argv[1]
    picks_path = sys.argv[2]
    store_name = sys.argv[3]
    currency = sys.argv[4] if len(sys.argv) > 4 else "EUR"
    exclude = set(sys.argv[5].split(",")) if len(sys.argv) > 5 and sys.argv[5] else set()
    dry_run = "--apply" not in sys.argv
    refresh(products_path, picks_path, store_name, currency, dry_run, exclude, kids="--kids" in sys.argv,
            age_group=("women" if "--women" in sys.argv else None), insert_only="--insert-only" in sys.argv)
