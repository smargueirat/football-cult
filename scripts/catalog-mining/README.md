# Catalog mining scripts

Read-only extraction tooling used to find and add real jerseys from every
approved Awin feed into `src/data/products.ts`. The set of approved
stores is not fixed — it's whatever has an `AWIN_FEED_URL_*` entry in
`.env.local` at the time. **Always enumerate that list fresh (`grep
'^AWIN_FEED_URL_' .env.local`) rather than hardcoding a store list**,
so a newly-approved connection is picked up automatically the next time
this runs. As of the last full mining pass it had 11 entries:
PlanetFoot, FansJerseyHub, ComoFC, DeporteOutlet, Foot-Store ES/FR,
Sport is Good ES/FR, adidas ES/PT, BSTN IT — plus **Mystery Shirt Club**
(Shopify, not Awin) and **eBay** (Partner Network, not Awin either), both
onboarded without an `AWIN_FEED_URL_*` entry (see below).

## Futbol Emotion camisetas (TradeTracker, 2026-10-09)

`mine_futbolemotion_jerseys.py --apply`, en `scripts/daily_refresh.sh` (sin
LLM). Antes nunca se minaban: no es un `AWIN_FEED_URL_*`, el scan lo daba por
"solo botas" y sus títulos no dicen "camiseta" (falla `JERSEY_RE`). Clasifica
cada colorway (equipo, equipación, temporada escrita y vigente, niño/mujer) con
los mismos patrones de `extract.py`, descarta sin mangas, ediciones especiales,
colaboraciones "x ..." y camisetas con jugador; la versión jugador y la manga
larga van a la misma ficha (la web las separa por título). Destino: misma
referencia de fabricante (`offerMpns.json`) o la única ficha del mismo equipo,
equipación, temporada y público; si ya tiene una oferta de Futbol Emotion de esa
variante o hay varias candidatas, no adivina ("dudosa" en el resumen). Si no
hay ficha, la crea. También sincroniza la unión `TeamKey` de products.ts con
`teamNames` de productMeta.ts (un club nuevo en el código no rompe tsc).

## Huecos de catálogo (2026-10-18)

Script para regenerar los datos en `main`: `bash scripts/fixes/huecos_catalogo.sh`
(cifras antes/después con `scripts/fixes/huecos_cifras.mts`).

- **Futbol Emotion, colorways que no entraban.** `mine_futbolemotion_jerseys.py`
  marcaba "dudosa" (134 casos) todo lo que ya tenía una oferta FE de la misma
  variante jugador/manga. Casi todos eran OTRO producto: la Pre-Match Away junto a
  la Home, el Training de otro color, el portero 2ª/3ª, la versión Niño/Mujer con
  otro código. Ahora, en este orden: (1) mismo código de fabricante que una oferta
  de la ficha (`offerMpns.json`, o escrito en su URL/título) -> la misma ficha; si
  la ficha ya tiene ese código de FE, se omite; (2) mismo rasgo del título (`LABEL_RE`:
  home/away/third, técnico, jugador, winter, UCL...) + misma marca + mismo color
  del feed (o el color en inglés en el id de la ficha, `bayern-prematch-black-...`)
  -> oferta de esa ficha (Niño/Juvenil, "2 estrellas", otro código de la misma
  prenda); (3) si no -> **ficha nueva por colorway** (`x-prematch-away-202627`,
  `x-training-azul-202526-kids`; las de varias candidatas sin FE tampoco se
  adivinan). Medido el 18-10: 134 dudosas -> 39 ofertas a fichas existentes,
  93 fichas nuevas, 1 repetida. Además: "Kappa Genova" -> genoa, "adidas Los
  Angeles" -> lafc, "adidas Rc Strasbourg" (el prefijo `rc` bloqueaba).
- **Clubes sin ficha de temporada actual.** Ligue 1: Lorient, Brest; Ligue 2:
  Guingamp, Reims, Bastia, Versailles; LaLiga: Elche, Rayo; Serie A: Lecce; Serie B:
  Bari, Brescia, Perugia; Bundesliga: Friburgo, Heidenheim; 2. Bundesliga: Kiel,
  Ingolstadt, 1860, Aalen, Bielefeld; EFL: Huddersfield, Preston, Swansea. Barrido de
  todos los feeds de `/tmp/feeds` (línea entera, no solo título): **ninguno trae una
  camiseta 2025/26 o 2026/27 de ellos** (Lorient: 0 filas en cualquier feed;
  Guingamp/Versailles/Brescia solo 2024/25; Bastia/Bielefeld solo retro;
  "Brest" es balonmano). Lorient ya está en `teamMeta` (ligue-1). Si aparece, entra
  sola por la minería; la fuente que queda es eBay (`ebay_mine_cycle.py`).
- **Temporada de un solo año en ligas de temporada partida**
  (`fix_single_year_seasons.py --apply`): como `cremonese-home-2025` ->
  `cremonese-home-202526`. La temporada la dicen los títulos (o el slug de la URL);
  un año suelto no cuenta. Misma temporada en todas -> la ficha pasa a T; mezcla ->
  cada oferta a la ficha de su temporada (`alaves-home-2026` -> `-202526` con FE y
  ForumSport, y `-202627` con el anuncio de eBay); sin evidencia -> no se toca (36
  fichas: Clermont, Fiorentina, Werder..., quedan listadas en la salida). Id viejo =
  alias en `productAliases.ts` (y aplana cadenas: `cremonese-retro-199596-home`
  apuntaba a un alias), y las claves de `productFirstSeen.json` /
  `productDominantColors.json` siguen al id nuevo para que no salgan como novedad.
  Medido: 93 -> 36 fichas de año suelto no retro.
- **Football TicketNet DE (aid 109000), por qué no se descargaba.** No es un fallo:
  `download_feeds.py` lo salta a propósito (`SKIP`) y `mine_tickets.py` no lo lee desde
  el 09-10, porque el anunciante se llama "CLOSED 01.09.2026". Medido hoy: el feed
  sigue vivo (HTTP 200, 2.683 filas EUR, importado hoy), el enlace de seguimiento
  redirige y pone la cookie `aw109000`; lo que NO consta es que pague comisión
  (hay que mirarlo en el panel de Awin). Con `TICKETNET_DE=1` se descarga y se
  mina (prueba: 2.355 ofertas EUR sobre 2.362 eventos, +1 evento). Activar solo si
  el panel confirma comisión.
- **Rakuten Umbro (MID 41001).** Medido hoy desde esta PC (el FTP SÍ funciona aquí;
  el bloqueo de `project_rakuten_ftp_egress_blocked` era del sandbox en la nube): el
  listado raíz de `aftp.linksynergy.com` sigue con los mismos 5 MID (54196/7/8,
  54200, 54213) y `41001_4733330_mp.{txt,xml}.gz` da 550 (no existe). Hay dos
  carpetas, `GLOBAL` y `ADDITIONAL`, que nuestro usuario no puede abrir (550/"access
  denied"); Umbro es un anunciante global, así que lo más probable es que su feed esté
  en `GLOBAL`. No hay camino HTTPS sin credenciales (la Product Search API pide un
  token del panel y el panel pide login). **Pendiente del dueño:** pedir a Rakuten
  Support que habiliten `GLOBAL`/`ADDITIONAL` para el canal 4733330, o que confirmen
  si Umbro 41001 tiene feed de productos; la página "Noticias de productos" del panel
  dice qué feeds tenemos suscritos. Además, los 5 archivos BR de `/tmp/feeds/rakuten`
  son del 08-10: solo los baja la sesión de Claude del scan.
- **Pro:Direct (crons semanales).** Los logs (`scripts/prodirect_*.log`) no tienen un
  solo error ni 429 en las tres últimas semanas; los archivos "que no existen" tenían
  dos causas: (1) `/tmp` es tmpfs y un reinicio los borra (pasó el 03-10: faltó el
  JSON de botas y se perdieron 1.104 ofertas), (2) la regla "menos de 24 h" del scan
  salta el CSV de camisetas de lunes a sábado (por diseño: es semanal). Arreglado: los
  dos scripts dejan copia en `~/.local/state/fc-feeds/` y `download_feeds.py` la
  restaura si falta en `/tmp/feeds` (conserva la fecha); `prodirect_es_feed.py` ya
  escribe a `.tmp` y publica con `os.replace`, respeta `Retry-After` en 429/5xx y no
  pisa el archivo de la semana pasada si >25 % de los productos no responde. No se
  cambió el crontab.

## eBay (Partner Network + Browse API — not Awin)

Approved separately from Awin: eBay Partner Network (EPN, for affiliate
commission/tracking — free to join, gives a numeric Campaign ID) plus a
separate eBay Developer Program registration (also free) for API access
(Browse API). Credentials live in `.env.local`/Vercel as
`EBAY_CLIENT_ID`, `EBAY_CLIENT_SECRET`, `EBAY_CAMPAIGN_ID`. The OAuth
flow used (`client_credentials` grant, app-level token) is server-to-
server with our own issued API keys — not a user login, same read-only
posture as everything else here.

**Listing identity and dead listings (2026-10-09).** One eBay listing =
one `/itm/<id>`, whatever the site (`eBay`, `eBay ES`, `eBay IT`, `eBay GB`
copies) or tracking params (`_skw=`, `hash=`, `amdata=`).
`dedupe_same_url.py` keeps one row per id per ficha (ES > IT > GB > US: the
European copy's price includes VAT, the US one doesn't; the European row keeps
its own static shipping) and one ficha per id.
`ebay_check_stale.py` checks every live id across all four sites in a
rotation (`last_id` in `ebay_stale_check_state.json`), budgeted from the
real remaining `buy.browse` quota (Analytics `rate_limit` API, 5000/day,
resets 07:00 UTC, shared with mining, `ebay_gb_retro.py` and
`/api/ebay-shipping`). Dead = `getItem` 404 errorId 11001 (global: same
answer under every marketplace header) or `OUT_OF_STOCK`, and it flips
every copy of that id. Both run from the bash part of `daily_scan.sh`,
after the Claude session, not inside it. Bulk `getItems` (20 ids/call)
answers 403 for our app: Limited Release, not available.

Unlike every Awin store (one bulk feed to filter), eBay has **no bulk
feed** — `ebay_mine.py` runs one Browse API search per (team, type),
picks the cheapest result that survives filtering, then makes one more
"get item" call just for that single winner to read its real size list
(search results don't include sizes). Has resume support (re-run with
the same `out_path` and it skips teams already in that file) since a
full 208-team run is ~600+ API calls and can hit a transient network
timeout partway through — don't lose partial progress on a crash.

```bash
cd scripts/catalog-mining
python3 ebay_mine.py all /tmp/ebay_picks.json      # or a text file, one TeamKey per line, instead of "all"
python3 split_picks.py /tmp/ebay_picks.json         # same new/add/season-conflict split as Awin stores
python3 gen_new_teams.py /tmp/ebay_picks_NEW.json eBay USD /tmp/ebay_new_blocks.ts
# ...then the same insert-blocks + refresh.py --apply steps as any other store (see below)
```

**False-positive classes found and fixed while building this**:
- eBay is dominated by used/second-hand listings — filtered at the API
  level via `filter=conditionIds:{1000|1500|1750}` (New / New with tags
  / New without tags), not by trusting title wording.
- SEO spam: a **$11.75 "Chelsea Home Jersey Sleeve Sponsor Patch Print"**
  turned out to be just a sponsor logo decal, not a garment — "jersey"
  in the title was enough to pass `JERSEY_RE` alone. Fixed with a
  `MIN_JERSEY_PRICE` floor ($15) plus an `ACCESSORY_RE` check for
  patch/decal/sticker/badge wording.
- The opposite problem: a **$699.99 Sevilla listing** became "the"
  price with no cheaper alternative found, which is useless for a
  price-comparison site even though the listing itself was genuine.
  Fixed with a `MAX_JERSEY_PRICE` ceiling ($500 — authentic/player-issue
  tier jerseys legitimately run $150-400, so this only catches real
  outliers).
- `"youth"` wasn't in `EXCLUDE_RE`'s kids-signal list (only
  `kids?|junior|niñ|bambin[oa]|...` etc.) — a **Man City "Youth" jersey**
  was being picked as the cheapest "home" candidate. Added.
- **Country/club name collision**: searching for national team "Ukraine"
  matched a listing for club **Shakhtar Donetsk** that merely mentioned
  "Ukraine" in its marketing title — a different entity entirely, not
  the national team. No general regex fix applied (too narrow/risky to
  generalize); dropped by hand. Watch for this class specifically when
  reviewing eBay picks for any national team whose search terms overlap
  with a well-known club's marketing copy.
- `split_picks.py`'s `detect_season()` can misread a kids age-range
  ("13-14 YEARS") or a no-separator "2025 2026" year pair as the wrong
  season — same class of bug as the retro pipeline's Como-1907/kids-age
  fixes below, not yet ported into `split_picks.py`/`gen_new_teams.py`.
  Produces false `season_conflict` skips (harmless — same
  skip-rather-than-guess default) rather than bad data, so left as a
  known gap rather than blocking on it.

### Full eBay pass (`ebay_mine_full.py`) — every type, kids, and retro

`ebay_mine.py` (above) only ever covers current-season home/away/third
for adults. `ebay_mine_full.py` covers everything else eBay actually has
in New condition: goalkeeper and training (already recognized by
`TYPE_PATTERNS`, just never queried before), a kids pass, and a retro
pass that keeps **every** distinct historic season found per (team,
type) — same "don't collapse to one" philosophy as the retro pipeline
below, not just the cheapest overall.

```bash
cd scripts/catalog-mining
python3 ebay_mine_full.py all /tmp/ebay_full      # writes current_picks.json, kids_picks.json, retro_picks.json
# current_picks.json -> the normal split_picks.py -> gen_new_teams.py -> refresh.py flow
# kids_picks.json    -> gen_kids_teams.py (gen_new_teams.py has no ageGroup support; id is
#                        "{team}-{type}-kids", no season suffix, season field hardcoded "2026")
# retro_picks.json   -> wrap each entry as {key: [offer]} with a "store": "eBay" field added,
#                        then retro_gen.py (its input shape is normally multi-store, eBay is single-store)
```

Full team-list run is ~4600+ API calls (6 current types + 3 kids types +
3 retro types per team) — this reliably eats the Browse API's whole daily
quota in one run (near-total 429s confirmed 2026-08-14 and 2026-08-20, see
"Batched eBay mining" below). **Don't invoke `ebay_mine_full.py all` directly
for the daily pass anymore** — use `ebay_mine_cycle.py`, which calls the
same `mine_current`/`mine_kids`/`mine_retro` functions from this module but
spreads the 385 teams across several days instead of blowing the quota on
one run. `ebay_mine_full.py all` is still fine for a deliberate one-off full
re-mine (e.g. after a query-logic bug fix, like the "Second full eBay
re-mine" below) where you're prepared for it to take multiple sessions/days
to actually finish due to rate-limiting. Same resume support either way
(per output file, keyed by team).

**Bugs found and fixed while building this** (both live in the shared
`extract.py`, so they also benefit the Awin pipeline):
- **Query text was suppressing real results.** Baking `"2025 2026"` into
  the current-pass query (or `"retro vintage"` into the retro pass) makes
  eBay's relevance ranking treat those words as near-required — a
  genuinely current listing titled `"...2024-25..."` (different season
  notation) or a genuinely old listing with no "retro"/"vintage" wording
  at all (just an old listing being resold as-is) silently drops out of
  the results entirely, not just out of the winning pick. Confirmed by
  hand: searching `"Heidenheim soccer jersey"` (no bias words) surfaced
  real 2013/14 and 2017/18 shirts that `"Heidenheim ... retro vintage"`
  never found. Fixed by dropping season/retro words from the query text
  — `SEASON_OK_RE` / `parse_retro_season()` already do the real
  classification on the results, so the query itself should stay broad.
  The kids pass keeps `"kids youth"` in its query on purpose: unlike a
  season year (which has many equally-common formats), "kids"/"youth" is
  a near-universal, low-variance word sellers actually use, so biasing
  toward it trades away much less recall than season/retro wording did.
- `KIDS_SIGNAL_RE`'s bare `"N-N"` age-range fallback (no units word) also
  matches a season suffix — a title ending in `"... 26-27"` (2026-27
  season) was misread as ages 26-27 and mislabeled two adult jerseys
  (Bosnia, Uzbekistan) as kids products. Fixed by restricting that
  no-units fallback to plausible kid ages (0-17); a units word (ans/
  years/años) still allows any digit count, same as before.
- **Brand-name/country-name collision**: Jordan (the country)'s
  `TEAM_PATTERNS` regex includes the bare word "jordan" — which also
  matches Nike's "Jordan"/"Air Jordan" sub-brand, heavily used in PSG's
  marketing copy (PSG's kits are a real Jordan Brand collaboration). A
  "jordania" retro search came back ~80% PSG stadium/away/third shirts
  ("Nike Jordan Paris Saint-Germain 2021/22...") with only a handful of
  shirts that actually said "JORDAN NATIONAL TEAM FOOTBALL". A
  goalkeeper current-pick had the same root cause from a different
  angle: "JORDAN BRAZIL GOALKEEPER..." — Brazil's goalkeeper is named
  Jordan, so this was a *player name*, not the country, on someone
  else's national team shirt. No general regex fix applied (same call as
  the standing Ukraine/Shakhtar collision below — too narrow/risky to
  generalize past "the word happens to be a common name/brand too");
  dropped by hand, keeping only listings that explicitly said "national
  team". Watch for this whenever a country key is also a common first
  name, brand, or word (Jordan, India below, and probably others not hit
  yet — Georgia/the US state, Chad, Niger, Turkey/the bird are the
  obvious next candidates to watch).
- **National-team key matching domestic clubs**: "india" and "zambia"'s
  retro/current picks included real jerseys from real teams that are NOT
  the national team — Kerala Blasters, Real Kashmir, NorthEast United
  (Indian Super League clubs) and Nkana FC (Zambian club, confirmed by
  photo: Betway sponsor, club crest, not the copper/green national kit).
  These countries don't have any of their domestic clubs in our catalog
  as separate TeamKeys, so there was nothing for these picks to
  correctly attach to — dropped by hand rather than mislabeling them as
  the national team. If any of these clubs are worth adding as their own
  TeamKey later, that's the right fix; until then, this is a recurring
  false-positive class specifically for country keys whose domestic
  leagues are otherwise unrepresented in the catalog.
- **`split_picks.py`'s season-conflict check was too strict — fixed, not
  just documented as a known gap this time.** Running the full 208-team
  pass, ~118 of ~373 current-season picks got skipped as
  `season_conflict` even though most were the SAME season written
  differently (our own `"2026"` bare-year convention for a national
  team's World Cup kit vs. a listing titled `"2025/26"` — same season).
  Fixed with `season_end_year()`/`seasons_equivalent()`: canonicalize to
  the season's ending year (`"2026"` → 2026, `"2025/26"` → 2026,
  `"2026/27"` → 2027) and compare that instead of the raw string — a
  real next-season conflict (2026 vs 2027) still correctly skips.
  Rescued ~60 legitimate offers. Also fixed two root causes in
  `detect_season()` itself while in there: it had no pattern at all for
  full `"YYYY/YYYY"`-style seasons (`"2025/2026"`, all 4 digits both
  sides) — fell through to grabbing just the bare first year instead;
  and its generic 2-digit `"NN-NN"` pattern (meant for `"25-26"`) had no
  lower bound, so a kids age-suffix like `"...13-14 YEARS"` on an
  **Italy** listing whose real season (`"2026 - 2027"`) was sitting
  right there in the same title got misread as season `"2013/14"`
  instead. Now strips a trailing age suffix first (same
  `TITLE_KIDS_AGE_SUFFIX_RE` the retro pipeline already used for this)
  and requires the 2-digit pair's first number to be a plausible
  season-start year (24-30), not just any two consecutive digits.
- **Retro picks can collide with a product `retro_gen.py` already
  created from an Awin store** (same team+type+season, different
  source) — `retro_gen.py` has no dedup check of its own, so blindly
  running it on eBay's retro picks without checking first would produce
  a duplicate `id`. Check existing retro product ids first (by parsing
  `products.ts` for `typeKey: "retro"` blocks) and route collisions
  through a normal "merge this store's offer into the existing block"
  path instead of `retro_gen.py`, which should only ever see genuinely
  new team+type+season combos.
- **Kids products don't get their offers refreshed.** `refresh.py`
  explicitly skips `ageGroup: "kids"` blocks (by design, since it has no
  concept of age group at all) — so if a kids product already exists
  from an earlier mining pass, a new eBay kids pick for that exact
  team+type is silently dropped rather than added as a second offer or
  used to refresh the price. `gen_kids_teams.py` only ever creates
  genuinely new kids products. Known gap, not fixed yet — a
  `refresh_kids.py` analogous to `refresh.py` (keyed by `id` ==
  `"{team}-{type}-kids"` instead of team+type) would be the right fix
  if this starts mattering (kids prices going stale).
- **Two much bigger bugs, found by asking "why does Boca Juniors have
  zero eBay picks across every category despite being one of the most
  commercially popular clubs in the catalog's own stated focus
  (Argentina)":**
  - `EXCLUDE_RE`/`RETRO_EXCLUDE_RE` had a bare `junior` (for excluding
    kids sizing) with **no word boundary** — it matched as a *substring*
    of "Juniors", so literally every "Boca **Juniors**" listing got
    excluded, current AND retro, this whole project's history (Awin
    included, not just eBay — only 3 hand-seeded Boca products existed
    before this fix, all from the original MVP seed data). Fixed to
    `\bjunior\b` in both files. Checked every other team's real name
    against `EXCLUDE_RE` for the same self-collision class after fixing
    this one — none currently hit it, but re-check this whenever a new
    team gets added whose name might contain "kids"/"baby"/"mini"/
    "short"/"fan"/etc. as a substring.
  - `ebay_mine_full.py`'s `SEASON_OK_RE` (current-season filter) only
    matched a full 4-digit-prefixed season (`"2025/26"`) or a bare
    `"2026"` — but the large majority of real eBay titles use the short
    2-digit form (`"25/26"`, see literally every real Boca/Valencia
    result: `"Adidas Boca Juniors 25/26 Home..."`), so almost every
    current-season listing using that extremely common notation was
    silently rejected regardless of the junior bug. Replaced with
    `is_current_season()`, which reuses `split_picks.py`'s
    `detect_season()`/`season_end_year()` (already handles every width)
    instead of a second, narrower hand-rolled regex — but guards against
    `detect_season()`'s "assume 2025/26" default (fine for comparing
    against an already-vetted catalog entry, not fine for deciding
    whether to trust a brand-new eBay listing sight unseen): a title with
    no season indicator at all must not silently pass as current.
  - Between the two, this is likely the single highest-impact fix in
    this pipeline's history — it wasn't just Boca, it was **every**
    current-season pick across **every** team that happened to use
    2-digit season notation, silently discarded before ever reaching the
    price/photo filters. Re-ran the full team list after fixing both;
    if a "why does team X have suspiciously little/no coverage" question
    ever comes up again, check these two classes first.

### Multi-marketplace eBay: EBAY_IT / EBAY_ES (added 2026-09-22)

eBay's Browse API app credentials (`EBAY_CLIENT_ID`/`EBAY_CLIENT_SECRET`/
`EBAY_CAMPAIGN_ID`, same ones already in `.env.local`) work unchanged
across any of eBay's ~20 site marketplaces — only the
`X-EBAY-C-MARKETPLACE-ID` header changes which site answers a search.
Parametrized instead of duplicated: `EbayClient` now takes a
`marketplace_id` constructor arg (defaults to `"EBAY_US"`, so every
existing call site is unaffected) and a `MARKETPLACE_CURRENCY` dict
(`EBAY_US → USD`, `EBAY_IT → EUR`, `EBAY_ES → EUR`) supplies the
currency fallback used only when eBay's own price payload is missing a
currency code — confirmed live that real IT/ES search results already
carry `"currency": "EUR"` themselves, so this fallback rarely matters in
practice. Same team/type extraction (`extract.py`), same exclusion
filters, same price floor/ceiling, same manual-exclusions blocklist
(matched by a bare `/itm/<id>` substring — **this used to say
`ebay.com/itm/<id>` and that was WRONG, see the 2026-10-02 entry: the
item id is global but the domain is not, so every entry carrying
`ebay.com` was silently dead on eBay IT and eBay ES**) — nothing
marketplace-specific needed touching any of those.

`ebay_mine_cycle.py` takes `marketplace_id` as an optional 3rd
positional arg and keeps its own cycle-state file per marketplace
(`ebay_full_cycle_state.json` for EBAY_US, `ebay_full_cycle_state_IT.json`
/ `ebay_full_cycle_state_ES.json` for the others) — these are three
fully independent daily batches against the same ~385-team list, not one
merged cycle, and each needs its own `<out_dir>` too:

```bash
cd scripts/catalog-mining
python3 -u ebay_mine_cycle.py /tmp/ebay_it 60 EBAY_IT
python3 -u ebay_mine_cycle.py /tmp/ebay_es 60 EBAY_ES
```

Downstream, use a distinct `store_name` per marketplace so offers stay
traceable to their source (same pattern as this site's per-country
Amazon affiliate tags) — `"eBay IT"` / `"eBay ES"` instead of `"eBay"`,
currency `EUR` instead of `USD` — through the exact same
`gen_new_teams.py` / `refresh.py --kids` / `retro_gen.py` steps described
above for EBAY_US.

**Known gap, left as-is on purpose**: `src/app/api/ebay-shipping/route.ts`
and the hooks that call it (`useLiveOfferTotal`, `useLiveOfferCosts`,
`useBestOfferForCountry`) only activate for `offer.store === "eBay"`
exactly (a strict-equality check, not a prefix match), so "eBay IT"/
"eBay ES" offers don't get eBay US's live per-buyer-country shipping
re-check — they behave like every other static-shipping store instead
(catalog shipping figure used as-is). Reasonable simplification since
that feature exists for eBay US's worldwide-buyer shipping variance,
which is a much bigger spread than EU-to-EU shipping — but worth
knowing if it ever needs revisiting (would mean switching those checks
to something like `offer.store.startsWith("eBay")`).

Smoke-tested against both marketplaces before the first real batch:
`EbayClient("EBAY_IT").search(...)` and `EbayClient("EBAY_ES").search(...)`
both return real, differently-priced EUR listings (not just EBAY_US
results relabeled) — confirmed by title/price sampling, not assumed from
the API docs alone.

### Second full eBay re-mine (2026-08-10) — more name-collision classes, and a rate-limit gap

Re-ran `ebay_mine_full.py` end to end (this was a re-mine, not the first
pass) to keep expanding coverage. Two things worth carrying forward:

- **eBay's Browse API rate-limited hard partway through the ~2000-call
  run** — the last ~77 of 252 teams (by request order) got a 429 "Too
  many requests" on literally every query, meaning those teams were
  never actually checked this pass, not "checked and found nothing".
  Includes 4 Argentina clubs the site cares about: **Racing Club, San
  Lorenzo, Vélez Sarsfield, Estudiantes de La Plata** — zero picks for
  any of them this run, purely from being unlucky in queue order, not a
  real coverage gap. Re-run `ebay_mine_full.py` for just the affected
  teams once the quota window resets (a few hours to a day) rather than
  assuming their eBay coverage is exhausted.
- **"Independiente" (Club Atlético Independiente, Avellaneda) collides
  with several other real clubs of the same name** — found by hand
  auditing this run's retro picks (10 of 16 were actually Independiente
  Santa Fe / Independiente Medellín, both Colombia; Independiente del
  Valle, Ecuador; Independiente Rivadavia and Independiente de
  Chivilcoy, both Argentina but different clubs). Unlike the
  Jordan/Ukraine collisions elsewhere in this doc, this one *was* worth
  a regex fix (enumerable, small set of known homonyms) — `extract.py`'s
  `TEAM_PATTERNS["independiente"]` now excludes those five qualifiers
  via a negative lookahead. Verified against all 17 real titles found
  this run before applying.
- **More one-off bare-word collisions, dropped by hand (not
  regex-fixed — too broad to safely enumerate, same call as
  Jordan/Ukraine)**: `espana`'s bare "Spain"/"España" match picked up
  Real Madrid/Barcelona/Valencia/Real Betis/Sevilla club listings that
  just mention Spain in passing (every single `espana|third` pick this
  run was actually a club, not the national team — home/away were
  clean); a `torino|away` and `sevilla|away` pick were actually
  Juventus and Real Betis respectively (both clubs' listings happened
  to mention the other club's city/name); three kids picks
  (`ecuador|away`, `mexico|third`, `santos|home`) were actually
  Ecuadorian/Mexican *club* jerseys (Barcelona SC-style crest,
  Chivas Guadalajara, Santos Laguna) that only matched because the
  bare country/city word appeared in the seller's title — confirmed by
  photo, all dropped before generating. When auditing a large eBay
  batch, budget time to actually read every title in `..._truly_new`
  outputs by eye, not just trust `extract.py`'s existing filters — this
  pass alone found name collisions across 5 different team keys.

## Stores without an Awin datafeed CSV (Mystery Shirt Club)

Not every newly-approved Awin advertiser has a CSV datafeed we can list —
some newly-approved programs don't show up with a feed URL at all. For
those, check whether the merchant runs a public Shopify storefront: its
own `https://<domain>/products.json?limit=250&page=N` endpoint is public,
unauthenticated, and paginates the whole catalog — no Awin login and no
merchant login involved, same read-only-only-known-URL rule as any CSV
feed, just a different URL shape. Confirm it's actually on Awin (and get
the merchant/advertiser id needed for deep links) by fetching the store's
homepage HTML and grepping for `awin-shopify-integration-code.js?aid=` —
the `aid` query param is the `awinmid` to use in
`https://www.awin1.com/cread.php?awinmid=<aid>&awinaffid=3013769&ued=<url-encoded product url>`.
Mystery Shirt Club's `aid` is `124324`, domain `mysteryshirtclub.com`.
(Its price re-check lived in the old `src/app/api/cron/check-prices/route.ts`,
removed 2026-10-09: price alerts now read the catalog, see
`scripts/check_price_alerts.mts`.)

`shopify_feed_to_csv.py <domain> <awinmid> <out_csv>` turns the Shopify
JSON into a CSV with the same column names `pick.py`/`extract.py` expect
(`product_name`, `price`, `custom_1` for size, `aw_deep_link`,
`aw_image_url`), so the rest of the pipeline runs unchanged from
"3. Split against current catalog" onward — just run
`python3 pick.py <out_csv> price "" /tmp/picks.json` (price col is
`price`, not the Awin-CSV default `search_price`).

**New false-positive class found in this store**: "Concept Football
Shirt" listings (vendor tag/logo "AIRO Sportswear") are unlicensed
fan-made mockups with a generic crest, not the real federation kit —
excluded via `\bconcept\b|\bairo\b` in `EXCLUDE_RE`/`KIDS_EXCLUDE_RE`.
Verified by photo: the "crest" reads e.g. "MEXICAN FOOTBALL 1923"
instead of the real FMF badge.

**Season-string bug found in this store**: `split_picks.py`'s
`detect_season()` didn't handle `YYYY-YYYY` (4-digit hyphen 4-digit,
e.g. "2026-2027") titles, only `YYYY/YY` — it fell through to matching
just the bare first year ("2026"), which happened to coincide with our
own bare-year convention for World Cup-year national team kits but
produced spurious `season_conflict` skips for everything else. Fixed by
adding a `YYYY-YYYY` branch that folds to the `YYYY/YY` form before the
older patterns run.

If a store shows up with an `AWIN_FEED_URL_*` but has few or no offers
yet in `products.ts` (check with `grep -c 'store: "StoreName"'`), treat
it as a brand-new connection: do a **full** mining pass against its
whole feed (every team we track, not just a spot-check), the same way
each store above was first onboarded — not just an incremental
re-scan. A newly-approved store can also be the source of teams/clubs
we don't have yet, so run the unmatched-title scan against it too
(see "Adding a team" below) instead of assuming its catalog only
contains teams we already know.

- `extract.py` — `TEAM_PATTERNS` / `TYPE_PATTERNS` regexes, jersey/exclude
  filters, season detection, kids-signal detection.
- `pick.py` — picks the best-titled, best-priced offer per (team, type)
  from a feed CSV. Supports `sport_category_col` for adidas feeds (their
  `custom_2` column names the real sport — required to avoid pulling in
  rugby/handball/volleyball items that share a team name with football).
- `split_picks.py` — classifies picks against the current catalog into
  new products vs. add-to-existing-offer vs. season-conflict (skipped).
- `gen_new_teams.py` — generates TS product blocks for genuinely new
  team+type combos, pulling team metadata from `new_teams_batch*.py`,
  falling back to colors already in `products.ts` for older teams.
- `refresh.py` — brace-depth-aware `products.ts` block parser + offer
  inserter (`split_blocks`). Looks for the array via the literal
  `const productsData = [` marker (see "products.ts array size" below) —
  if that declaration is ever renamed, update `start_marker` here too.
- `unmatched_scan.py <csv> <google|awin> <out.json> [min_count]` — finds
  jersey-titled rows that pass `JERSEY_RE`/`EXCLUDE_RE` but match no
  `TEAM_PATTERNS` entry, clustered by normalized title and sorted by
  frequency, for spotting teams/clubs we don't track yet. In practice
  (checked across all 11 stores) the high-frequency clusters are almost
  entirely **blank manufacturer template kits sold without any club
  branding** — "Maillot Macron Rigel", "Camiseta Joma Championship VII",
  "adidas Entrada26", "Uhlsport Distinction", referee shirts, plain
  training tees, etc. — not real omitted teams. Don't assume a cluster is
  a new team just because it's frequent; check the sample title/photo.
- `new_teams_batch1.py`..`new_teams_batch6.py` — accumulated team
  metadata (name in es/en/pt, colorHex, colorHexSecondary, regex) for
  every team added beyond the original ~24. Add new teams to a new
  `new_teams_batch7.py` file and wire it into **both**
  `gen_new_teams.py`'s and `retro_gen.py`'s imports (both maintain their
  own separate `BATCH1..N` merge — batch6 was added to the file but only
  wired into one of the two once, and every pick for those teams
  silently printed "no metadata found" until the second import was
  added too) rather than editing old batch files.

## Adding a team found in the feeds

1. Add its regex to `TEAM_PATTERNS` in `extract.py`.
2. Add its tuple to the current highest `new_teams_batchN.py`.
3. Add the `TeamKey` union member + `teamCategory`/`teamNames`/
   `teamFlags`/`teamColors` entries in `src/data/products.ts` (or run
   `apply_batch.py`, which does this for you -- since 2026-09-02 it
   auto-fills the new `fr`/`it` locale keys in `teamNames` with the
   same value as `es`, which is correct for the ~278/385 existing
   entries that are club proper nouns identical across every locale.
   If the new key is a **national team** (rare -- all major footballing
   nations are already covered), fix its `fr`/`it` names by hand
   afterward, same as `es`/`en`/`pt` already needed manual translation
   for those).
4. **Before adding, verify by downloading and looking at the actual
   product photo** — this catalog has repeatedly caught rugby, handball,
   volleyball, basketball, motorsport, and "Classic"/"Copa" retro
   lifestyle items that share a team/country name with a real football
   club. A jersey-sounding title is not enough; check the crest/sponsor
   patch in the photo.
5. Re-run the pipeline per store (see below), review picks for the
   known false-positive classes before applying: retro/heritage items
   (bare non-current-season 2-digit suffixes like "86"/"95"/"90/92"),
   cross-language team-name collisions, adidas items whose `custom_2`
   isn't football.

**Retro/heritage items that only reveal themselves in the description,
not the title** (found 2026-08-07): a bare 2-digit suffix in the title
(e.g. "Maillot del portero de Dinamarca 86") is the only surface signal
— `EXCLUDE_RE`'s `retro|vintage|...` words only appear in the feed's
`description` column ("homenaje... época gloriosa... temporada 86"),
which the pipeline doesn't scan. Since `pick.py`'s `PENALTY_RE` only
*deprioritizes* bare 2-digit suffixes (not in the {24,25,26,27}
near-current set) rather than excluding them, a heritage item can still
win if it's the only/cheapest candidate for that (team, type) in a given
store's feed. **Before applying `_ADD.json`/`_NEW.json`, grep every
store's raw picks (not just the split output) for a title ending in a
bare 2-digit number that isn't a 24-28 season/World-Cup year** — this
catches items a same-season `detect_season()` match would otherwise let
through silently as a normal current-season "add offer". Two real hits
caught this way: BSTN IT's "Liverpool FC Away Jersey 95" (a genuine 1995
Carlsberg-sponsor heritage reissue, confirmed by photo) and Foot-Store's
"Maillot ... Dinamarca 86" (explicit "homenaje" reissue in the
description) on both FootStoreES and FootStoreFR.

**JELEX brand (Deporte Outlet / Sportspar's own house label) sells
unlicensed "retro-style" reproductions** — generic embroidered team name
instead of the real federation crest, describes itself as "aspecto
retro" / "Retro History" even on lines not named that in the title
(e.g. "Alemania 'Performante' JELEX ... Camiseta de tercera
equipación"). Same class as the Concept/AIRO fan-made mockups already
excluded — added `\bjelex\b` to `EXCLUDE_RE`/`KIDS_EXCLUDE_RE` in
`extract.py`.

**Special/anniversary-edition offers can pass season-detection as a
normal current offer while being visually a different product** — e.g.
Deporte Outlet's "S.S. Lazio ... primera equipación 125 años" is a white
anniversary shirt, not Lazio's actual sky-blue home kit; `detect_season`
correctly reads it as the current season so it would silently overwrite/
sit alongside the real home-kit offer on the same product card. Caught
by photo review, not by any regex — worth an explicit spot-check
whenever a title mentions an anniversary ("años"/"aniversario"/
"anniversary") even if the (team, type, season) key looks like a normal
match.

## Running a full mining pass (one store)

```bash
cd scripts/catalog-mining

# 1. Fetch the feed fresh (see check-prices cron route for the env var names)
python3 -c "
import re, urllib.request, gzip
url = re.search(r'AWIN_FEED_URL_FOOTSTORE_ES=(.+)', open('../../.env.local').read()).group(1).strip()
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
raw = urllib.request.urlopen(req, timeout=60).read()
try: data = gzip.decompress(raw)
except OSError: data = raw
open('/tmp/footstore_es.csv', 'wb').write(data)
"

# 2. Extract best picks (column args vary per store — Awin format vs Google format;
#    Google-format feeds: real price in sale_price (list price in price); Awin format: search_price)
python3 pick.py /tmp/footstore_es.csv search_price delivery_cost /tmp/picks.json

# 3. Split against current catalog
python3 split_picks.py /tmp/picks.json
# -> prints new_products / add_offers / season_conflict counts,
#    writes /tmp/picks_NEW.json and /tmp/picks_ADD.json

# 4. Review /tmp/picks_NEW.json and /tmp/picks_ADD.json by hand (see step 4 above)

# 5. Generate new-product TS blocks, append, apply add_offers
python3 gen_new_teams.py /tmp/picks_NEW.json FootStoreES EUR /tmp/new_blocks.ts
python3 -c "
import sys; sys.path.insert(0, '.')
from refresh import split_blocks
content = open('../../src/data/products.ts', encoding='utf-8').read()
head, blocks, tail = split_blocks(content)
new_blocks = open('/tmp/new_blocks.ts', encoding='utf-8').read()
open('../../src/data/products.ts', 'w', encoding='utf-8').write(head + ''.join(blocks) + new_blocks + tail)
"
python3 refresh.py ../../src/data/products.ts /tmp/picks_ADD.json FootStoreES EUR "" --apply

# 6. From the repo root: npx tsc --noEmit, dupe-check the id: fields, npm run build,
#    then commit/push (triggers the Vercel deploy).
```

Repeat per store: FootStoreES, FootStoreFR, SportIsGoodES, SportIsGoodFR,
PlanetFoot, AdidasES, AdidasPT, BSTNIT, ComoFC, DeporteOutlet,
FansJerseyHub, ForumSport — each has a slightly different column layout and
price-field quirks (Google-format feeds put the real charged
price in `sale_price`, not `price`; Awin-format feeds use `search_price`).

**Exact `pick.py` column args per store**, verified 2026-08-07 (running
with wrong columns doesn't error — it silently returns zero picks, since
`pick_best` just drops every row that has no size match; always sanity-
check the output line count against the store's known catalog size
before concluding a store has nothing new):

```
# Awin-native format (search_price, product_name, aw_deep_link, aw_image_url)
python3 pick.py f.csv search_price delivery_cost out.json product_name custom_1        aw_deep_link aw_image_url            # FootStoreES, SportIsGoodES
python3 pick.py f.csv search_price delivery_cost out.json product_name size_stock_status aw_deep_link aw_image_url          # DeporteOutlet — custom_1 holds "Envío inmediato" shipping text, NOT size
python3 pick.py f.csv search_price delivery_cost out.json product_name "Fashion:size"   aw_deep_link aw_image_url custom_2 # AdidasES, AdidasPT — custom_1 now holds "Adult"/"Kids", real size moved to Fashion:size; custom_2 is still the real sport-category column
python3 pick.py f.csv search_price delivery_cost out.json product_name "Fashion:size"   aw_deep_link aw_image_url          # BSTNIT — same Fashion:size relocation, no sport_category_col needed
python3 pick.py f.csv search_price delivery_cost out.json product_name "Fashion:size"   aw_deep_link aw_image_url          # ForumSport — huge 107K-row generic sporting-goods feed; filter to product_type in {fútbol > camiseta de fútbol oficiales, ... niño, fútbol > camiseta portero, ... niño} BEFORE running pick.py, or you'll pick from every sport on the site

# Google-shopping format (price/sale_price, title, aw_deep_link, image_link)
python3 pick.py f.csv price shipping out.json title size aw_deep_link image_link  # ComoFC, FansJerseyHub, FootStoreFR, PlanetFoot, SportIsGoodFR
```

The Awin-format stores' `custom_1` column is NOT a stable "size" column
across merchants — it holds whatever that merchant's feed maps to
`custom_1` (size for FootStoreES/SportIsGoodES, shipping text for
DeporteOutlet, an age-group label for Adidas/BSTN). Google-format feeds
all reliably expose real `size`/`shipping` columns (not just the title-
suffix fallback `pick.py` falls back to) — use them explicitly rather
than relying on `title_size` parsing, which silently drops every row
for stores whose titles don't end in a "- SIZE" suffix (FootStoreFR/
SportIsGoodFR titles never do, so the title-suffix fallback alone
returns zero picks for those two even though real size data exists in
the `size` column).

## Brand field (`Product.brand`)

Every store's feed already includes a manufacturer column — `brand_name`
(Awin-native format), `brand` (Google format), or `vendor` (Mystery Shirt
Club's Shopify JSON) — it just wasn't being captured. `brand_backfill.py
<csv> <google|awin> <StoreName> <out_map.json>` builds a `url -> brand`
map per store (normalizing raw strings like "uhlsport"/"Adidas
Performance" to a fixed `Brand` key via `normalize_brand`); for Mystery
Shirt Club, match by decoding the `ued=` param of the stored
`aw_deep_link` back to the product handle and looking up `vendor` from a
fresh `/products.json` fetch instead (see inline one-off in git history).
`brand_apply.py <maps_dir> [--apply]` then walks every `products.ts`
block, matches each offer's stored URL against that store's map, and
assigns the product's `brand` by majority vote across its offers (a
product with no match in any map is left without a `brand` — still shown
under "all", just not filterable by brand). Re-run this whenever a new
team/offer is mined so it also gets a brand.

`BRAND_FILTERS` in `SearchExplorer.tsx` is a **curated** shortlist (same
reasoning as `QUICK_PICK_TEAMS`) of the brands with real product counts,
not the full `Brand` union — most values in that union exist for
type-safety/future data, not because they're worth their own filter chip
today.

## Retro/vintage jerseys (separate pipeline)

Unlike the mainline pipeline (which deliberately excludes
retro/vintage/heritage listings and keeps only ONE current offer per
team+type), the site also carries a **"Retro"** category (`typeKey:
"retro"`, its own filter chip and nav item) covering every historic
season we can find, for teams already in the catalog. This is a
separate set of scripts because the identity key is different: retro
needs MANY products per team (one per historic season found), not one.

- `retro_extract.py <csv> <google|awin|msc> <StoreName> <out.json>` —
  mines one store's feed for retro rows: jersey + team + type match,
  same junk/kids/rugby/concept exclusions as the mainline `EXCLUDE_RE`
  minus the retro/vintage/classic terms (those are wanted here), plus a
  season genuinely older than 2025 (`parse_retro_season` — handles
  2-digit-year pairs by century-guessing, unlike `split_picks.py`'s
  `detect_season` which assumes 20xx and is only meant for current
  seasons). Run once per store (these CSVs run 200-360MB — fetch,
  extract, delete the raw CSV immediately, one store at a time, or you
  will exhaust `/tmp`'s quota).
- `retro_merge.py <retro_dir> <out.json>` — merges every store's
  `picks_<store>.json` into one dict keyed by `team|type|season`, each
  holding the list of per-store offers for that exact historic design
  (cheapest-per-store, not collapsed further — a Barcelona 1991/92 home
  shirt sold by two stores keeps both as separate offers on one product).
- `retro_gen.py <merged.json> <out_blocks.ts>` — generates the TS product
  blocks, reusing team metadata from `new_teams_batch*.py` first (for
  teams that only have retro stock, no current product yet) and falling
  back to any existing `products.ts` block for that team otherwise.
- After generating, insert the blocks the same way as `gen_new_teams.py`
  (see `refresh.py`'s `split_blocks`), then `npx tsc --noEmit`, dupe-check
  ids, `npm run build`.
- `SEASONS` in `products.ts` (the season-filter chip list) explicitly
  excludes `typeKey: "retro"` products — dozens of loose historic years
  would otherwise flood that filter; retro is browsed via the "Retro"
  type filter/nav item and team search instead.

**False-positive classes found and fixed while building this pipeline**
(all in `extract.py`/`retro_extract.py`, so they benefit the mainline
pipeline too):
- A team's own name embedding a year ("Como 1907") was being read as the
  season on CURRENT stock ("Como 1907 Coach Training Jersey" → wrongly
  "season 1907"). Fixed by masking the matched `TEAM_PATTERNS` span
  before running season detection.
- Kids/age-range size suffixes formatted like a season ("... - 11/12")
  were misread as "season 2011/12". Fixed by running season detection on
  the title with any trailing size/age suffix already stripped (reusing
  `TITLE_KIDS_AGE_SUFFIX_RE`).
- Italian "portiere" (goalkeeper) wasn't in the `goalkeeper` `TYPE_PATTERNS`
  entry, so Italian-store goalkeeper shirts were falling through and
  getting mislabeled home/away/third. Added.
- Italian/French kids terms ("bambino/a", "ragazzo/i", "enfant", "mini")
  weren't in `EXCLUDE_RE`'s kids list (only es/en/pt terms were), letting
  Italian/French kids items through as if they were adult sizing. Added.
- "Concept"/AIRO unlicensed fan-made jerseys (see Mystery Shirt Club
  section above) apply here too, already excluded.
- **2026-08-10**: after splitting `prematch` out of `training` in the
  shared `TYPE_PATTERNS` (see the retro id like `chelsea-retro-202425-
  training` above), re-running the retro pipeline against feeds
  scraped fresh re-classified some already-catalogued "training" retro
  items as "prematch" — same real offer (identical URL), new id, so it
  got inserted as a second product instead of recognized as already
  covered (the retro pipeline has no id-collision check the way
  `gen_new_teams.py`'s callers are expected to add themselves). Found
  by re-running the exact-duplicate-offer-URL scan from the "Adding a
  team" dedup check further down this file, post-insertion, not by any
  automatic guard in the pipeline itself. Same check also caught a few
  pre-existing bare-year-vs-full-range season duplicates (`roma-retro-
  1978-away` / `roma-retro-197879-away`) unrelated to this change.
  **Always re-run that exact-duplicate-URL scan after any batch retro
  insertion**, not just after adding a brand new team pattern.

Given the false-positive history in this exact category (retro/heritage
is explicitly called out in "Adding a team" above as one of the trickiest
classes), **spot-check a diverse sample by photo** before trusting a full
batch — different stores, teams, and decades — rather than assuming the
regex pipeline alone is enough at this scale.

## products.ts array size (TS2590)

Once `productsData` passed ~1,050 entries, `npx tsc --noEmit` started
failing with `TS2590: Expression produces a union type that is too
complex to represent` on the array literal itself — TypeScript's
literal-type checker has a real ceiling when a huge array is checked
directly against an explicitly-typed target (`Product[]`). Fixed by
declaring the array as `const productsData = [...]` (no type annotation,
so TS infers loosely) and casting once at the very end:
`export const products: Product[] = productsData as Product[];` — much
cheaper for the compiler than bidirectional inference over 1000+ object
literals. If this error reappears as the catalog keeps growing, the next
step would be splitting `productsData` into a few `const` chunks
(`productsData1`, `productsData2`, ...) concatenated with `[...c1, ...c2]`
before the cast, since the same TS2590 ceiling is per-literal, not
per-file. Don't revert to a direct `: Product[]` annotation on the
literal — re-run `npx tsc --noEmit` after any large batch add to catch
this early. `refresh.py`'s `split_blocks()` looks for the
`const productsData = [` marker, not the old `export const products`
one — keep both in sync if either is renamed again.

## Rakuten Advertising (FTP Product Catalog — not Awin, not eBay)

A third affiliate network, approved for 5 Brazilian club stores: Santos
Store (MID 54196), Inter Store/Internacional (54197), Cruzeiro Store
(54198), Shop Timão/Corinthians (54200), Loja PST/Sport Recife (54213).
Unlike Awin (one feed URL per store) and eBay (search API, no bulk
feed), Rakuten publishes **every** approved advertiser's catalog to one
shared FTP account:

```
Host: aftp.linksynergy.com  (creds in .env.local: RAKUTEN_FTP_HOST/USER/PASSWORD)
File: {MID}_{SID}_mp.txt.gz   (SID is our channel id, 4733330)
```

**Getting FTP access provisioned is not fully self-service** — after
requesting Product Feeds access from Rakuten support (they set up the
FTP account manually, ~3hr turnaround in practice), the user *also*
has to log into the Rakuten dashboard and click "Apply" per advertiser
under a **Links → Product Feeds** page (in this UI, labeled "Noticias
de productos" in the Spanish translation, not obviously named "Product
Feeds" — easy to miss browsing the other Links submenus, which is what
happened here first). Only after that does the FTP directory actually
populate with that MID's file — same standing safety rule as
everywhere else in this pipeline, the user does that click, not us.

```bash
curl -s --list-only "ftp://aftp.linksynergy.com/" --user "$RAKUTEN_FTP_USER:$RAKUTEN_FTP_PASSWORD"
# lists MIDs and their {mid}_{sid}_mp.txt.gz etc once Apply has been clicked for that advertiser
curl -s -o out.txt.gz "ftp://aftp.linksynergy.com/{mid}_4733330_mp.txt.gz" --user "$RAKUTEN_FTP_USER:$RAKUTEN_FTP_PASSWORD"
```

### Field format (reverse-engineered — official docs are behind a login wall)

Pipe-delimited, **no header row** (first line is `HDR|{mid}|{platform}|{timestamp}`,
last line starts `TRL|`), 38 fields per row, 0-indexed after `.split("|")`:

| idx | field | idx | field |
|---|---|---|---|
| 0 | product id | 16 | brand |
| 1 | product name | 19 | sku (dup) |
| 2 | sku | 20 | brand (dup) |
| 3 | category | 22 | stock status (`in-stock`/other) |
| 5 | buy/click URL | 23 | EAN/barcode |
| 6 | image URL | 25 | currency (`BRL`) |
| 8, 9 | description (dup) | 27 | impression pixel URL |
| 10 | discount amount | 28-37 | empty in every row checked |
| 11 | discount type (`amount`) | | |
| 12 | **sale price (the real price)** | | |
| 13 | list/retail price | | |

All other indices empty in every row sampled. Cross-checked across
dozens of real rows (discount amount = field13 − field12 exactly, every
time) before trusting this — don't take it on faith if a future field
looks off, re-derive from real data the same way.

**No decodable size field.** The SKU's trailing numeric suffix
(`FBA-3556-008` → `-008`) looked like it might encode size, but 2-9
variants per product with no consistent scale across products (not
simple S/M/L/XL, not obviously numeric chest/shoe sizing either) — left
unsolved. `rakuten_convert.py` fills a placeholder `"M"` for every row
so `pick_best()` doesn't skip every real product for lacking a
recognized size (same conservative-fallback pattern `ebay_mine.py`
uses when it can't read real sizes) — sizes shown for these stores are
not currently accurate, just non-blocking.

### Pipeline: convert once, reuse everything else unchanged

`rakuten_convert.py <in.txt.gz> <out.csv> [team_hint]` turns the pipe
file into a synthetic Awin-shaped CSV (`product_name`, `search_price`,
`aw_deep_link`, `aw_image_url`, `brand_name`, `in_stock`, `custom_1`) —
from there, `pick.py` → `split_picks.py` → `gen_new_teams.py` →
`refresh.py` run completely unchanged, same as any Awin store (see
"Running a full mining pass" above; use `store_name=<StoreName>`,
`currency=BRL`).

Two things this converter does that a plain column-rename wouldn't:

- **Roman-numeral kit type.** These stores' titles use Portuguese
  convention `"Camisa Santos I 25/26"` = home, `"II"` = away, `"III"` =
  third — not any word the shared `TYPE_PATTERNS` recognizes. Rewriting
  bare `"I"/"II"/"III"` in the *shared* regex would be too risky (collides
  with all sorts of unrelated things in other languages/stores), so this
  substitution is scoped to the converter, and only applied to titles
  that already matched a real team name first.
- **`team_hint` for single-club stores whose titles sometimes drop the
  club name.** Loja PST/Sport Recife's titles are inconsistent —
  `"Camisa Sport Recife II..."` sometimes, bare `"Camisa Sport II..."`
  other times (a generic word too risky to add to `TEAM_PATTERNS`
  globally). Pass the real name as the 3rd CLI arg and it's prepended to
  any title that doesn't already match a team — **must** happen before
  roman-numeral rewriting, not as a post-hoc patch on the generated CSV
  (real bug hit building this: patching the CSV after conversion means
  `rewrite_roman_type()` already ran and no-opped, since no team had
  matched yet at that point).

### Bugs found and fixed (all in the shared `extract.py`/`retro_extract.py`)

- **`JERSEY_RE` had no `camisa`** (Brazilian Portuguese for jersey —
  distinct from Portugal's `camisola`, which was already there) —
  blocked every single Rakuten Brazil listing from matching at all, the
  same class of "whole store silently produces zero" bug as the
  `junior`/Boca Juniors one. Added.
- **`retr[oò]` didn't cover `ô` (circumflex)** — Brazilian Portuguese
  spells "retro" as `retrô` (borrowed from French), so a real product
  called `"Camisa Cruzeiro RetrôMania"` (an old heritage-reissue design,
  not current stock) sailed straight past `EXCLUDE_RE`'s retro filter
  and got picked as the "current" jersey. Fixed to `retr[oôò]`.
- **`goleiro`** (Portuguese for goalkeeper) wasn't in the goalkeeper
  `TYPE_PATTERNS` entry. Added.
- **`juvenil`** (Portuguese/Spanish for youth/junior) wasn't in
  `EXCLUDE_RE`/`KIDS_SIGNAL_RE` — youth-sized jerseys would've slipped
  into the adult pipeline. Added to both.
- **A "Street" collection item** (`"Camiseta Corinthians Street Third"`)
  — a plain streetwear t-shirt with a small badge, not a match jersey —
  passed every filter and was only caught by photo review. Added
  `\bstreet\b` to `EXCLUDE_RE` (bounded, to be safe against any future
  team/place name that might contain "street").

### Currency and shipping additions needed

`Offer["currency"]` only had `EUR | USD | GBP` — added `BRL`, plus a
matching entry in `OFFER_CURRENCY_TO_EUR` (approximate rate, sorting
only, never shown to the user) and `OFFER_CURRENCY_LOCALE` (`pt-BR`,
for `Intl.NumberFormat`). Both are `Record<Offer["currency"], ...>`
mapped types, so TypeScript itself catches a missing currency at
compile time if a new one is ever added without updating both.

`storeShipping` needed entries for all 5 new stores — **not verified
against each store's own shipping policy page** the way every existing
entry is (fetching santosstore.com.br's policy page failed); assumed
Brazil-only (`["BR"]`) since there's no evidence of international
shipping and a missing entry defaults to "ships everywhere" (`!shipping
→ return true`), which would be actively misleading. Revisit if this
turns out wrong.

## Post-batch quality bugs found 2026-08-10 (after the second full eBay re-mine)

Found by the user browsing the live site right after this batch deployed,
not by any automated check — worth re-reading before trusting a big
batch is clean just because the mining scripts ran without errors.

- **A `manual_exclusions.py` entry silently stopped applying because the
  mining process was already running when the entry was added.**
  `ebay_mine_full.py` imports `MANUAL_EXCLUDE_LINK_SUBSTRINGS` once at
  process start; a ~4-hour background run that started *before* a new
  entry gets appended to the file keeps using its stale in-memory copy
  for its entire run, silently re-mining an item that was supposedly
  already permanently blocked (the Albania home 2024 no-visible-brand
  listing, `ebay.com/itm/236671403906`, came right back). **Standing
  check: after any long-running mining pass finishes, re-grep every
  `manual_exclusions.py` substring against the freshly-updated
  `products.ts` before trusting the batch** — don't assume "it's in the
  blocklist" means "it stayed excluded" if the process was started
  earlier than the blocklist edit.
- **More no-visible-brand-logo listings, same class as Albania**: two
  Guatemala retro items (home+away 2023/24, a generic sash-pattern
  template with no crest or manufacturer mark at all) and a "Puma"
  Valencia CF listing whose photo shows the real Valencia crest but no
  Puma logo anywhere (title claims a brand the photo doesn't back up) —
  found by the user browsing, confirmed by photo, removed. Same
  standing rule as always: if a jersey's own photo doesn't show a real
  manufacturer's mark, don't trust the title.
- **The retro pipeline's kids exclusion misses eBay's numeric
  age-range template.** `extract.py`'s `KIDS_SIGNAL_RE` (used for
  current-season and the dedicated kids pass) correctly catches
  `"- 9/10 - (5-6 Years)"`-style titles (condition rating, then a kid
  age range with an explicit units word) — but `retro_extract.py`'s
  `RETRO_EXCLUDE_RE` only ever matched literal keywords like
  "kids"/"niño"/"junior", not that numeric shape, so retro mining
  (both `ebay_mine_full.py`'s own retro pass and the Awin-CSV retro
  pipeline, since both share this one regex) let real kids-sized items
  through as ordinary adult retro products. Found 16 candidates via a
  catalog-wide scan for `KIDS_SIGNAL_RE` hits inside non-kids blocks;
  13 were genuine (2 Sunderland ones is what the user actually spotted
  browsing), 3 were false positives (bare "14/15"-style season numbers
  that happen to look like a plausible kid age range, but the title
  explicitly said "Men's" right next to it — kept those). Fixed
  `RETRO_EXCLUDE_RE` to also match `\d{1,2}-\d{1,2}\s*(years|años|ans)`
  — deliberately requires the units word, same reasoning
  `KIDS_SIGNAL_RE` already uses, so it doesn't start rejecting retro
  titles' own season ranges ("18/19"), which never carry a units word.
  For the 10 single-offer retro blocks that were entirely a kids item,
  tagged the existing block `ageGroup: "kids"` in place (same pattern
  already used for `WOMEN_SIGNAL_RE`) rather than deleting/regenerating
  — cheaper and keeps the real offer. For 3 blocks that mixed one kids
  offer alongside genuinely-adult offers from other stores (Barcelona
  retro, two current-season Liverpool products), removed just the
  kids-signaling offer instead of tagging the whole block.
- **General lesson**: a batch this size (today's re-mine added ~3650
  products) cannot be fully hand-verified by photo before it ships —
  but budget a first-week-after-deploy pass specifically re-checking
  user-facing browsing reports against these known bug classes (no
  visible brand, kids-mislabeled-as-adult, stale exclusions) rather
  than assuming a clean `tsc`/`build`/dedup-check run means the data
  itself is clean.

## DeporteOutletES full re-mine (2026-08-11) — three real pipeline bugs

Re-ran DeporteOutletES/Sportspar end to end after the user reported
missing jerseys on the live site. Its `merchant_product_category_path`
isn't football-specific (a broad multi-sport discount outlet — "Moda y
ropa deportiva > Ropa de hombre > Camisetas" mixes real jerseys with
Lambretta/Ellesse/Ben Sherman/NASA/Marvel fashion tees), so filtering by
category doesn't work here like it did for AdidasES/FootStoreES/Sport Is
Good — filtered by `equipación|portero` signal words in the title
instead and checked every unmatched title by hand.

- **`pick.py`'s size parsing only understood bare sizes** (`"M"`) —
  DeporteOutlet's `size_stock_status` column mixes that with a
  `"Talla:M"` prefixed form in ~16% of rows (1422/8776), silently
  dropping every jersey whose row happened to use the prefixed form.
  Caught because a real Czech Republic PUMA jersey came back with zero
  sizes and got dropped. Fixed by stripping a `"TALLA:"` prefix before
  the `SIZE_MAP` lookup.
- **`extract.py`'s `is_old_season()` had no team-name masking** before
  searching the title for a season year — same "Como 1907" class of bug
  the retro pipeline (`retro_extract.py`) already worked around, just
  never ported to the main `analyze()`/`analyze_kids()` functions. "US
  Salernitana **1919**" was reading its own founding year as an old
  season and getting silently excluded entirely. Fixed by masking the
  matched team-name span out of the title before calling
  `is_old_season()`, in both `analyze()` and `analyze_kids()`. Also had
  to extend `salernitana`'s own regex to `\bsalernitana\b(\s+1919)?` so
  the mask actually covers the year too, not just the club name.
- **"Sevilla Atlético" (Sevilla FC's reserve team) matched the
  `"sevilla"` pattern** and would have overwritten Sevilla FC's real
  home kit with the reserve team's jersey — a real, separate club with
  its own different crest, confirmed by photo (fetched the full 600x600
  source image, not just the 200x200 thumbnail, to see the crest
  clearly). Same class as the Independiente homonym-club fix: excluded
  via negative lookahead (`\bsevilla\b(?! atl[eé]tico)`) rather than
  mislabeling it as the first team, since there's no separate TeamKey
  for the reserve side.

Also found (not a pipeline bug, a data artifact worth knowing about):
the **daily automated re-mine reintroduces the prematch season-pair
duplicates already fixed earlier this session** (Arsenal/Bayern/
Benfica/Liverpool/ManUtd/RealMadrid/Ajax `-202526` vs `-202627`) —
`refresh.py`'s add-offer path matches on `(team, type)` only, so when
two products exist for the same team+type at different seasons, a
store's offer can get inserted into the wrong (older) one on every
re-mine even after being manually cleaned up once, since nothing dedupes
an offer URL across *different* products. Not fixed at the pipeline
level yet (would need `refresh.py` to check the offer URL against every
product for that team+type, not just the one being refreshed) — cleaned
up by hand again this pass, but expect it to keep recurring nightly
until that's actually fixed.

## Product id stability (favorites depend on this — read before renaming/deleting an id)

`src/data/productAliases.ts` maps an old product `id` to whatever it
became. This exists because favorites (and "recently viewed") are stored
as raw id strings — either in a signed-in user's account or in the
guest's `localStorage` — and `findProduct()` used to just return
`undefined` for an id that no longer exists, which the favorites page
silently filters out. A user's saved favorite would vanish with zero
explanation the next time the catalog changed underneath it. Found and
fixed 2026-08-11 after the user asked directly whether catalog updates
could do this — they could, and several of that day's own fixes
(retro id renames, exact-URL-duplicate merges) were live examples.

**Whenever a change to `products.ts` renames, merges, or splits a
product id — anything where the "same" real product keeps existing but
under a different id — add an entry to `PRODUCT_ID_ALIASES`
(`old id -> new id`) in the same commit.** Point it at the id's current,
final form directly (never chain an alias to another alias — the lookup
is single-hop by design). Do NOT add an entry when a product is deleted
because it shouldn't have existed at all (wrong team, unlicensed
reproduction, reserve-team collision, etc.) — that favorite disappearing
is correct, not a bug, since there's no legitimate successor to redirect
to.

## Full pass across all 11 Awin stores + MSC + eBay (2026-08-12)

Ran a genuinely full daily pass (hadn't run yet that day) across every
`AWIN_FEED_URL_*` store, Mystery Shirt Club, and `ebay_mine.py` end to end
(completed all 376 teams × 3 types without hitting a rate limit this
time). Net +49 product blocks (35 genuinely new team/type/store finds +
14 from splitting merged gender products, see below), plus price/offer
refreshes applied across every store. Worth carrying forward:

- **A real environment bug, not a data bug: several scripts hardcoded
  the absolute path `/home/piojo/football-cult/src/data/products.ts`
  (and `.env.local`) instead of resolving relative to their own file
  location.** Running from a git worktree (a different absolute path)
  meant `split_picks.py`'s new-vs-add classification, `gen_new_teams.py`'s
  color fallback, and `ebay_mine.py`'s team-name lookup were all silently
  reading the *other* checkout's stale `products.ts` — not the one
  actually being edited. Caused one real duplicate-id collision this run
  (`monaco-third-202627` got generated twice, once each from FootStoreES
  and SportIsGoodES, because neither run could see the other's insert).
  Fixed in `split_picks.py`, `gen_new_teams.py`, `ebay_mine.py`,
  `retro_gen.py`, `gen_kids_teams.py`, `brand_apply.py` to resolve off
  `os.path.dirname(os.path.abspath(__file__))` instead. If this pipeline
  is ever run from anywhere other than the main checkout again, verify
  these paths still resolve correctly.
- **The prematch season-pair duplicate bug (documented below under
  DeporteOutletES 2026-08-11) recurred exactly as predicted** — 17 offers
  across Real Madrid/Arsenal/Bayern/Liverpool/Man Utd/Ajax prematch
  products got inserted into BOTH the `-202526` and `-202627` id for the
  same team+type, since `refresh.py` matches on (team, type) only, not
  season. Cleaned up by hand again (kept whichever id's `season` field
  actually matched the offer title's detected season, dropped the other)
  — still not fixed at the pipeline level, expect it to keep recurring.
- **Real regex gaps for punctuation/abbreviation variants of
  already-tracked teams**, found via PlanetFoot's unmatched-title scan:
  `"RedBull Leipzig"` (no space) wasn't matching `rb leipzig|red bull
  leipzig`; `"San Diego F.C."` (with periods) wasn't matching `san diego
  fc`; `"L.A. Galaxy"` (with periods) wasn't matching `\bla galaxy\b`;
  `"SRFC"`/`"GFC"` (bare abbreviations for Stade Rennais/Girona) matched
  nothing at all. All fixed in `extract.py`. Also added a bare `\bbahia\b`
  alternative (was requiring the full `esporte clube bahia|ec bahia`).
- **FansJerseyHub uses invented SEO nicknames instead of real team names
  for several listings** — "La Roja" (Spain), "Eagle Squad" (Germany —
  not even Germany's real nickname, the store just riffed on the eagle
  crest), "Yellow Wall FC" (Borussia Dortmund), "West London Blue"
  (Chelsea), "Parisians" (PSG), "Samurai Blue" (Japan), "Bafana Bafana"
  (South Africa), "La Vinotinto" (Venezuela), "Los Cafeteros" (Colombia).
  Verified every single one by cross-checking the listing's image
  filename against the nickname (e.g. `spainhomefan.jpg` under a "La
  Roja" title) — 100% consistent across every sample checked. **Did not**
  add these to the shared `TEAM_PATTERNS` in `extract.py`: several are
  genuinely ambiguous for OTHER tracked teams if the pattern ever fired
  elsewhere — "La Roja" is also Chile's nickname (tracked as `chile`),
  "Parisians" could mean Red Star FC (also a Paris club, also tracked),
  "Eagle(s)" is Benfica's nickname too (`Águias`) and Nigeria's ("Super
  Eagles"). Instead wrote a one-off script
  (`fansjerseyhub_nicknames.py`, not part of the standing pipeline) that
  matches the nickname AND cross-checks the image filename before
  attaching an offer, scoped to only this one store's CSV. If this
  store's nickname convention shows up again on a future pass, re-run
  that same filename-verification approach rather than trusting the
  nickname text alone.
- **New false-positive class on eBay: "Personalized"/"Custom ... 3D
  Shirt" listings** (found: Club Tijuana, Pumas UNAM) are unlicensed
  sublimation reproductions with visibly low-quality printed (not
  embroidered) crests/sponsor logos — same class as the Concept/AIRO and
  JELEX exclusions already in `EXCLUDE_RE`, just not yet covered by it.
  Dropped both by hand rather than generalizing the regex (only 2 samples
  seen so far, not enough to safely characterize the pattern).
- **7 genuinely new teams added**, all found via unmatched-title scans
  and verified by photo before adding: Portland Timbers, Vancouver
  Whitecaps FC, Orlando City SC (MLS), Málaga CF (Spain), Club León
  (Liga MX, Mexico), Olympiacos FC (Greece), Guinea (national team). Team
  metadata in `new_teams_batch15.py`, wired into both `gen_new_teams.py`
  and `retro_gen.py` (and `gen_kids_teams.py` for consistency).
- **Re-audited the whole catalog for the two bug classes fixed earlier
  that same day (exact-duplicate offer URL across different product
  ids; a men's-cut and women's-cut offer merged into one product) before
  starting new mining** — found 0 more exact-duplicate-URL cases (that
  class was already clean), but found **14 more instances of the
  gender-merge bug** beyond the 1 already fixed
  (`manutd-retro-202324-third`): `mancity-retro-202223-away`,
  `mancity-retro-202324-away`, `mancity-retro-202324-home`,
  `acmilan-retro-202324-away`, `argentina-retro-202425-away`,
  `intermiami-retro-202425-away`, `italia-retro-202223-away`,
  `manutd-retro-202122-away`, `manutd-retro-202223-away`,
  `manutd-retro-202324-away`, `manutd-retro-202122-home`,
  `manutd-retro-202324-home`, `manutd-retro-202223-third`,
  `roma-retro-202324-home`. Fixed the same way: original id keeps only
  the explicitly-female-signaling offer(s) (`ageGroup: "women"`), a new
  `<id>-mens` product holds everything else (explicit "Men's" offers AND
  unmarked ones — an unmarked generic-store listing is far more likely to
  be the standard/men's cut than the niche women's cut). A precise
  detector script (only flags a block when it has BOTH an explicit
  female-signal offer title AND an explicit male-signal one, or a
  female-signal offer with no `ageGroup` tag at all) is worth keeping
  around and re-running after any large retro batch — the first, cruder
  attempt at this check (any block merely containing a "(Ladies)" offer)
  produced way too many false positives to be usable by hand.

## Safety rule (standing, do not change)

Never automate login/"Join"/apply/write actions on any affiliate network
account (Awin, CJ, Rakuten, Impact.com, Skimlinks, Webgains) or any
store. Only read-only HTTP fetches of already-known feed URLs are
permitted here. The user does every login/apply/signup step themselves.

## Daily pass (2026-08-13) — teamKey regex missing digits, ebay_mine.py never checks manual_exclusions.py

Ran a normal incremental daily pass across all 11 Awin stores (3 —
PlanetFoot, FansJerseyHub, ComoFC — returned a persistent HTTP 500 from
`ui.awin.com` across 6 retries over ~10 minutes on this run; a
concurrent separate pass later the same day fetched all 11 fine, so
this was transient, not a real outage), MysteryShirtClub, and
`ebay_mine.py` (current season only, all teams, 384 picks). Two real
pipeline bugs found:

- **`TEAM_RE`'s `[a-z]+` character class in `split_picks.py`,
  `refresh.py`, and `gen_kids_teams.py` doesn't match a `teamKey`
  containing a digit** (`hannover96`, `versailles78` — both real,
  already-catalogued teams). `existing_products()` silently skips any
  block it can't parse a team from, so both teams were invisible to the
  new-vs-add classifier: a fresh eBay pick for `hannover96|home`
  (identical URL/price/title to the offer already on file) got
  classified as a brand-new product, which would have created a
  duplicate id if applied blindly. Caught by hand-checking each
  "new_products" entry against the catalog before generating blocks
  (as this doc already recommends) rather than by any automatic guard.
  Fixed all three regexes to `[a-z0-9]+`. Since `refresh.py` has the
  same bug, this also means offer-refresh passes have been silently
  skipping these two teams entirely (missed price updates, not
  corrupted data) — worth a manual price spot-check for hannover96 and
  versailles78 next time.
- **`ebay_mine.py` (unlike `ebay_mine_full.py`) never imports
  `manual_exclusions.py`** — `pick_for_team_type()` filters by
  `JERSEY_RE`/`EXCLUDE_RE`/`ACCESSORY_RE`/price/team/type only, so a
  previously-blocklisted eBay listing (wrong-brand Wales listing,
  `ebay.com/itm/206250291403`) can resurface through the plain
  current-season miner even though it's permanently excluded from the
  full miner — it did resurface, via a plain `refresh.py --apply` of
  this run's eBay ADD offers, and had to be pulled back out by hand
  after applying. Also found 4 more blocklisted links already sitting
  in `products.ts` before this pass even started (2 BSTNIT heritage
  reissues, the Denmark goalkeeper "86" heritage reissue on both
  FootStoreES/FR — that product had ONLY those two blocklisted offers,
  so the whole product was deleted, not just the offers). Not fixed at
  the pipeline level yet (`ebay_mine.py` would need the same
  `is_manually_excluded()` import as `ebay_mine_full.py`, and
  `refresh.py` would need it too so a blocklisted offer can't be
  reinserted by ANY store's apply step) — worked around this pass by
  re-grepping every `MANUAL_EXCLUDE_LINK_SUBSTRINGS` entry against the
  freshly-updated `products.ts` after every apply step, per the
  standing check already documented above. **This standing check needs
  to keep happening by hand until manual_exclusions.py is actually
  wired into `ebay_mine.py` and `refresh.py`.**

Also found (and fixed, same move-to-the-right-sibling-block approach as
before) the still-unfixed "prematch season-pair duplicate" bug
recurring again for 6 offers (Liverpool/Man Utd/Real Madrid prematch,
PSG/Real Madrid home, Ajax prematch) — same root cause as documented
above (`refresh.py` matches on team+type only, not season, so a store's
offer can land in whichever of two same-team-type products happens to
match first). The exact-duplicate-offer-URL and gender-merge audits
were both clean this pass (0 flagged).

New products this pass were unusually thin (1: Portland Timbers away,
eBay) after dropping several false positives: two Jordan "national
team" picks that were actually a Nike Jordan-brand PSG kit and Brazil's
goalkeeper (real name Jordan) — the exact collision class already
documented above — and 3 "Personalized/Custom ... 3D Shirt" unlicensed
reproductions (Club Tijuana, Pumas UNAM, Club León), same class as the
Tijuana/Pumas UNAM examples already documented above. Also dropped one
more "S-5XL"-sizing print-on-demand-pattern listing (Norway, no
"Personalized"/"Custom" wording but same tell-tale wide generic size
range as the confirmed unlicensed ones) and 2 explicitly-"Personalized"
Cruz Azul offers from the add-offers batch, on the same suspicion.

## Daily pass (2026-08-14) — real `refresh.py` bug: offers duplicated across every product sharing a team+type

Ran all 11 Awin stores fresh (PlanetFoot and ComoFC hit a persistent
`ui.awin.com` HTTP 500 across 4 retries with 15s backoff — same transient
class documented above, not retried further this pass), MysteryShirtClub,
and — for the first time — Rakuten Advertising's FTP feed for all 5
approved Brazilian club stores end to end (previously only documented,
never actually run). 1 genuinely new product (`asse-away-202627`, ASSE's
2026/27 away kit, found independently by both FootStoreFR and
SportIsGoodFR — verified by photo: real crest, Hummel mark, Casino
sponsor), ~1050 offers refreshed/added across the rest. Two "jordania"
(Jordan the country) picks from FootStoreES/FR were dropped by hand —
exactly the already-documented Jordan-brand/PSG and Brazil-goalkeeper
name-collision class, not the real country team.

**Found and fixed a real, previously-undocumented `refresh.py` bug, much
bigger in scope than the already-documented "prematch season-pair"
special case**: `refresh.py` matched every block sharing a
`teamKey|typeKey` key and applied the store's *single* picked offer to
**all** of them, not just one. Any team+type with more than one product
(season variants like `-202526`/`-202627`, or color/style variants like
`-green`/`-black`/`-jacket`/`-warmup`) got the same offer duplicated
across every variant — 91 offers ended up duplicated across 2-5 products
apiece this pass (found via a post-apply exact-duplicate-offer-URL scan
that came back suspiciously high; the standing scan documented above only
ever checked for the same URL landing on two *different* ids after the
fact, never diagnosed *why* it kept happening at this scale).

Cleaned up by reconciling against a pre-batch snapshot of `products.ts`:
for each duplicated URL, if it already existed under some product id
*before* this run, that id keeps it and every other copy is a bug to
delete (82 of 91 resolved this way, fully mechanical). The remaining 9
were genuinely new offers with no baseline precedent, requiring reading
the offer's title text against each candidate product's own established
title wording (season number, "home"/"away"/"local"/"domicile", or a
matching SKU already seen on another store's offer for that exact
variant) to decide the one correct home — see the git history for this
commit for the reasoning kept per case. One of these (`bay-goalkeeper`)
led to discovering `bay-home-heritage-2025` is itself a pre-existing,
out-of-scope mislabeling bug (typeKey `"home"` but every offer on it is
actually a goalkeeper jersey photo) — left alone, but flagged here since
it explains why that id keeps attracting stray goalkeeper-titled offers
from the `bayern|home` key. Two of the 91 were themselves fallout from a
`replace` (matching by store name only, not URL) silently overwriting a
correct existing offer with a same-store-different-SKU pick *before* the
dupe was even visible — `ale-goalkeeper-away-2026`'s AdidasES offer and
`argentina-prematch-stripes-2026`'s sole FootStoreFR offer were both
fully destroyed this way (the latter left the product with zero offers
entirely, caught by a `newly-empty-product` regression check added for
this cleanup, not by the dupe scan). Both restored by hand from the
pre-batch snapshot.

**Fixed at the root in `refresh.py`**: it now only ever touches a block
unambiguously — a plain replace when exactly one product sharing that
team+type already carries the store's offer, or an insert when exactly
one product shares the key at all. Any other shape (zero products have
the store yet AND more than one product shares the key, or — in
principle — more than one already does) is skipped and printed as
`Skipped (ambiguous ...)` rather than guessed at, same skip-over-guess
default used everywhere else in this pipeline. Verified against this
session's own picks post-cleanup: re-running is fully idempotent (0
inserted/replaced where already correctly applied) and correctly flags
the real remaining multi-variant collisions (`alemania|goalkeeper`,
`juventus|training`, `bayern|home`, `bayern|goalkeeper`) as ambiguous
instead of re-duplicating them.

**Rakuten store-name mismatch, caught immediately after applying**: used
"Santos Store"/"Inter Store"/"Cruzeiro Store"/"Shop Timão"/"Loja PST"
(spaced, readable names) when the catalog's actual established
convention (set when these stores were first onboarded) is the unspaced
`SantosStore`/`InterStore`/`CruzeiroStore`/`ShopTimao`/`LojaPST` — caused
5 fresh inserts with a brand-new store-name variant instead of replacing
the existing entries. Caught before commit by grepping both spellings'
counts; removed the 10 wrongly-named offer lines and reapplied with the
correct names (clean replaces, 0 inserts, as expected). **`ShopTimao`
(no diacritic, no space) vs `Shop Timão` (with diacritic) was already
inconsistent in the catalog before this pass** (1 pre-existing entry
each) — not fixed, since neither is clearly "the" canonical one and
picking wrong risks a second split; worth resolving explicitly next time
someone's looking at Corinthians data.

**eBay full pass (`ebay_mine_full.py`) hit near-total 429 rate-limiting
almost immediately this run** — by team 41/383, 500 of 508 log lines were
`429 Too many requests`, far earlier than the "partway through" pattern
documented in every previous full-pass entry above. Left running in the
background rather than killed (zero-cost to babysit, and the resume
support means any teams that do get through still land in the output
files), but did not wait on it to ship the rest of this pass — see commit
history for whether a follow-up eBay-only commit landed same day or the
picks got carried to the next daily pass instead.

## season_conflict is now auto-resolved-when-clean, not always a skip (2026-08-18)

**Behavior change, read before touching `split_picks.py`/`gen_new_teams.py`
again.** Every entry above this point in the doc describes `season_conflict`
as a dead end: `split_picks.py` finds a fresh pick whose season doesn't
match the catalog's existing product for that team+type, prints it, and
stops -- a human decides by hand whether to add it as a new product. That
required an explicit "go ahead and add these" from the user every time a
club's kit rolled over to a new season, which happens constantly (~15+
clubs at once during a real season-rollover wave, see the untouched
"large wave of clubs' 2026/27 kits are now live" note originally logged
right below this section). The user asked for this to stop requiring
manual sign-off going forward.

**What changed, concretely:**

1. `split_picks.py`'s `existing_products()` had a real bug worth fixing
   before wiring anything else to it: it kept `existing[key] = season`
   (one value) for a `team|type` key, but a key isn't unique to one
   product id (season/color/style variant splits, e.g.
   `liverpool-prematch-202526` vs `liverpool-prematch-red-202526`, or
   genuinely different-season siblings like `manutd-prematch-202627` vs
   `manutd-prematch-202526`, both real, both already on file). Whichever
   block happened to be LAST in file order silently overwrote the
   others, so a fresh pick could get misclassified as a conflict against
   the wrong season entirely. Confirmed real-world hits: `manutd|prematch`
   and `realmadrid|prematch` both already had their `-202627` sibling on
   file, but a fresh PlanetFoot 2026/27 pick was still printing as
   `season_conflict` against whichever *other*, older-season block got
   visited last. Fixed: `existing_products()` now returns every season
   seen for a key (a `set`), and `split()` checks `seasons_equivalent`
   against *any* of them, not just one. This matters more now than it
   used to, because misclassifying an already-covered season as a fresh
   conflict no longer just prints a stale log line -- it would generate a
   real duplicate product (see point 2).
2. `split_picks.py` now writes a third output file,
   `<picks>_CONFLICT.json`, in the exact same shape as `_NEW.json` (full
   pick dict per key: title/price/shipping/sizes/link/image), not just
   the old `(old_season, new_season, title)` summary tuple used for the
   printed log line. This means a season_conflict pick can be run through
   `gen_new_teams.py` exactly like a genuinely-new pick.
3. `gen_new_teams.py` now refuses to generate an id that already exists
   in `products.ts` (`existing_product_ids()`, checked before appending
   each block) -- printed as `SKIP (id already exists, would duplicate --
   check by hand)` instead of silently duplicating. This was always a
   latent gap (nothing stopped two picks from generating the same id even
   for ordinary new-product runs), but became worth actually fixing once
   `_CONFLICT.json` started feeding this same generator.

**The actual workflow now, per store, replacing step 4-5 of "Running a
full mining pass" above:**

```bash
python3 split_picks.py /tmp/picks.json
# -> picks_NEW.json (genuinely new team+type), picks_ADD.json (offer
#    refresh into an existing product), picks_CONFLICT.json (season
#    doesn't match anything on file for that team+type)

# Photo-verify picks_NEW.json AND picks_CONFLICT.json the SAME way --
# same standard as every other new-product candidate this file has ever
# documented: download the real image, look at it, check crest/brand/
# item-type, and for anything the false-positive classes above call out
# by name (national teams that don't redesign yearly, anniversary
# editions, kids/women's cuts, retro reissues, blank templates, wrong
# sport) cross-check against the existing product's own photo before
# trusting the season in the title. This step is NOT optional and NOT
# skippable just because the pipeline can now technically auto-generate
# the block -- "auto-resolve" means removing the human-approval gate
# for CLEAN cases, not removing the verification itself.

# Whatever survives verification in EITHER file goes through the same
# generator:
python3 gen_new_teams.py /tmp/picks_NEW.json StoreName EUR /tmp/new_blocks.ts
python3 gen_new_teams.py /tmp/picks_CONFLICT.json StoreName EUR /tmp/conflict_blocks.ts
# (two separate out_path files, or concatenate -- either way, insert
# both the same way as any other new-product batch)

# Whatever DOESN'T survive verification (ambiguous, ambiguous multi-store
# split, same-kit-relabeled false positive) stays skipped and logged for
# manual review, exactly like before -- this is the one case where
# "skip rather than guess" still applies unchanged.
```

**First real run under this new behavior (2026-08-18), applying the
season_conflict backlog this same doc had been logging as "left skipped"
for the past several passes**: 81 team+type season_conflict candidates
across 50 clubs, all re-verified fresh (re-fetched every relevant store's
feed rather than trusting the earlier skip-log) and photo-checked one by
one before generating anything.

- **72 confirmed genuine new-season products added.** Real photo evidence
  of an actual redesign (different colorway, different pattern, different
  sponsor-era print), not just a different year string in the title.
  Where a key had multiple stores independently listing the same fresh
  season, checked whether their photos agreed (merge into one product,
  multiple offers) or showed two genuinely different real releases (split
  into two products with a descriptive id suffix, same pattern as the
  pre-existing `liverpool-prematch-red-202526` split) -- found two more
  real instances of this: `juventus-goalkeeper-home-202627` vs
  `juventus-goalkeeper-away-202627` (AdidasES's "primera equipación"
  goalkeeper pick and AdidasPT's "Away Goalkeeper" pick are two distinct
  real jerseys, orange vs green, confirmed by photo -- titles said so
  too, just needed the photo to trust it), and
  `juventus-prematch-202627` (white/gold, SportIsGoodES+FR) vs
  `juventus-prematch-heritage-202627` (black/cream adidas Originals-style
  retro print, PlanetFoot only -- a real product, just a different design
  line than the standard prematch top).
- **6 confirmed false positives, caught before creating a duplicate**:
  `brasil-away`/`brasil-home`/`coreadelsur-away`/`haiti-home`/
  `paisesbajos-away` (all MysteryShirtClub) and `ghana-away`
  (FansJerseyHub) -- every one of these had a photo **pixel-identical**
  to the existing product's own stored photo (same crest position, same
  print, same collar), just re-titled with a different year range
  (MysteryShirtClub's `"2026-2027 <Team> ... Shirt"` template in
  particular looks like a generic label applied across its whole current
  stock, not a real season signal -- worth treating any MysteryShirtClub
  season_conflict pick for a national team with real suspicion going
  forward). Exactly the risk this doc's task instructions called out by
  name: national-team World Cup kits don't redesign on the yearly cycle
  clubs do, so a bare year bump in the title is much weaker evidence for
  a country than for a club.
- **2 skipped as genuinely ambiguous, not added**: `manutd|home`
  (AdidasPT's pick title literally says "Camisola **Curta**" -- Portuguese
  for "cropped" -- a fashion/cropped-cut variant, not the standard replica
  shirt this catalog otherwise lists under `home`; needs a human call on
  whether cropped items belong in the same `typeKey` at all) and
  `liverpool|home` (AdidasPT's only pick shows an unexpected burgundy/wine
  colorway for what Liverpool has always had as a plain red home -- not
  corroborated by any second store, so left for a second opinion rather
  than trusted on one source).
- **1 near-miss caught by cross-checking the existing block, not just the
  photo**: `astonvilla|training`'s AdidasES pick looked at first like a
  false conflict (bare "2025" vs "2025/26" notation on the existing
  product, same club, same type) -- but the existing
  `astonvilla-training-2025` block *already has its own, different*
  AdidasES offer (a long-sleeve "Tiro 25 Competition" top), and the fresh
  pick's photo is a visibly different garment (a paint-splash warm-up
  top). Same class as the already-documented
  `bayern-training`/`bayern-training-jacket`/`bayern-training-beige`
  three-way split: added as its own product
  (`astonvilla-training-warmup-202526`) instead of either merging into
  the existing block or dropping it. **Always check ALL existing offers
  on a candidate's team+type block, not just the season string, before
  deciding "same product, different label"** -- the season match alone
  isn't sufficient once a team+type key can carry more than one real
  design.
- 2 team+type keys (`manutd|prematch`, `realmadrid|prematch`) that
  appeared in the original skip-log turned out not to be real conflicts
  at all once `existing_products()`'s multi-season bug (point 1 above)
  was fixed -- PlanetFoot's fresh 2026/27 pick already matches the
  `-202627` sibling product that was sitting on file the whole time under
  a different, older-season block's shadow.

## Daily pass (2026-08-18) — applied the Aug-17 eBay kids+retro backlog, new false-positive class: country keys matching domestic clubs

The 06:07 cron run on 2026-08-18 identified but didn't finish applying
the previous day's completed `ebay_mine_full.py` output
(`current_picks.json` had already been applied via the 2026-08-17
"eBay full-catalog sweep" commit, but `kids_picks.json` — 170 entries —
and `retro_picks.json` — 3632 entries — were still sitting unapplied in
`/tmp/ebay_full_20260817/`). This pass applied both, then did a normal
incremental Awin (11 stores) + MysteryShirtClub pass.

**New regex fixes** (now in `EXCLUDE_RE`/`KIDS_EXCLUDE_RE` in
`extract.py` and `RETRO_EXCLUDE_RE` in `retro_extract.py` —
`personali[sz]ed|\btowel\b|\bblanket\b|\bcushion\b|\bpillow\b`):
- **"Personalized LIGA MX \<team\> Shirt 3D" unlicensed sublimation
  dropship reproductions** — the exact class flagged in earlier passes
  as "only 2 samples, too narrow to regex" (Club Tijuana, Pumas UNAM)
  turned out to be a real recurring seller pattern once the eBay kids+
  retro backlog was reviewed at volume: ~20 hits this pass alone
  spanning Club Tijuana, Pumas UNAM, Club León, Chivas Guadalajara,
  Cruz Azul, Tigres UANL, 100% of "personalized/personalised" matches
  in the whole 3800-entry batch were this pattern or the novelty class
  below — safe to generalize now.
- **Novelty items matching a jersey title but photographed as a towel/
  cushion/blanket** (Bournemouth "... Home Shirt Personalised Vintage
  Beach Towel", Brentford "... Personalised Retro Football Shirt Shaped
  Cushion", Brighton "... Personalised Fleece Blanket") — the exact
  false-positive class this project's standing instructions call out by
  name, first real hits caught.
- Also dropped by hand (not regexed, too store/listing-specific): 2
  New Era 9TWENTY baseball caps mislabeled "Third Jersey" in the kids
  batch (Vancouver Whitecaps, Orlando City — same class as the
  documented Vancouver Whitecaps cap from the 2026-08-17 pass, this
  seller does it repeatedly) and 1 "Sweden home" pick that was actually
  a Houston Dynamo (MLS) "Starting Lineup" branded T-shirt with no
  connection to Sweden at all.

**New false-positive class, not previously documented: a country/
national-team `TeamKey`'s picks can be dominated by DOMESTIC CLUB
listings that merely mention the country for context** (kit supplier
copy, league name, or just the seller's location tag), same root shape
as the already-documented India/Zambia domestic-club problem but far
larger in scope. Found by two methods used together — (1) cross-
checking every retro pick's title against every OTHER team's
`TEAM_PATTERNS` regex (catches the case where the contaminating club is
itself a tracked `TeamKey`), and (2) a "club-name-immediately-before-
the-country-name" heuristic (strip brand/condition/size noise words
from the text before the country name in the title; a real proper noun
left over is a tell) for the untracked-club case. Both are one-off
scripts, not wired into the standing pipeline (see below for why).
Confirmed by hand, real examples this pass:
- **escocia** (Scotland) — of ~43 retro picks, ~26 were actually
  Celtic/Rangers/Hibernian/Ross County/Partick Thistle/Clyde FC/Hearts
  of Midlothian/East Fife (Scottish clubs), not the national team.
- **inglaterra** (England) — 8 of 27 were Everton/Man City/Leicester/
  Bournemouth/Wolves/West Ham/Stoke City/Liverpool club listings.
- **turquia** (Turkey) — 9 of 18 were Fenerbahçe/Galatasaray/Göztepe/
  Kocaelispor/Adana Demirspor/Ankaragücü club listings.
- **qatar** — 8 of 11 were Qatar Airways-SPONSORED other clubs
  (Barcelona/PSG/Inter Milan) or World-Cup-host mentions on a different
  country's shirt (Mexico, USA/Pulisic) — only 3 were genuine bare
  "Qatar Home Jersey ... World Cup" items. **Near-miss caught while
  building the drop list**: a first pass wrote this key off as "all
  contamination" without checking the full per-team title list first —
  would have deleted 3 real Qatar NT products. Same near-miss happened
  for **finlandia** (1 bad pick — a Denmark shirt that also says "vs
  Finland" — almost got generalized to drop all 7, 6 of which are
  genuine Litmanen-era/"NATIONAL TEAM"-explicit Finland items). **Always
  print and read the full per-team pick list before writing a team off
  as "all contamination," even when every *flagged* sample looks bad** —
  the heuristic's own selection bias (it only flags picks matching the
  suspicious shape) means the un-flagged remainder can still be mostly
  genuine.
- Smaller confirmed hits (all hand-verified by title, several cross-
  checked by photo): ucrania/Dynamo Kyiv+Shakhtar+Karpaty Lviv+Metalurh
  Sobol+Nyva Ternopil, francia/Marseille+PSG, alemania/Schalke+Nürnberg,
  italia/Juventus+AC Milan+Chievo+Avellino, portugal/Porto+Juventus+AC
  Milan (Ronaldo/Leão playing for their CLUB, not the NT), sudafrica/
  Kaizer Chiefs (+2 stray England Confederations-Cup/World-Cup-host
  shirts), suecia/Djurgården+Helsingborgs+1 stray Beckham/England
  shirt, peru/8 different domestic clubs, israel/Maccabi Netanya+
  Maccabi Tel Aviv, plus one-off hits for arabiasaudita, argelia,
  belgica, bolivia, botswana, china, colombia, croacia, dinamarca,
  egipto, elsalvador, eslovenia, georgia (Atlanta United — the exact
  "Georgia/US state" collision this doc already flagged as a candidate
  to watch), gales, honduras, indonesia, iran, iraq, japon, myanmar,
  noruega, paisesbajos, paraguay, tailandia, uruguay, venezuela. ~200
  bad picks dropped total (of 3632 retro + 170 kids candidates).
- **Not generalized into the standing pipeline** — same call as the
  already-documented Jordan/Ukraine/India collisions: enumerable per
  team this time (unlike the fully generic "bare word collision" cases),
  so a per-team substring blocklist could be added if this recurs, but
  building it required the full cross-check + heuristic + hand-read
  pass above, not something worth running proactively on every store
  every day. If Scotland/England/Turkey/Qatar keep recurring, promoting
  their specific club lists to a real blocklist (like
  `manual_exclusions.py` but keyed on team+substring instead of URL)
  would be the next step.
- **jordania** continues to need its national-team-explicit whitelist
  (not blocklist) treatment already documented above — 12 more Nike-
  Jordan-brand PSG kits dropped this pass alone via the same rule.

**Post-insertion cleanup (mechanical, same playbook as every previous
large batch)**: the exact-duplicate-offer-URL scan came back with 236
hits — all bare-year-vs-full-range season-notation duplicates (e.g.
`italia-retro-2024-home` vs the pre-existing `italia-retro-202425-home`,
identical eBay URL under both), same class documented under "Adding a
team" above. Resolved 236/236 mechanically against a pre-batch snapshot
(whichever id already had the URL before this run keeps it; the other
copy — always a brand-new single-offer product `retro_gen.py` had just
generated — gets deleted). This also surfaced the **gender-merge bug
recurring for 6 more products** (5 already had a `-mens` sibling from
the 2026-08-12 fix — the new eBay men's offer just needed moving there
— but `dortmund-retro-202425-home` was a previously-undetected instance
with several non-women offers already sitting in a `women`-tagged block
before this pass ever started; split it into a new `dortmund-retro-
202425-home-mens` sibling). **Always re-run the WOMEN_SIGNAL_RE-vs-
men's-signal scan after any large retro insertion**, not just the
duplicate-URL one — they catch different things and both keep recurring.

**Awin (all 11 stores) + MysteryShirtClub**: normal incremental pass,
~1500 offers refreshed. 1 new product (`hamburg-home-202627` — Hamburg
had only 2 retro products, no current-season product at all before
this). Dropped 3 more Jordan-brand-PSG / Brazil-goalkeeper-named-Jordan
picks (FootStoreES ×2, FootStoreFR ×1) — same standing collision class.
**A large wave of clubs' 2026/27 kits are now live** (AC Milan, Bayern,
Valencia, Monaco, RC Lens, PSV, Marseille, LA Galaxy, and more, mostly
via PlanetFoot) showing up as `season_conflict` against the catalog's
current `2025/26` products — left skipped per the pipeline's standing
"skip rather than guess" default, since treating a full season/design
refresh as a same-product price update would be wrong and treating it
as a parallel new product for ~15+ teams at once is a bigger structural
change than a daily incremental pass should make unreviewed. Worth a
dedicated season-rollover pass if this keeps growing.

**Superseded later the same day**: this exact backlog (plus the rest of
the 81-candidate season_conflict list accumulated up to this point) was
the trigger for the "season_conflict is now auto-resolved-when-clean"
behavior change documented further up this file — see that section for
what actually happened to these teams (72 added as real new products, 6
false positives caught by photo, 2 left ambiguous) and the new standing
workflow going forward. The "left skipped" framing in the paragraph above
no longer describes current behavior.

**DAZN Canada** (Awin-approved per project notes, never checked before)
— confirmed it's purely a streaming subscription service with no
merchandise shop at all (checked its homepage HTML for any shop/store/
jersey/merch wording; found nothing but generic app-store links). No
feed to mine, nothing to add — same conclusion as Asics CL/Pro Soccer,
safe to stop re-checking this one too.

**Infra note**: hit the same "Bash tool fails on literally every command,
including `echo`" symptom documented under 2026-08-12/13 above, this
time with a real root cause found: `/tmp` quota (a tmpfs, per-session)
got exhausted by ~4GB of leftover duplicate feed CSVs from earlier
sessions that were never cleaned up (`/tmp/mine20260817/`,
`scratchpad/mining/0816/`, etc.) plus this session's own large feed
downloads. Freeing that space fixed it. **Clean up large feed CSVs from
the scratchpad after each store is done with them**, not just at the
very end — they're multi-hundred-MB each (FootStoreES/FR alone are
~300-360MB) and this pipeline fetches 11+ of them.

## Batched eBay mining (`ebay_mine_cycle.py`, 2026-08-20) — the full pass alone exhausts the daily quota

Confirmed twice now (2026-08-14, 2026-08-20) that a single `ebay_mine_full.py
all` run — ~4600+ Browse API calls for the full 385-team list — reliably eats
the whole day's rate limit on its own, usually ending in near-total 429s and
capturing few or zero picks. The 2026-08-20 case was made worse by several
same-day cloud-routine test runs sharing the same `EBAY_CLIENT_ID` (see
`project_ebay_full_mine_rate_limit` and `project_football_cult_github_routine_blocker`
in Claude's memory for the full incident writeup) — that specific cause won't
repeat now that the cloud routine is disabled, but the underlying "one full
pass ≈ one day's quota" math doesn't depend on that and would keep biting the
daily cron on its own eventually.

**Fix**: `ebay_mine_cycle.py` wraps `ebay_mine_full.py`'s own
`mine_current`/`mine_kids`/`mine_retro` functions (imports them directly, no
duplicated logic) and mines the team list in daily batches instead of all at
once:

```bash
cd scripts/catalog-mining
python3 -u ebay_mine_cycle.py /tmp/ebay_daily        # default batch size 60
python3 -u ebay_mine_cycle.py /tmp/ebay_daily 40      # explicit batch size
```

- Progress persists in `ebay_full_cycle_state.json` (next to the script —
  **commit it to the repo alongside `products.ts` every time it changes**, or
  the cycle position is lost and the next run just repeats the same teams).
- A team only counts "done" for the cycle if none of its queries hit a 429 —
  a team with genuinely zero real listings still gets a clean 200 and counts
  as done; a rate-limited team stays pending and gets retried in a later
  batch. (`EbayClient.rate_limited`, set in `ebay_mine.py`'s `search()` on a
  429 response, is what makes this distinction possible.)
- Stops early after 3 consecutive rate-limited teams in one run — no point
  burning through the rest of the batch on doomed requests once the quota's
  visibly gone for the day.
- Once every team in `TEAM_PATTERNS` is marked done, the next run starts a
  fresh cycle (clears the done list, bumps the cycle counter) — the sweep
  repeats indefinitely rather than stalling after the first full pass.
- Output files (`current_picks.json`/`kids_picks.json`/`retro_picks.json` in
  `<out_dir>`) accumulate the same way `ebay_mine_full.py`'s own resume
  support does — same downstream insertion paths (see the "Full eBay pass"
  section above), unchanged.

At batch size 60, a full 385-team cycle takes roughly a week of daily runs
(assuming no rate-limiting interference) — tested end-to-end on 2026-08-20
with a 15-team batch: 17 teams completed cleanly, zero 429s, 222 real
picks captured (dominated by retro, which keeps every distinct historic
season per team+type). `daily_scan.sh`'s prompt now calls this instead of
`ebay_mine_full.py all` for the daily pass.

**Real bug found applying the first real batch (2026-08-21)**: when checking
whether a retro pick's (team, type, season) already exists in `products.ts`,
matching on the `typeKey` field directly is wrong -- every retro product has
`typeKey: "retro"` literally (home/away/third only shows up in its `id`
suffix, e.g. `clubtijuana-retro-200910-home`). Comparing a pick's raw type
("home"/"away"/"third") against existing products' `typeKey` field always
mismatches for retro, so everything looks "new" and gets inserted as a
duplicate block -- caught via a dupe-id check (135+ collisions) before
committing, reverted, and fixed by matching on the full generated id
(`{team}-retro-{seasonSlug}-{type}`) instead. Of 165 raw retro picks that
batch, only 14 were genuinely new; 148 already existed as retro products
(116 of those were exact re-discoveries of an offer already on file, only 32
needed a new offer merged in) -- always check against existing full ids for
retro, never against typeKey.

## Daily pass (2026-08-22) -- season_conflict false positives are often exact duplicate offers hiding behind a season-notation mismatch

Ran the full daily pass: all 12 Awin stores (ProSoccer confirmed footwear-only
again, skipped), MysteryShirtClub, all 5 Rakuten Brazilian club feeds, and one
`ebay_mine_cycle.py` batch (60 teams, 137/385 done in cycle 1). 46 new products
added, 0 removed, `tsc`/dupe-id/build all clean.

**Recurring pattern found across FOUR independent sources this pass: a
`season_conflict` pick is frequently not a new season at all -- it's an
offer already sitting in the catalog, just re-scraped with a different season
notation than the one already on file.** Before generating a `season_conflict`
pick as a new product, check whether its exact offer URL already appears
somewhere in `products.ts` -- if it does, it's a duplicate-to-merge (route
through the normal add/replace path against the existing id), not a new
product. Confirmed hits this pass:
- **AdidasES**: `japon|home` (pick "26/27" vs catalog's `japon-home-2026`)
  and `lagalaxy|away` (pick "25/26" vs catalog's `lagalaxy-away-2025`) --
  both picks' exact URLs were already offers inside those existing blocks.
- **AdidasPT**: `lagalaxy|away` (same offer, same URL, picked again) and
  `celtic|training` -- both already on file.
- **BSTNIT**: `intermiami|third` (pick "2025" vs catalog's "2025/26") --
  same photo confirmed (just a different crop/angle), same real jersey.
- **MysteryShirtClub**: 5 hits -- `coreadelsur|away`, `haiti|home`,
  `brasil|away`, `brasil|home`, `paisesbajos|away`, all against MSC's own
  generic `"2026-2027 <Team>... Shirt"` template title (the exact
  already-documented false-positive class, confirmed again by pixel-identical
  image URL already on file).
- **eBay retro** (`ebay_mine_cycle.py`): of 209 raw retro picks, only 17 were
  genuinely new products; 190 already matched an existing full id
  (`{team}-retro-{season}-{type}`), and of those 44 needed a new store offer
  merged in (the rest, 146, were exact re-discoveries of an offer already on
  file -- same ratio as the 2026-08-21 entry above).

**New false-positive class confirmed, not just a one-off**: `pumasunam|third`
(current pick, "Custom LIGA MX Pumas UNAM 2026 Third Design 3D Shirt") and
`pumasunam|away|2023` (retro pick, "Custom Name - LIGA MX Pumas UNAM Shirt 3D
2023 - 2024") -- more hits of the already-documented unlicensed
Personalized/Custom/3D sublimation reproduction pattern, this time for a
team not previously seen with this exact issue. Dropped both.

**"Tiro 25 Competition" (adidas's training-template name) misread as season
"2025" -- recurring, not a one-off.** Two more hits this pass, both AdidasPT:
`juventus|training` and `newcastle|training`. Both are real, already-catalogued
training tops (same design already on file under `-202526`), just re-listed
with updated SKU/price under the same "Tiro 25" wording that `detect_season()`
reads as a bare year. Merged as offer replacements into the existing blocks by
hand rather than generating spurious new products -- this class (a product
line name that contains a plausible-looking year, distinct from the
"Como 1907"/"Salernitana 1919" team-name-embeds-a-year class already
documented) is worth a real fix in `detect_season()`/`is_old_season()` if a
third team hits it.

**Team name embeds a year, again -- new team hit by the "Como 1907" class**:
an eBay retro pick titled "Parma Calcio 1913 XL Home Jersey Puma BNWT Hernan
Crespo" generated id `parmacalcio-retro-1913-home` -- "1913" is Parma's own
founding year in the club's official name, not a season (the real jersey,
confirmed by photo -- Puma logo, Parmalat sponsor -- is from the late-1990s
Crespo era, roughly 1996-99, but the exact season can't be confidently
determined from the title alone). Dropped rather than guessing a season label;
`retro_extract.py`'s team-name-masking fix apparently doesn't cover this
team's pattern yet (parma's `TEAM_PATTERNS` regex likely doesn't include the
"1913" suffix the way `salernitana`'s was extended to `\bsalernitana\b(\s+1919)?`
-- same fix would apply here if this recurs).

**Two more country-key-matches-domestic-club false positives** (same class as
the India/Zambia and Scotland/England/Turkey/Qatar entries documented above):
`botswana|third|2021/22` was actually **Township Rollers** (a real Botswana
Premier League club, Stanbic Bank sponsor visible in the photo) and
`myanmar|home|2012` was actually **Yangon United** (a real Myanmar National
League club, airBagan sponsor visible) -- both dropped. A second Myanmar pick
this same pass (`myanmar|home|2018/19`, Warrix-branded, explicitly titled
"MYANMAR ... National Soccer Football Jersey" with a flag patch in the photo)
was confirmed genuine and kept -- a reminder that a country key hitting this
false-positive class once doesn't mean every pick for that key is bad; keep
checking each one by title wording + photo.

**Two new genuine season-redesign products confirmed by photo, not just a
title year bump**: `francia-away-2025` (a cream/beige Nike design with the
rooster crest, genuinely different from the already-catalogued mint-green
2026 World Cup away kit) and `paisesbajos-away-2025` (light blue with a black
lion crest and "oranje" collar tag, genuinely different from the catalogued
navy/orange 2026 World Cup away kit) -- both from FootStoreES, both real,
distinct Nike releases sold alongside the World Cup kit, not reissues of it.
Also 3 new Lazio 2026/27 products (home/away/goalkeeper, Mizuno-branded, real
crest) and a third genuine Bayern Munich prematch design
(`bayern-prematch-2025`, camo pattern, distinct from the two prematch designs
already on file) from PlanetFoot.

**FansJerseyHub: 20 `season_conflict` picks, all confirmed genuine by photo,
none were false positives this time** -- every one had the store's pick
season OLDER than the catalog's own (e.g. pick "2025/26" vs catalog's already
-202627 product), the reverse of the usual "new season just arrived" direction.
Spot-checked 7 by photo (Leeds away, West Ham away, El Salvador home, NYCFC
away, Bayern prematch) against the existing catalog image each time -- all
were genuinely different, real licensed jerseys (this store apparently
carries older-season/alternate-design stock alongside its newest listings),
not the same design re-titled. Generated as 20 new products.

## Daily pass (2026-09-10) -- a rugby shirt was already sitting in the catalog, and FansJerseyHub retro-titled-as-current

Ran the full daily pass: all 14 Awin feeds (`AWIN_FEED_URL_*` now includes
ProSoccer, ForumSport and **DecathlonIE**), MysteryShirtClub, the 5 Rakuten
Brazil stores, and two `ebay_mine_cycle.py` batches (cycle 1 finished with its
last 8 teams, so a second run opened cycle 2 at 60/385 -- the quota was
untouched, zero 429s across both). Soicos skipped: no `claude-in-chrome` in
this run, per the section below. 27 new products, `tsc`/dupe-id/build clean.

**A false positive that was already IN the catalog, not just in the picks.**
`escocia-home-202526`'s first offer (and therefore the product's photo and its
`brand: "macron"`) was a Scotland **rugby** shirt from SportIsGoodFR -- Macron,
thistle crest of Scottish Rugby, Arnold Clark sponsor. The product itself is
real (its other three offers are the genuine adidas SFA kit), so the fix was to
drop that one offer and set `brand: "adidas"`, not to delete the block. Found
only because this run's `escocia|home` + `escocia|away` 2026/27 picks from the
same store were the same rugby line -- **when a new pick turns out to be a
false positive, check whether an older one of the same class already made it
in**. Nothing in these titles says "rugby", so only `manual_exclusions.py`
catches them.

**FansJerseyHub sells retro reissues titled with the current season.** Both
`birminghamcity|home` and `|away` came through as "2026/27" but the photos are
mid-2000s Coral-sponsor Nike shirts (old template, collar); the real current
kit (Undefeated sponsor) was already on file. This is distinct from the
already-documented "store carries older-season stock" pattern -- here the
season string in the title is simply wrong, so `detect_season()` can't help.
Photo review is the only check that catches it.

**Other drops this pass** (all now in `manual_exclusions.py`): a Springbok
(South Africa rugby) sleeveless training vest under `sudafrica|training`; Forum
Sport's "Spyro porto camiseta portero", where "porto" is the Spyro goalkeeper
line's colourway name on a crestless black shirt; two Jordan-BRAND items (a PSG
training top, a Brasil goalkeeper shirt) landing on the `jordania` key; Inter
Store's "Camisa Internacional Basic" licensed casual tee; and two eBay Crvena
Zvezda "26-27" listings at $28.98 each with no brand in the title and the usual
grey-carpet dropship photo (real design and crest, but a real Macron Zvezda
shirt is ~EUR 75 -- same low-trust replica class as the Germany/Mexico/Albania
entries).

**DecathlonIE produced zero current picks, correctly.** Its licensed club
shirts (Bayern, Ajax, AC Milan, Leipzig, Real Madrid/Man Utd training) are all
still 24/25, which `analyze()` drops as an old season -- so the "sanity-check
the output line count before concluding a store has nothing" rule resolves to
a genuine zero here, not a wrong-column bug. Its feed is Awin-native with
`Fashion:size` and a `merchant_category` sport column (which is why `pick.py`'s
`sport_category_col` filter needed `"football"` added alongside `tbol`/
`utebol`/`soccer` -- an English-language feed never matches the others).

**eBay retro ratios held**: of 365 raw retro picks, 19 were genuinely new
products, 113 were new offers on an existing `{team}-retro-{season}-{type}` id,
and 233 were exact re-discoveries of an offer already on file. `ebay_check_stale.py`
deactivated 35 of 200 checked (17.5%, in line with the 18% first measured).

## Daily pass (2026-09-13) -- zero new products from every CSV feed, and the eBay stale rate doubled

All 14 Awin feeds + MysteryShirtClub + the 5 Rakuten Brazil stores produced
**zero** new products this pass -- every `_NEW.json` came back empty. That is a
genuine zero, not a wrong-column bug: the 2026-09-11 pass added 134 new
products and 09-12 ran too, so the feeds had already been drained. What they
did produce was 172 new *offers* on products already on file, almost all of
them via `resolve_ambiguous.py` rather than `refresh.py` -- when a team+type
has both a 25/26 and a 26/27 product, `refresh.py` skips as ambiguous and only
the season-match resolver places the offer. **Run `resolve_ambiguous.py` after
`refresh.py` for every store**, not just when refresh reports skips; it
accounted for 172 of the 175 offers added from the CSV feeds this pass.

`season_conflict` was again almost entirely notation noise: 9 of the 10
CSV-feed conflicts were the *identical* offer already on file (same deep link,
same image), confirmed by substring-matching the pick's link and image URL
against `products.ts` -- a cheaper check than comparing store+price by hand and
it catches the case where the price also moved. The 10th (Inter Store's
`internacional|home` 25/26 against the `202627` on file) is the store carrying
older stock, skipped.

**`ebay_check_stale.py` deactivated 66 of 200 (33%)** -- roughly double the
11-18% measured on every previous run. Nothing about the script changed; this
batch (cursor 1500-1700) simply sat on older mined offers. Worth watching: if
it stays at this level the catalog is aging out faster than one 200/day batch
can re-check it (6279 products means a full sweep takes ~5 weeks).

**Collision scan: 19 of 66 flagged hits were real misattributions (29%)**, well
above the "roughly one in eight" the 2026-09-11 note estimated -- because this
batch was heavy on national teams whose name collides with a domestic club:
Fenerbahçe/Beşiktaş under `turquia` (5), Swansea City under `gales` (2),
Kawasaki Frontale under `japon`, Shakhtar under `ucrania`, Jamaica under
`ajax`, Italy under `lazio`, Leeds under `bournemouth`, England under `suecia`,
Juventus under `torino`, Chivas under `mexico`. And two in the *other*
direction: "Newcastle United Jets" is an Australian A-League club, so one
listing got filed under both `newcastle` (the English club) and `australia`
(the national team) -- neither is right. The keepers were the documented
filler-name cases (Basel/Switzerland, PSG/Qatar Airways as the sponsor,
Peñarol/Uruguay, Grêmio/Brazil, "Gremio ... #11 Everton Cebolinha" where
Everton is the player).

**The $28.98 dropship rule needs its current-season scope enforced in both
directions.** 10 current/kids picks at a flat $28.98 with no brand in the title
were dropped as usual -- but 20 *retro* picks at exactly the same price were
**kept**, because a $28.98 retro reissue is ordinary pricing for that product
class (already noted 2026-09-11 with the Heidenheim example). Screening retro
on price alone would have thrown away 20 real products.

**Another "retro titled as current", this time on eBay.** `chelsea|home` came
through as "Nike Chelsea Football Club Home Kit 2026-2027 ... Authentic EPL"
but the photo is a sponsorless plain-blue shirt on an old template -- the same
class as FansJerseyHub's Birmingham City listings (2026-09-10), so it is not
store-specific. Dropped. Photo review remains the only check that catches it.

## Daily pass (2026-09-15) -- two store-name spellings for one merchant let stale offers pile up

All 14 Awin feeds + MysteryShirtClub + the 5 Rakuten Brazil stores produced
**zero** new products again (third pass in a row, same as 09-13 and 09-14 --
the CSV feeds stay drained). eBay's `ebay_mine_cycle.py` closed cycle 2 with
its last 25 teams (385/385); next run starts cycle 3. Soicos skipped again --
no `claude-in-chrome` in this run. 8 new products, all photo-verified.

**Real bug: `"Forum Sport"` and `"ForumSport"` are the same merchant under two
spellings, and `refresh.py` keys offers by store name.** So every daily run
updated the `ForumSport` offer and left the `Forum Sport` one sitting beside it
with a stale price -- the same deep link twice on one product card, two
different prices. 73 exact-URL duplicates had accumulated this way. Deleted the
older-spelling copy of each. **A merchant that appears under two spellings is
invisible to every dedup check we run** (the duplicate-offer-URL scan only
flags it once BOTH copies exist, by which point the stale one has already been
served); the durable fix is to never introduce a second spelling, and the
existing `grep -o 'store: "[^"]*"' | sort | uniq -c` sanity check is what
surfaces one -- run it when onboarding a store. `ComoFC`/`ComoFCShop` and
`DeporteOutlet`/`DeporteOutletES` are the same split, still unmerged (those two
never collided on a URL, so no stale offers yet -- but they will).

One of the 73 was a misfiled product, not just a stale price:
`dortmund-third-202526`'s only offer was a listing titled "26/27" that already
lived on `dortmund-third-202627`. Removing it leaves that id with an empty
`offers: []`. Left in place rather than deleted -- ids are favourite-bearing
(see "Product id stability"), and the render path is the same one 291 products
with every-offer-out-of-stock already take (`useBestOfferForCountry` filters,
`ProductCard` uses `?.`), so an empty array degrades to a card with no price,
not a crash.

**"Retro titled as current" hit three different sources in one pass** -- it is
now the most common false positive here, and photo review is still the only
thing that catches it:
- **AdidasES `chile|home`, "Camiseta primera equipacion Chile 93/94", EUR 110** --
  an adidas Originals heritage reissue. Caught by the README's own
  bare-2-digit-suffix grep over raw picks; adidas's own image filename
  (`Chile_93-94_Rojo_JN3716`) confirms it.
- **eBay `columbuscrew|home`, "Adidas Columbus Crew 26/27 Authentic"** -- the
  photo is pixel-for-pixel the shirt already on file as
  `columbuscrew-retro-202223-home` (same jacquard, same "23" jock tag).
  **Comparing a suspicious "new season" pick against the team's existing retro
  products by photo is a cheap check and worked immediately here.**
- **eBay kids `nyredbulls|away`** -- adidas style DN2956, Climalite branding
  (discontinued ~2019). `gen_kids_teams.py` hardcodes `season: "2026"` for every
  kids block, so an 8-year-old shirt would have been filed as current with no
  season signal to contradict it. Kids picks need the same photo check as
  current picks precisely because the season field carries no information.

**All 10 CSV-feed `season_conflict`s were noise**, the documented ratio holding:
9 had their exact link AND image already in `products.ts` (Tiro 25 Competition
x3, MSC's generic `2026-2027 <Team> Shirt` template x4, BSTN Inter Miami,
ForumSport Alaves). The 10th (InterStore `internacional|home` 25/26 vs the
`202627` on file) is the same older-stock skip taken on 09-13.

**Collision scan: 6 flagged, 0 real** (vs 29% on 09-13). All filler-name
keepers: three AS Saint-Etienne picks flagged `asse` vs `stetienne` (the known
duplicate-key-for-one-club case), "Wydad Athletic Club" vs Athletic Bilbao, and
"GENOA ITALY" vs the Italy national team. The 09-13 spike really was that
batch being national-team-heavy, not a regression in the miner.

**`ebay_check_stale.py` back to 18 of 200 (9%)**, from 33% on 09-13 -- so that
spike was one old cursor range, not the catalog aging out faster than one
200/day batch can re-check it. No action needed.

**Rakuten FTP truncates every file, deterministically.** All 5 feeds download
1-2% short of the size the server's own `SIZE` reports (curl exits 18, python
`ftplib` short-reads to the identical byte count on every retry), so the gzip
tail and the `TRL` line are missing. Worked around by decompressing with
`zlib.decompressobj` (which yields everything up to the truncation), dropping
the final partial line, and re-gzipping -- ~1% of each store's rows are lost
that way, which for these small catalogs is a handful of products. Plain
`gzip.open`/`gzip -t` both reject the file outright, so a future run that
silently produces zero Rakuten picks should check this first.

## Soicos (Nike CL/AR, Puma AR) — needs a real browser, not headless Playwright (2026-08-31)

A new affiliate network, separate from Awin/eBay/Rakuten. Approved
programs so far: **Nike (CL)** (pid 14271), **Nike (AR)** (pid 14661),
**Puma (AR)** (pid 14084) — all under one Soicos account (aid 56058).
Check `soicos.com/publisher/programs` (search the site name) for any
newly-approved ones; program IDs show up in the "Programa" dropdown at
`soicos.com/publisher/tool_box/deeplinks`.

**This is fundamentally different from every other source in this repo
and does not fit the CSV-feed pattern:**

- Soicos itself has **no product feed** (CSV/XML/API). Every "tool" in
  its dashboard (Home, Deeplink, Coupons, even the one literally named
  "Feed") is a tracked marketing *link* to a page on the store's own
  site, not a machine-readable catalog. Confirmed by generating one and
  following it — it 302-redirects to the store's normal homepage/offers
  page, nothing more.
- **Nike.cl and nike.com.ar block headless browser automation outright**
  (Cloudflare "Attention Required!" challenge page) — confirmed by
  pointing plain `playwright-core` (chromium, headless, no stealth) at
  both directly. A real browser (this repo's `claude-in-chrome` MCP
  tool, i.e. an actual Chrome instance with the extension, not a
  scripted one) loads them fine — Cloudflare's bot detection is
  specifically flagging headless/automated fingerprints, not blocking
  by IP or user-agent string.
- Net effect: **this can't run unattended inside `daily_scan.sh`'s
  headless `claude -p` invocation unless that invocation has
  `claude-in-chrome` available** (i.e. real Chrome, with the extension,
  actually running on the Mini PC when cron fires). If it does, the
  same manual process below can in principle be repeated by that run.
  If it doesn't, this needs an interactive session instead — don't
  spend time trying to make plain Playwright work here again, it won't
  get past Cloudflare no matter how it's configured.

### The actual process (done by hand once, 2026-08-31, via claude-in-chrome)

1. **Find products via the store's own category/search pages**, not
   Soicos. Nike CL has a stable category page for national teams at
   `nike.cl/federaciones` (54 products at the time, real photos/prices/
   sizes, normal pagination). Nike AR (VTEX-based like CL, but a
   different storefront) doesn't have that same route — its in-page
   search overlay works instead (click the search icon, click the now-
   visible input, type, wait ~1.5s — the overlay is flaky about landing
   typed text if you interact with it too fast or in the wrong order,
   just retake a screenshot and retry the click+type if the box comes
   back empty). Puma AR (`ar.puma.com`, not VTEX) has an ordinary
   `/search?q=...` route that works directly.
2. **Cross-reference every candidate against what's already in
   `products.ts` by Nike/Puma style code** (e.g. `IB5290-100`) before
   treating it as a new product — Nike in particular reuses the exact
   same style code across every country storefront for the same
   physical jersey (confirmed: CL and AR both sell `IB5290-100`
   "Inglaterra local 2026 Stadium" at the identical style code). Use
   `existing_products()` from `split_picks.py` to check `team|type` ->
   season(s) on file, then grep for the style code inside that
   product's existing offers (visible in other stores' image/URL
   strings) to confirm it's the same jersey before adding a plain
   add-offer. A season/style mismatch means it needs the
   `season_conflict` new-product path instead — don't force it into an
   existing block.
3. **Extract price/sizes/image per product directly from its PDP**, not
   from list/search cards (cards are frequently missing real size
   availability). `document.querySelector('meta[property="og:image"]')`
   via the `javascript_tool` gives a clean, query-string-free image URL
   fast; sizes need a screenshot (grey/struck-through button = sold
   out) since neither `.disabled` nor `aria-disabled` reliably reflects
   it in either storefront's markup.
4. **Generate the affiliate link through Soicos' own Deeplinks tool**
   (`soicos.com/publisher/tool_box/deeplinks` — pick the program, paste
   the real product URLs one per line, click Generar). The resulting
   links follow a flat, reconstructable pattern once you've seen one:
   `https://ad.soicos.com/sclick?aid=56058&pid=<program_id>&dl=<url-
   encoded target URL>` — so once you know the pid for a program, you
   can build these directly with `urllib.parse.quote` instead of
   re-running the tool per batch. **Verify at least one with `curl -sI`
   before trusting the pattern for the rest** (expect a `302` with a
   `location:` header pointing at the real product, tagged with
   `utm_source=soicos`).
5. **Nike (AR) links geo-check the visitor's country** — resolving one
   from this repo's own (non-Argentine) network returned an HTML page
   titled "Campaña no válida para tu país de residencia" (200, not the
   expected 302) instead of redirecting. Nike (CL)'s links didn't show
   this behavior from the same network. Real site visitors clicking
   from Argentina should be unaffected (that's the whole target
   audience), but this means an AR-based curl/redirect check from
   outside Argentina will always look "broken" even when it isn't —
   don't treat that as a bug to chase without first confirming from an
   AR vantage point.

**Boots too (2026-10-09):** every Nike CL/AR and Puma AR offer in ANY section must be stored as the Soicos link, not the direct store URL (`soicosLink()` in `src/lib/goOut.ts` builds it; `scripts/fixes/tanda2_soicos_boots.mts` rewrites existing data idempotently; `/go/` also wraps any direct link it still finds).

### What's done vs. still open

- **Nike (CL): 7 add-offers** (Brasil home + goalkeeper, Inglaterra
  home + away, Francia home, Uruguay home, Países Bajos home) — all
  matched to existing `-2026` season products via style code. Store
  name `NikeCL`, currency `CLP`.
- **Nike (AR): the identical 7 products**, same style codes, confirmed
  separately on nike.com.ar. Store name `NikeAR`, currency `ARS`.
- **Puma (AR): 2 new products** for Independiente (`teamKey:
  "independiente"`) — `independiente-away-202627` (`Camiseta
  Alternativa CAI 26/27`, a real season/sponsor change vs. the existing
  2025 away offer, which was itself already dead/`inStock:false`) and
  `independiente-third-202627` (`Camiseta Tercer Conjunto CAI`, no
  `independiente|third` product existed before this). Both reuse the
  team's existing `colorHex`/`colorHexSecondary` rather than the
  specific kit's own colors — matches the established convention (see
  e.g. Brasil's home/away/goalkeeper all sharing one colorHex despite
  being yellow/navy/green). Store name `PumaAR`, currency `ARS`. Puma
  AR's deeplinks redirect via client-side JS
  (`window.location.href`) rather than an HTTP 302 like Nike's do —
  `curl -I` alone shows a bare 200 that looks broken; read the response
  body to see the real redirect target and tracking params. No country
  geo-check observed on these links (unlike Nike AR's).
  The home replica jersey didn't turn up anywhere on `ar.puma.com`
  (checked the dedicated Independiente collection page and a ~78-result
  general search) — not blocking, since `independiente-home-2025`
  already has a real, in-stock eBay offer. May be worth checking again
  later in case Puma AR lists it eventually.
- Both Nike storefronts and Puma AR sell plenty more than this one
  batch — check for other Argentine clubs Puma actually sponsors
  (Independiente was found via its home-page hero banner, not a
  systematic search) and for more national teams' away kits on Nike
  before assuming there's nothing else there. This pass covered one
  category page's worth by hand on each site, not everything available.

### Refresh + 7-day expiry (2026-12-11)

The 141 Soicos offers (16 jerseys in products.ts, 125 boots in boots.ts) had not been refreshed since
~08-31: every daily scan logged "Soicos skipped" because the scan has no
Chrome. ar.puma.com also started requiring `?color=XX` on `/pd/...` URLs
(502 without it, even in a real browser), so every Puma link was broken.

- **Refresh (interactive session with claude-in-chrome, ~5 min):** from a
  nike.cl / nike.com.ar tab, call the store's own VTEX API from the page
  (`/api/catalog_system/pub/products/search/<slug>/p`, fallback
  `?ft=<style code>`). From an ar.puma.com tab, fetch
  `/pd/x/<id>.html?color=<cc>` (`cc` comes from the imageUrl path
  `/global/<id>/<cc>/`) and read the JSON-LD plus the `orderable` variants.
  Save as `{"NikeCL": {code: 0|[moved_path|0, "S|M", price]}, "NikeAR": {...},
  "PumaAR": {id: 0|[canonical_path, price, "S|M"]}}` (0 = gone), then run
  `python3 soicos_apply.py data.json --apply`. It updates price/sizes/stock/url
  on the jerseys, drops sold-out boot offers (and fichas left empty), and
  stamps `SOICOS_VERIFIED` in boots.ts.
- **Expiry (daily, no browser needed), one date per store since 2026-12-28:** if a
  store's date in `SOICOS_VERIFIED` is more than 7 days old, refresh_offers.py marks
  its jersey lines `inStock: false`, boots.ts stops publishing its boots
  (`.flatMap(soicosFresh)`, written by refresh_boots.py,
  which had silently dropped this rule from 12-12 to 12-28) and seo_redirects.py
  redirects their pages until they return. soicos_apply.py only stamps a store
  whose offers were ALL read. That way stock we
  can't verify is never shown. From day 5 onwards refresh_offers prints
  `AVISO soicos`.
- Don't try curl/Playwright again: nike = Cloudflare 403, puma = 502.

## Daily pass (2026-09-11) -- Awin `pclick.php?p=` ids are not stable, and eBay files club shirts under national-team keys

Ran the full daily pass: all 14 Awin feeds, MysteryShirtClub, the 5 Rakuten
Brazil stores, and two `ebay_mine_cycle.py` batches (cycle 2 now 180/385, zero
429s across both runs). Soicos skipped again -- no `claude-in-chrome` in this
run. 134 new products, `tsc`/dupe-id/duplicate-offer-URL/build all clean.

**A link blocklist does not hold an Awin FEED item down.** All three items
blocklisted on 2026-09-10 came straight back today as "new products": the
Springbok sleeveless vest under `sudafrica|training`, the crestless "Spyro
porto" goalkeeper shirt under `porto|goalkeeper`, and two Jordan-brand items
under `jordania`. Their `pclick.php?p=<id>` deep links had simply moved
(`p=45800189009` -> `...010`, `p=30043170455` -> `...457`), so
`is_manually_excluded` never matched. eBay item ids are permanent and were
never affected -- this is specific to Awin feeds. Three fixes, all root-cause:

- `is_manually_excluded(*links)` now takes several URLs, and every call site
  passes the **image URL** alongside the deep link. Image URLs carry a stable
  manufacturer style code or product slug (`nike_if3900-417_04.webp`,
  `if3900-741-maillot-gardien-bresil-jordan-...`), so blocklist the style code
  rather than the tracking id. Match is case-insensitive.
- `sin mangas|sleeveless|sans manches` and `\bspyro\b` added to `EXCLUDE_RE`
  and `KIDS_EXCLUDE_RE`. **A recurring feed false positive needs a text rule,
  not a blocklist entry** -- blocklist is only for genuinely one-off listings.
- `match_team()` (new, in `extract.py`, used by `analyze`, `analyze_kids` and
  `retro_extract`): `jordania` now yields to any other team named in the same
  title, because "Jordan" is Nike's football BRAND as well as the country. A
  real Jordan national-team listing never names a second team ("2026-2027
  Jordan Home Shirt" -> still `jordania`); the brand collisions always do
  ("PSG ... Strike Jordan" -> `psg`, "Maillot Gardien Brasil Jordan" ->
  `brasil`). Only jordania titles pay the extra scan, so there's no cost
  elsewhere. Verified against all three real titles before and after.

The Jordan x Brasil collab then re-landed on `brasil|goalkeeper` -- it's a
lifestyle shirt (mesh panels, a big "23"), not the CBF goalkeeper kit -- and
is blocklisted by its Nike style code `if3900`, which covers both colourways
at every store carrying it. That is the pattern to copy for future feed
false positives.

**New false-positive class: eBay files another club's shirt under a national
team.** eBay's Browse search is keyword-relevance and `mine_current`/
`mine_retro` only check that the QUERIED team's pattern matches the title --
never that some other team's pattern matches it better. So "Germany third
soccer jersey" returns "FC Schalke 04 Germany 2021/22 ... Third Kit", and it
gets filed as a Germany retro kit. This is systematic, not occasional: **48 of
this batch's picks** were affected, almost all of them `espana|third` /
`inglaterra|third` / `italia|third` / `francia|third` / `portugal|third`
(Barcelona, Man City, Juventus, AC Milan, FC Porto...), plus PSG under
`jordania` again and Nacional under `uruguay`.

`team_collision_scan.py <ebay_out_dir>` flags these: another `TEAM_PATTERNS`
entry matching a substring at least as long as the queried team's match.
**Run it on every eBay batch and review the hits by hand** -- it is
deliberately NOT wired into the miner as an auto-drop, because roughly one
hit in eight is a legitimate pick where the queried team really is the
subject and the other name is filler: a club shirt whose title also names
its country ("Fc Basel ... Switzerland Soccer", "Burnley FC ... England",
"Parma Calcio ... Italy"), a World Cup shirt naming the host ("France 2006
Zidane ... World Cup Germany"), or a seller padding with the player's club
("Croatia Luka Modric ... shirt real madrid"). No mechanical rule separated
those from the real misattributions; reading the title did.

**`stetienne` and `asse` are duplicate team keys for the same club** (AS
Saint-Étienne), and the catalog already carries both -- `asse-retro-200910-
away` *and* `stetienne-retro-200910-away`, same for `201516-away` and
`202324-home`. Today's `stetienne` picks were dropped as duplicates of the
`asse` products rather than adding more. Merging the two keys means deleting
product ids, which favourites depend on (see "Product id stability" above),
so it is left alone pending a decision.

**Low-trust dropship listings, 2026-09-11 batch** (blocklisted by eBay item
id): a flat $28.98 for a current-season licensed shirt, no brand in the
title, seller's house mannequin-against-patterned-wall photo -- Schalke 04
third 26/27, EC Bahia away, Cagliari home 26/27, Bosnia away. Note the price
test is specific to CURRENT-season stock: $29.99 for a 2024/25 Heidenheim
retro shirt is ordinary and was kept. Also dropped: a "Custom LIGA MX Pumas
UNAM 2026 Third Design 3D Shirt" (flat render, the `personalized`-family
rule missed "Custom"), an El Salvador "home" that is a plain blue polo with
"ES" printed on it and no crest or brand, and a "Spain Lamine Yamal #19"
with no adidas mark and a design that isn't Spain's real 2026 kit.

**`season_conflict` was again mostly notation noise.** Of 13 conflicts across
all stores, 9 were the same offer already on file (identical store, identical
price -- Newcastle/Juventus training, Alavés away, and three Mystery Shirt
Club national teams), 2 were the same kit under a different season string
(St. Louis City's "Tina Turner" away, Brasil's pre-match -- confirmed by
comparing photos and by Nike style code `IH1662-369`), and only 2 were real:
Schalke 04's 2026/27 home and Netherlands' 2026 away (a genuinely different
kit from the blue `paisesbajos-away-2025` on file -- the store's own
description confirms "2026/27 Nike Away"). The Netherlands product was filed
as `paisesbajos-away-2026`, matching what every other Mystery Shirt Club
"2026-2027 <country> Shirt" pick already became in this catalog.

`retro_offer_merge.py` (new) merges eBay retro picks into retro products that
already exist -- `refresh.py` can't, since it keys on teamKey+typeKey and
every retro product's typeKey is literally "retro". Of 668 retro picks: 128
new products, 178 new/updated offers on existing ids, 362 exact
re-discoveries. `ebay_check_stale.py` deactivated 22 of 200 checked (11%).

## Daily pass (2026-09-16) -- the other two double-spelling merchants, and a player name filed as a club

All 14 Awin feeds + MysteryShirtClub + the 5 Rakuten Brazil stores + one
`ebay_mine_cycle.py` batch (cycle 3 opened, 60/385, zero 429s). Soicos skipped
again -- no `claude-in-chrome`. 19 new products, all photo-verified;
`tsc`/dupe-id/duplicate-offer-URL/build all clean.

**Fixed the two double-spelling merchants the 09-15 note predicted would
collide, plus a third consequence nobody had noticed.** `"DeporteOutletES"`
(9) vs `"DeporteOutlet"` (12) and `"ComoFC"` (6) vs `"ComoFCShop"` (8) were
each one merchant under two spellings (confirmed identical `awinmid` on every
offer), same as `"Forum Sport"`/`"ForumSport"` -- which still had 9 stragglers
left after 09-15 cleaned only the URL-colliding ones. All three normalized to
one spelling. **The consequence beyond stale prices: `storeShipping` in
`products.ts` is keyed by store name and only registers `ComoFCShop`, so the 6
offers spelled `ComoFC` hit the `if (!shipping) return true` default and were
being shown as "ships everywhere" -- which that store explicitly does not.**
A second spelling is not just a dedup problem, it silently drops the store out
of every by-name lookup in `src/`. When onboarding a store, grep the store name
against `storeShipping` too, not just against `products.ts`.

**`sort | uniq -c` hides this bug in a UTF-8 locale.** The standing sanity
check `grep -o 'store: "[^"]*"' | sort | uniq -c` printed `"ForumSport"` on
*nine separate lines* with different counts, because the default locale's
collation treats `"Forum Sport"` and `"ForumSport"` as equal and interleaves
them, and `uniq` only collapses *adjacent* duplicates. `sort -u` is worse -- it
drops the second spelling entirely, so the check reports one clean name.
**Run it as `LC_ALL=C sort`**, which is what actually surfaced all three pairs.

**Also removed 48 exact-duplicate offers** (same store AND same URL twice
inside one product block): 42 pre-existing (38 eBay, 3 SantosStore, 1 Amazon)
and 6 created this run by `refresh.py` and `resolve_ambiguous.py` both placing
the same ForumSport offer on the same national-team product. Worth re-running
that dedup after every pass, not just when a rename happens.

**`team_collision_scan.py` earned its keep: 3 of 11 flagged retro picks were
Boca Juniors shirts filed under `palermo` -- because Martín Palermo is the
player.** A player surname that is also a tracked club name is a collision
class the scan catches and nothing else does. All three keys already existed as
products from an earlier run (`palermo-retro-2010-away`, `-200405-away`,
`-201011-away`), each with the misattributed listing as its *only* offer, so
this pass had merely re-replaced a wrong offer with another wrong one. Deleted
all three blocks outright with **no** `PRODUCT_ID_ALIASES` entry, per "Product
id stability" -- wrong-team products have no legitimate successor. The other 8
flags were the documented filler-name keepers ("WATFORD ENGLAND ..." x7,
"Reading FC ... England"). **When a collision flag turns out real, check
whether the same key already made it into the catalog on a previous run** --
same lesson as the 09-10 rugby shirt, and it was true here 3 times out of 3.

**`ebay_check_stale.py` deactivated 106 of 200 (53%)**, well past the 33% spike
of 09-13 and the 9-18% norm. Verified it is not a script fault before trusting
it: `is_dead()` only returns `True` on a literal HTTP 404 from eBay's item API;
429 and any network error return `None` and deactivate nothing. Cursor range
2100-2300 is heavy on national teams (Thailand, Uzbekistan, Vietnam, El
Salvador, Guatemala, Romania, Georgia, Mali, Zambia, Saudi Arabia) -- the same
"one old cursor range" explanation as 09-13, not the catalog aging out faster.

**`refresh_boots.py` reads UPPERCASE feed filenames** (`ADIDAS_ES.csv`,
`FOOTSTORE_ES.csv`, ...) while the jersey pipeline in this README downloads
whatever case you choose. Downloading to lowercase leaves `mine_boots.py`
silently reading whatever stale uppercase files are left in `/tmp/feeds` from a
previous day -- it does not error, it just mines old prices. Hard-link
lowercase to uppercase (`ln -f`) after downloading, or download to uppercase.

**Rakuten FTP needs a fresh connection per file.** Beyond the documented
deterministic truncation, the first timeout poisons the whole session: after
`InterStore` timed out mid-transfer, the next three `RETR`s returned
`error_reply` with 0 bytes and the workaround happily wrote three empty feeds.
Reconnect per MID and keep the largest of a few attempts.

**Season-conflict noise ratio held at 9 of 12**, all confirmed by matching the
pick's exact link AND decoded image tail against `products.ts`. **Match on the
decoded image URL, not the raw one** -- productserve-hosted images all share
the same `https://images2.productserve.com/?w=200&h=200&...&url=` prefix, so a
naive "first 80 chars" substring check reports a match for every single one.
Pull the real URL out of the `url=` query param first.

The 3 real conflicts: ForumSport `chelsea|prematch` and `intermilan|third`
26/27 (both genuine new seasons -- photos are the BingX cloud-print pre-match
and the Betsson camo third, visibly different from the 25/26 blocks on file),
and InterStore `internacional|home` 25/26, the same older-stock skip taken on
09-13 and 09-15.

**Kids picks: 1 of 2 dropped, same class as the 09-15 NY Red Bulls one.**
`southampton|home` was an Under Armour shirt with a Virgin Media sponsor --
2018/19 -- and `gen_kids_teams.py` hardcodes `season: "2026"`. The other
(`alhilal|home`) was real and current but its product already carried the same
listing at the identical price in a different youth size; skipped rather than
adding a near-duplicate offer.

**DecathlonIE produced a genuine zero again**, checked rather than assumed: its
1201 jersey-titled rows yield 19 team matches, all either 23/24-24/25 licensed
stock (correctly dropped as old) or Decathlon's own FF100/FF500 unlicensed
generic supporter tees. Note its feed no longer has the `Fashion:size` column
this README recorded on 09-10 -- it has `size_stock_status`, empty on every
row. ProSoccer footwear-only as always.

## Daily pass (2026-09-17) -- `teamNames` moved out of products.ts, and one club under two team keys

All 14 Awin feeds + the 5 Rakuten Brazil stores + one `ebay_mine_cycle.py` batch
(cycle 3 at 120/385, 60 teams completed, **zero 429s**). Soicos skipped again --
no `claude-in-chrome`. Umbro (MID 41001) still absent from the Rakuten FTP
listing, skipped per instructions. 8 new products, all photo-verified;
`tsc`/dupe-id/duplicate-offer-URL/build all clean.

**`ebay_mine_cycle.py` crashed on its first call of the day** with
`AttributeError: 'NoneType' object has no attribute 'group'` in
`ebay_mine.py`'s `get_team_en_names()`. Cause: commit 9d23d8d (2026-09-16, "
ProductCard sigue arrastrando el catálogo entero al cliente") moved `teamNames`,
`storeShipping` and `typeNames` out of `src/data/products.ts` into
`src/lib/productMeta.ts`, and that function regexes `teamNames` straight out of
the file it's pointed at. Fixed `TEAM_EN_PATH` to point at `productMeta.ts`
(385 names back). **`apply_batch.py` had the same latent break** -- its
`teamNames` anchor `assert` would have fired the next time a new team batch was
wired in; it now reads/writes `productMeta.ts` for that one table and
`products.ts` for the other four. **When a `src/` refactor relocates a table
this tooling parses, grep `scripts/` for the table name** -- four of the six
tables stayed put, which is exactly why this was easy to miss.

**`stetienne` and `asse` were two TeamKey entries for the same real club**
(AS Saint-Étienne), with overlapping `TEAM_PATTERNS` regexes -- `"stetienne":
r"saint.?[eé]tienne"` and `"asse": r"\basse\b|saint-[ée]tienne|..."` both match
the same titles, so each mining run filed the club's shirts under whichever key
won, splitting one club across two catalog pages. 8 products under `stetienne`,
7 under `asse`, **4 of them exact duplicate pairs** (`home-202627`,
`retro-200910-away`, `retro-201516-away`, `retro-202324-home`). Today's own
eBay pass was about to add a 5th: a photo-verified ASSE 26/27 home shirt
generated as `stetienne-home-202627` while `asse-home-202627` already existed
with 5 offers. Merged everything into `asse` (offers merged on the 4 dup pairs,
4 `stetienne`-only products re-keyed), dropped `stetienne` from the TeamKey
union / `teamCategory` / `teamFlags` / `teamColors` / `teamNames` /
`TEAM_PATTERNS`, and added 7 `PRODUCT_ID_ALIASES` entries (these are real
products with legitimate successors, so favorites must redirect, unlike the
wrong-team deletions of 09-16). **This is the 09-16 double-spelling merchant bug
one level up** -- same failure shape, team keys instead of store names. Worth a
periodic `team_collision_scan.py` read as a *duplicate-key* detector, not just a
misattribution one: it is what surfaced this, flagging 5 `stetienne` picks as
"really `asse`".

**`team_collision_scan.py`'s other flag was the documented filler-name class**:
`fcbasel|away` -> `suiza`, from the title "Macron Fc Basel Away Jersey Sz l 25/26
Switzerland Soccer" -- Basel is the real subject, "Switzerland" is a keyword
tail. Kept.

**Season conflicts: 9 of 10 were exact duplicates already on file**, matched on
link AND decoded image URL (the `url=` query param, not the raw productserve
prefix). The 10th real one, InterStore `internacional|home` 25/26 against the
26/27 block, is the same older-stock skip taken on 09-13, 09-15 and 09-16 --
four passes running now; it is the store's own stale listing, not a new season.

**One retro/heritage pick caught by the bare-2-digit-suffix grep**: AdidasES
"Camiseta primera equipación Chile 93/94", which `detect_season()` read as a
normal add_offer for `chile|home`. Dropped before applying -- the standing grep
from the "Adding a team" section is still earning its keep.

**`refresh.py` created one duplicate offer** on `bra-home-2026`: two ForumSport
offers sat on that block under *different* `pclick.php?p=` ids for the same real
product (the unstable-id problem from 09-11), and today's refresh rewrote the
first one to the second one's URL. The post-pass store+URL dedup caught it.
Confirms the 09-16 advice: run that dedup every pass, not only after a rename.

**eBay stale rate back to normal: 40 of 200 (20%)**, against 53% on 09-16 and
the 9-18% norm -- consistent with that spike being one cursor range heavy on
national teams rather than the catalog aging out faster.

All 4 kids picks were skipped by `gen_kids_teams.py`'s own `existing_kids()`
check (blocks already present for all four team+type pairs). Of 173 retro picks
only 6 were genuinely new; 140 of the remaining 167 were exact re-discoveries of
an offer already on file. DecathlonIE produced a genuine zero again (0 picks;
its `Fashion:size` column is back and populated on all 41689 rows, so this is a
real zero, not the silent wrong-column failure). ProSoccer footwear-only as
always.

## Daily pass (2026-09-18) -- one seller's template titles are a season-conflict factory, and stale keys survive in the accumulated eBay pick files

All 14 Awin feeds + the 5 Rakuten Brazil stores + one `ebay_mine_cycle.py` batch
(cycle 3 at 180/384, 60 teams newly completed, **zero 429s**). Soicos skipped
again -- no `claude-in-chrome`. Umbro (MID 41001) still absent from the Rakuten
FTP listing, skipped per instructions (4th pass running). 28 new products
(2 CSV-feed, 2 eBay current, 4 eBay kids, 20 eBay retro), all photo-verified;
`tsc`/dupe-id/duplicate-offer-URL/build all clean.

**A single eBay seller at a fixed $28.98 produced 9 of the 22 current-pick
season conflicts.** Template titles of the shape `JERSEY <Team> <Type> mens
26-27` (also `Jersey VfB Stuttgart Soccer Home Mens 26-27`, `26 JERSEY River
Plate Mens ... training`), one per team+type, all claiming the *next* season.
The photos are real licensed shirts -- but demonstrably **older** kits: Napoli's
white and red EA7/MSC away+third are 24/25, Torino's maroon Joma/Suzuki and
Stuttgart's JAKO/LBBW white are 24/25-25/26. This is the documented "retro
titled as current" class arriving at scale from one source rather than one
listing at a time. **The price is the cheapest tell** -- an identical price
across nine unrelated teams means one seller's template, not nine real market
prices, and that is worth checking before opening nine photos.

**The eBay pick files accumulate across runs, so they carry keys that no longer
exist.** `ebay_mine_full.py`'s resume support means `<out_dir>/retro_picks.json`
keeps everything mined since the directory was created (2697 entries here, only
47 new against `products.ts`), and two of those were `stetienne|*` -- a TeamKey
**merged into `asse` and deleted on 2026-09-17**. `retro_gen.py` would have
emitted `teamKey: "stetienne"`, which no longer exists in the union, so `tsc`
would have caught it -- but only after the block was written. Re-keyed to `asse`
before generating. **When a TeamKey is retired, the accumulated pick files are a
second place it still lives**; either clear the out_dir or re-key on the way in.

**`team_collision_scan.py` earned its keep three times**: 6 real misattributions
in current picks (Club América filed under `israel` because the listing names
the player **Israel Reyes** -- the 09-16 player-name class again, now as a
*first* name; Air Jordan PSG/Brazil under `jordania` twice; River Plate under
`argentina`; Celta under `espana`; PSG under `francia`), 24 retro club shirts
under national-team keys, and 9 more in the retro *merge* set. **Run it on the
merge set too, not just on new products** -- a wrong-team merge attaches a real
offer to a real product silently, with no new id to notice.

Two hard drops photo review caught that no scan would: `elsalvador|home`, a
plain white polo with "ES" screen-printed and no federation crest or kit-maker
mark (the generic-unlicensed class), and `colombia|third`, which is Deportivo
Cali (WPlay.co, "La Muñeca") -- a club too small to have a `TEAM_PATTERNS` entry,
so the collision scan had nothing to match it against.

**France 2018 and 2018/19 away were the same World Cup kit** under two season
labels from the same seller at the same price, which the retro pipeline's
"keep every distinct season" rule would have turned into two catalog pages.
Kept the `2018` one. Distinct ids are not proof of distinct shirts.

All 8 CSV-feed season conflicts were noise again (5 exact duplicates matched on
link AND decoded image; `noruega|home` 2025 against the Nike World Cup 2026
shirt on file, and `internacional|home` 25/26 -- the same InterStore older-stock
skip now five passes running). `ebay_check_stale.py`: 22 of 200 (11%), normal.
DecathlonIE and ProSoccer genuine zeros as always.

## Daily pass (2026-09-19) -- eBay "single-year" retro labels are mostly two-year seasons already on file

All 14 Awin feeds + the 5 Rakuten Brazil stores + one `ebay_mine_cycle.py` batch
(cycle 3 at 240/384, 60 teams newly completed, **zero 429s**). Soicos skipped
again -- no `claude-in-chrome`. Umbro (MID 41001) still absent from the Rakuten
FTP listing (5th pass running). 47 new products (2 CSV-feed, 3 eBay current --
2 of them via the season-conflict path -- 0 kids, 42 eBay retro); every
current-season one photo-verified, retro verified on a sample;
`tsc`/dupe-id/duplicate-offer-URL/build all clean.

**Single-year retro keys are usually a season that already exists.** 20 of 70 new
retro picks carried a bare `YYYY` season while the title said `"2024 2025"` /
`"2021 2022"` / `"2001 - 2002"`, and 8 of those two-year seasons already had a
`{team}-retro-{YYYYyy}-{type}` block on file (plus one, AC Milan 2022, whose
`2022/23` twin was in the same batch). `retro_gen.py` would have created them
as separate products -- the France 2018 / 2018-19 lesson from 09-18, at scale.
Before generating, check every `YYYY`-keyed pick for a `YYYY/YY+1` or
`YYYY-1/YY` sibling id and merge or re-key it. Where the title didn't pin the
season down (Boca "2010", Man Utd "2008"/"2009 UCL final", Juve third "2019")
dropped rather than guessed.

**"Retro Soccer Jersey" titles photographed on the same wooden table / grey
wall are reproductions**, not vintage stock: brand-new-with-tags 2006/07 Real
Madrid, 2011/12 Villa, 2013/14 City, 2001/02 Roma. Dropped 5 new + 10 merge
offers with `\bretro\b` in the title this pass. NB 389 eBay offers already on
file carry "retro" in their title -- not audited here, worth a photo pass.

Also dropped: `torino|away` (a Juventus shirt), retro Bournemouth 22/23 (Leeds,
Tyler Adams), Newcastle 2019 (Newcastle Jets, A-League), Lazio 24/25 (Italy,
adidas), Fulham 24/25 (AliExpress "sublimated"), Como "1907" (founding year
parsed as season, $28.98 template seller), Roma "15-16YRS" (kids), Man Utd
"Third Lifestyle" tee. Crystal Palace 26/27 home+third skipped -- the two
listings' photos are swapped relative to their titles. The $28.98 template
seller again produced 6 of 14 eBay season conflicts. CSV-feed conflicts: 4 exact
duplicates by style code/image, noruega 2025 and InterStore 25/26 (older-stock,
6th pass), Juventus Tiro 25 black LS (colorway variant, season-notation mismatch).

## Daily pass (2026-09-20) -- a handball shirt on a football key, and an AI-generated listing photo

All 14 Awin jersey feeds + the 5 Rakuten Brazil stores + one `ebay_mine_cycle.py`
batch (cycle 3 at 300/384, 60 teams newly completed, **zero 429s**). Soicos
skipped again -- no `claude-in-chrome`. Umbro (MID 41001) still absent from the
Rakuten FTP listing (6th pass running). **Zero new products from every CSV feed**;
19 new products from eBay (1 current, 0 kids, 18 retro), plus 1 bad product
*deleted* from the catalog. `tsc`/dupe-id/duplicate-offer-URL/build all clean.

**A HANDBALL shirt passed every filter on `francia|third`.** Sport is Good ES/FR
both offered "Camiseta Tercera Francia 2026/27" (adidas KG7525, pink) -- it is
the **FFHandball** shirt: rooster-head crest over "FRANCE" with the world-title
stars, Caisse d'Epargne sponsor, adidas supplier. France *football* is Nike with
the FFF shield crest. Nothing in the title says handball, so this is the Scotland-
rugby class exactly; blocklisted by style code (`kg7525`). **The kit supplier is
the fastest tell for a national team** -- a country whose football federation is
signed to brand A showing up in a brand-B shirt is almost always another sport's
federation, not a football kit.

**And the same class was already sitting in the catalog.** `francia-third-2026`'s
only offer was a **PSG** third (Dembele #10, PSG crest inside the number, Ligue 1
champion patch, $250, grey-wood-table reseller) titled "...France PSG". A product
whose sole offer is the wrong team is not repairable -- deleted the block, no
`PRODUCT_ID_ALIASES` entry (deleted-because-it-should-never-have-existed, per the
id-stability rule). The very same listing came back in today's eBay picks, which
is how it was found: **when a new pick is a false positive, grep the catalog for
an older one of the same class** (the 2026-09-10 rule) -- here the pick and the
bad product were literally the same eBay item id.

**New false-positive class: the listing photo is AI-generated.** `flamengo|home`
"2026/27" at $49.90 -- crest right, colours right, adidas right, but the adidas
wordmark is garbled, the neck-label text is mush, and the shirt floats with an
impossible shadow. Nothing in the *metadata* is wrong; only opening the photo
catches it. Expect more of these.

**Wrong item type, twice, both adidas Originals.** `manutd|goalkeeper` "2025/26
green JP3055" is the Originals terrace tee (trefoil logo, Snapdragon print), and
`japon|prematch` is an Originals black/white JFA lifestyle tee. **A trefoil logo
means Originals means lifestyle**, never a match/GK/pre-match jersey -- a cheap
check worth running before opening the photo.

`team_collision_scan.py` earned its keep again: 5 of 8 eBay current NEW picks
(Club America under `israel` -- the Israel Reyes first-name class *again*, a
Jordan-brand Brazil GK under `jordania`, River Plate under `argentina`, Celtic
under `escocia`, Colo-Colo under `chile`), 23 of 59 retro NEW, and 22 of 350 retro
merges. **It still misses club names that have no `TEAM_PATTERNS` entry** -- eight
more retro drops were found only by reading the titles (Juventus/Tevez under
`argentina`, Celtic + Rangers under `escocia`, Emelec under `ecuador`,
Grasshoppers under `suiza`, Dynamo Kiev under `ucrania`, Vitoria under `brasil`,
Spain/Busquets under `marruecos`). Run the scan, then still read the list.

Other drops: the $28.98 template seller produced 11 of 27 current-pick season
conflicts (same one-title-per-team+type factory as 2026-09-18) plus `saopaulo|third`;
Chelsea "Home Kit 2026-2027" is the retro-crest blue/yellow collared reissue;
`turquia|away` is Turkiye's older white HOME kit on the artificial-grass replica
backdrop; `iraq|third` is a real JAKO design at $28.30 on the metal-grid replica
backdrop; `alemania|away|1954` is the **2026** away shirt whose "1954" is a
heritage reference `detect_season()` read as the season; `australia|home|1998/00`
is "Boys Size 8" (kids); `penarol|home|2024` uses a **footyheadlines.com watermarked
press render** as its listing photo -- real kit, dropship seller. 28 `\bretro\b`-
titled reproductions dropped across the retro sets (5 new + 23 merge).

The 2026-09-19 bare-`YYYY` sibling check caught 5 more, 2 of which were *also*
wrong-team, so **run the wrong-team pass before the sibling merge** or you will
merge a Spain shirt into `marruecos-retro-202223-away`.

All 9 CSV-feed season conflicts were noise: 3 exact duplicates already on file
(same ForumSport image id, same BSTN style code, same AdidasPT `p=` link), 2
adidas Tiro 25 *colorway* variants (Juventus turquoise KB1931 vs the KB9810/JN7454
already on file -- the 2026-09-19 colorway class), `noruega|home` 2025 (7th pass)
and `internacional|home` 25/26 (7th pass) older stock, and the France handball
shirt above. `ebay_check_stale.py`: 45 of 200 (22.5%), the highest rate yet.
DecathlonIE and ProSoccer genuine zeros as always (DecathlonIE's adult club shirts
are still 23/24-24/25, with `Fashion:size` and `merchant_category` reading fine).

**Kids offers are never refreshed.** `refresh.py`'s `block_key()` returns `None`
for any block with `ageGroup: "kids"`, and `gen_kids_teams.py` only creates *new*
products -- so an existing kids product's price goes stale forever. All 122 of
this pass's kids picks matched an existing `{team}-{type}-kids` id, so zero were
actionable and nothing was lost today, but this is a real gap worth closing.

**Kids refresh gap closed (2026-09-20).** `refresh.py` now takes `--kids`: without it kids blocks are skipped (as before), with it ONLY kids blocks are touched. Run it on `kids_picks.json` after `gen_kids_teams.py` (see daily_scan.sh). First run: 85 kids offers replaced, 37 inserted, 0 ambiguous.

## Daily pass (2026-09-21) -- FansJerseyHub prices were labelled EUR but charged in USD, and three daily files were rewriting themselves for no reason

All 14 Awin jersey feeds + the 5 Rakuten Brazil stores + one `ebay_mine_cycle.py`
batch (cycle 3 at 360/384, 60 teams newly completed, **zero 429s**). Soicos
skipped again -- no `claude-in-chrome`. Umbro (MID 41001) still absent from the
Rakuten FTP listing (7th pass running). **Zero new products from every CSV feed**
(5th such pass); 17 new products from eBay (1 current, 0 kids, 16 retro).
`tsc`/dupe-id/duplicate-offer-URL/build all clean.

**Real data bug: 330 FansJerseyHub offers carried `currency: "EUR"` while the
store charges USD.** The feed's price column is literally `"29.99 USD"`, and the
on-file offers had the same *number* under a euro sign -- so every one of them
under-reported the real price by the FX gap and sorted wrong against every other
store. Fixed by passing `USD` to `refresh.py` for that store; the run replaced
all 330. **The number matching is exactly why this survived so long** -- a
currency mislabel is invisible to a price-diff check, only to reading the feed's
own unit. When onboarding a store, read the price column's *unit*, not just its
value; a Google-format feed puts the currency inside the price string.

**Three daily-refreshed files were rewriting themselves end-to-end with no real
change**, which buried the genuine diff and -- worse -- was quietly reshuffling
ids that carry favourites:

- `refresh_tickets.py`, `refresh_boots.py` and `refresh_gear.py` all emitted
  products in *feed order*, and the feeds are not stably ordered between days.
  `tickets.ts` churned **55k lines for 3 new events**; `boots.ts` had 303 ids
  that only moved. Each script now sorts its entries before building (by
  `(date, time, event)` for tickets, by the id slug for boots/gear).
- The same ordering fed the `-2` suffix that disambiguates colliding slugs, so a
  boot could flip between `x` and `x-2` day to day for no reason. Sorting first
  makes that assignment deterministic too. (One-time cost: today's run re-keyed
  the previously-unstable duplicates. 64 of 4947 common boot ids changed which
  *model string* they point at, all of them the store's own casing drift.)
- `size_sort_key()` returned `0` for every non-numeric size, so letter sizes came
  out in set-iteration order (`["XL", "M", "S", "L"]`) -- unreadable, and
  different on every run. It now maps `S/M/L/XL/2XL/3XS...` onto a scale centred
  on `M=0`, tried **before** the numeric branch (`"3XS"` was being read as the
  number 3), and returns `(key, original)` so suffixed variants like `"XL Tall 3"`
  tie-break deterministically instead of by set order. All three files are now
  byte-identical across back-to-back runs, verified.

**New false-positive class: a New Era cap.** The kids pass picked
`vancouverwhitecaps|third` from "Youth New Era Blue Vancouver Whitecaps FC 2026
Third Jersey Hook 9TWENTY" -- **"Jersey Hook" is a New Era cap collection** and
`9TWENTY` is a cap silhouette, so the word "jersey" in a headwear product name
walked straight through `JERSEY_RE`. Only the photo catches it. `9TWENTY`/
`59FIFTY`/`9FORTY` in a title means a cap.

**The kit supplier tell worked twice on the same club.** `chivas|home` and
`chivas|away` both claimed 26/27: the home photo is **Puma** (gold-trim variant
of the Puma-era stripes), the away is **Nike** with a "Nike x Chivas" hang tag.
Chivas moved to Nike for 26/27, so the Nike away is the genuinely new kit (added
as `chivas-away-202627`) and the Puma "26/27" home cannot be -- dropped. Two
picks for one club disagreeing on the supplier is a free date check.

Other current drops: the $28.98 template seller produced 3 of 5 NEW picks
(`braga|third`, `leon|home` -- a Charly shirt with a "60 años" hem mark --
and `clubamerica|prematch`) plus 7 of 21 season conflicts, all at exactly $28.98.
`qatar|third`/`qatar|prematch` are PSG (Qatar Airways), the documented sponsor
collision, and `qatar` produced 7 more of the same in retro (PSG, Inter Milan x2,
Barcelona x2, USA, Argentina). `realvalladolid|home` "26/27 REPLICA" is a
**Reebok** shirt with Estrella Galicia 0,0 (~2019-21). `panama|home` "2026" is
Reebok too (Panama is New Balance now) and `haiti|home`/`away` "2026-27" are
pixel-identical to the `haiti-*-2026` already on file -- both on the metal-grid
replica backdrop. `sudafrica|home` kids is the 2022/23 chevron shirt with
CLIMACOOL branding, the same "kids blocks hardcode season 2026" trap as 09-15.

**Retro: 38 of 55 new picks dropped, 38 of 558 merges dropped.** Wrong team was
again the biggest bucket and `team_collision_scan.py` found most of it (JS
Kabylie under `argelia`, Rapid Wien under `austria`, Antalyaspor/Eto'o under
`camerun` x3, Al-Masry and Al Ahly under `egipto`, Al Hilal under `grecia`,
Malavan under `iran`, Red Star and Juventus under `serbia`, Kaizer Chiefs under
`sudafrica`, three Venezuelan clubs under `venezuela`). **Three it missed, all
found by reading titles**: England's 2010 World Cup kits filed under `sudafrica`
x3 (the tournament *host* named in the title), an England shirt signed "vs
Cameroon", and **Guinea-Bissau shirts under `guinea`** -- a country name that is
a strict prefix of another country's name is a collision the scan cannot see,
because the shorter pattern's match is never longer than the longer one's.

Also dropped: `botafogo|away|2024/25`, a real Reebok black/gold Botafogo shirt
that is their **third**, not the away its key claims (wrong-type, skip rather
than re-key); `sanlorenzo|home|2008` at $450 with no cheaper alternative;
`sudafrica|home|2007/08` listed "(Defective)"; `irlandadelnorte|home|1984/86` in
**YXL** (youth); `monterrey|home|2020` and `costamarfil|home|2026/27`, both
one-listing-sells-home-*and*-away; the "Custom Name Number LIGA MX ... 3D" print
seller at $28.99 (3 picks). 36 `\bretro\b`-titled reproductions dropped from the
merge set per the 09-19 rule.

All 7 CSV-feed season conflicts were noise, the ratio holding: 4 had their exact
link AND decoded image already in `products.ts` (AdidasPT Tiro 25 x2, BSTN Inter
Miami, ForumSport Alaves), and the other 3 are the same two older-stock skips as
every pass since 09-13 (`noruega|home` 2025 against the 2026 on file, 8th pass;
`internacional|home` 25/26 against the 202627, 8th pass). `ebay_check_stale.py`:
24 of 200 (12%), back in the normal band after 09-20's 22.5%. DecathlonIE a
genuine zero again -- 3579 jersey-titled rows, 20 team matches, all 23/24-24/25
licensed stock, Decathlon's own FF100/FF500 generic supporter tees, or an All
Blacks **rugby** shirt. ProSoccer footwear-only as always.

## Daily pass (2026-09-22) -- a watermarked press photo is a drop, and a concurrent `ebay_check_stale.py` clobbers edits made during its run

All 14 Awin jersey feeds + the 5 Rakuten Brazil stores + one `ebay_mine_cycle.py`
batch that **closed cycle 3** (last 25 teams, 385/384, one rate-limited query,
no early stop). Soicos skipped again -- no `claude-in-chrome`. Umbro (MID 41001)
still absent from the Rakuten FTP listing (8th pass). **8 new products**: 3 from
CSV feeds (first non-zero from a CSV feed in 6 passes), 1 eBay current (via the
season-conflict path), 1 eBay kids, 3 eBay retro. `tsc`/dupe-id/duplicate-offer-
URL/build all clean.

**`ebay_check_stale.py` read-modify-writes the whole of `products.ts`, so any
edit made while it runs is silently reverted.** Removed 6 duplicate offers by
hand, then found them back in the file afterwards: the stale check had loaded
`products.ts` before that edit and wrote its own copy at the end. Nothing was
lost permanently (the new-product insertions happened before it started), but
**don't edit `products.ts` while the stale check is in flight** -- it has no
re-read and no conflict detection. Same applies to `refresh.py`/`retro_offer_merge.py`.

**New false-positive class: a watermarked press photo.** `penarol|home|2024` is a
real Puma Peñarol home shirt at a plausible $55, but the listing's photo is a
**footyheadlines.com-watermarked press render**, not the seller's own item --
unusable as our product photo, and a tell that the seller doesn't hold the
item. Dropped. Distinct from the 09-20 AI-generated-photo class (that one is a
fake garment; this is a real garment with a stolen photo), same remedy.

**The retro merge creates bare-year/full-range duplicate offers on its own.**
6 eBay listings landed on both `{team}-retro-YYYY-{type}` and its
`{team}-retro-YYYYyy-{type}` twin (plus two `-mens`-suffixed City variants),
because a previous day's run had inserted the URL on one id and today's merge
matched the other. `retro_offer_merge.py` only writes to ids that already exist,
so it can't see the collision. The duplicate-offer-URL scan after insertion is
what catches it -- **run it after every retro merge, not just after new-block
insertion**, and remove whichever copy today's run added.

**All 8 raw eBay current NEW picks were false positives**, every one a class
already in this file: `israel|home` (Club América's *Israel Reyes* -- player name
as country, 09-16), `jordania|goalkeeper` ("JORDAN BRAZIL GOALKEEPER" -- the
documented Jordan/Jordan collision), `argentina|third` (River Plate),
`francia|third` (PSG), `escocia|third` (Celtic), `chile|goalkeeper` (Colo-Colo),
`saopaulo|third` ($28.98 template seller), and `columbuscrew|home` -- the **same
2022/23 shirt that fooled 09-15**, jock tag reads "23".

**Of 28 eBay season conflicts, 1 real.** 13 were the $28.98/$28.30/$29.99
template seller, 1 wrong team (Deportivo Cali under `colombia`), 8 older-season-
than-on-file skips, and 5 were the same shirt already on file, confirmed by
photo or style code: `stlouiscity|away` (the existing product's own image
filename is literally `..._TinaTurner_2026`), `turquia|away` (pixel-identical
`IO8851-100`), `saopaulo|goalkeeper` (pixel-identical), `gladbach|home` (title
"26 27" read as bare 2026), `flamengo|home` (**AI-generated photo** -- floating
shirt, garbled hem text, no sponsors on a Flamengo shirt). `chelsea|home`
"2026-2027 NWT Authentic" is a **2015-era Nike women's-cut polo** -- style code
`819607-L10A` on the hem tag dates it; the lone rampant-lion crest (no circular
badge) was the giveaway that made the code worth reading.
The one real pick: `brasil|prematch` `IH1662-369` is Nike's **2026** Academy Pro
pre-match (Light Menta/LT Photo Blue), a genuinely different garment from the
Jordan `IH1659-405` royal one already on file as `brasil-prematch-2026` -- so it
went in as `brasil-prematch-menta-2026` with the **correct season 2026**, not the
`202627` the title claimed and `gen_new_teams.py` would have generated. Same
one-key-many-designs split as `liverpool-prematch-red-202526`.

**39 of 42 new retro picks dropped, 30 of them wrong-team country-key collisions**
in one batch: Jamaica under `ajax`, Juventus under `argentina`, Newcastle Jets
under `australia`, Botafogo/Vitória/Corinthians under `brasil`, Emelec under
`ecuador`, Celtic+Rangers under `escocia`, six different Spanish clubs under
`espana|third`, Lyon+PSG under `francia`, Swansea under `gales`, AC Milan x4
under `italia`, PSG x4 under `jordania`, Spain under `marruecos`, Porto under
`portugal`, Grasshoppers under `suiza`, Fenerbahçe under `turquia`, Dynamo Kiev
under `ucrania`. Also dropped: `ajax|third|2022` (its `202223` twin is on file --
the 09-19 single-year rule), `alemania|away|1954` (a commemorative year read as
the season), `australia|home|1998/00` ("Boys Size 8"), and two `\bretro\b`
reproductions. Kept and photo-verified: Chile 2019 home (Nike Vaporknit, NWT),
USA 2012 away (authentic player version, Donovan #10 -- $235 kept because the
title explains the price), Sounders 19/20 "Heart and Sound" third. 208 more
`\bretro\b`-titled merge offers dropped per the 09-19 rule; 50 real merges landed,
2539 were re-discoveries of an offer already on file.

**CSV feeds produced 3 new products and 9 conflicts, 2 of them real.** PlanetFoot's
`girona|home` and `stpauli|home` 26/27 are genuine new kits -- confirmed by **Puma
style code**, not by the season string (Girona `786186-01` vs the `783021-01` on
file, St. Pauli `785499-01` vs `783063-01`); a style-code diff is a much harder
signal than a year in a title and these feeds always carry one in the image URL.
DeporteOutlet gave `hannover96|training` (real Macron training shirt) and
`eslovaquia|away` -- the latter dropped: Macron really is Slovakia's supplier
since 2024 and the store files it under Fútbol > Selecciones nacionales, but the
blue-trim white with the flag dye-sub at the hem is the **24/25** away, one season
old, and the title carries no season for `analyze()` to drop it on. The other 7
conflicts: 4 with their exact link AND image already on file (AdidasPT Tiro 25 x2,
BSTN Inter Miami, ForumSport Alaves) and the same 3 older-stock skips as every
pass since 09-13 (`noruega|home` x2, `internacional|home`, 9th pass).
`ebay_check_stale.py`: 24 of 200 (12%). DecathlonIE and ProSoccer genuine zeros
as always.

**Pre-existing, not touched today: 275 offer URLs live on two products each** --
175 are bare-year/full-range retro twins, the other 100 are the original
short-key blocks (`bay-home-2025`, `juv-away-2025`) sitting beside their mined
`{team}-{type}-{season}` siblings, which is also what every store's "Skipped
(ambiguous)" list in `refresh.py` is reporting. Both are favourite-bearing ids
(see "Product id stability"), so merging them is its own task, not a daily-pass
side effect.

## Daily pass (2026-09-24) -- one shell quoting slip corrupted 23 offers, and retro merges were mislabelling every IT/ES store

All 15 Awin jersey feeds (**BSTN UK is new** -- `AWIN_FEED_URL_BSTN_UK` was
already in `.env.local` with 2 hand-inserted offers and a `FEED_URLS` entry
sitting uncommitted; mined properly today, 13 offers + 1 conflict merge) + the
5 Rakuten Brazil stores + the 2 TradeTracker stores + one `ebay_mine_cycle.py`
batch per marketplace (US cycle 4 at 120/384, IT cycle 1 at 180/384, ES at
183/384 -- 60 teams each, **zero 429s**). Soicos skipped again -- no
`claude-in-chrome`. Umbro (MID 41001) still absent from the Rakuten FTP
listing (9th pass). **40 new products** (2 CSV-feed, 2 eBay current, 0 kids,
36 eBay retro -- 6529 -> 6569 blocks; the commit subject's "43" is wrong,
the block count is the number to trust); `tsc`/dupe-id/duplicate-offer-URL/
build all clean.

**A `while read` loop split `"Futbol Factory"` on the space and wrote 23
offers with `store: ""Futbol"` / `currency: "Factory" EUR"`.** The per-store
refresh loop passed `$store` through a heredoc-fed `while read -r file store cur`,
which word-splits regardless of the quotes inside the heredoc line -- so
`refresh.py` got `"Futbol` as the store name and `Factory"` as the currency and
happily wrote both into `products.ts`. It does not error: the values are just
strings to it. Caught by the standing `grep -o 'store: "[^"]*"' | LC_ALL=C sort
| uniq -c` census (23 rows of `store: ""`) plus a `currency:` census that showed
`"Factory"` and `"Real Betis"` as currencies. **Run the currency census next to
the store census** -- a two-word store name is the exact shape that breaks here,
and the site has four of them (`Futbol Factory`, `Shop Real Betis`,
`Futbol Emotion`, `Pro:Direct Soccer`). Repaired in place (the price/URL/title
were correct), then re-ran both stores properly and deduped the 21 offers the
bad run had inserted alongside the good ones.

**`retro_offer_merge.py` hardcoded `store: "eBay"`.** Every eBay IT/ES retro
merge -- 468 offers this pass -- would have been written as a US eBay offer:
wrong store label, wrong currency semantics, and invisible to the per-store
price refresh afterwards. It now reads `o.get("store", "eBay")` and matches the
replace-regex on that same name. **When a script predates a multi-marketplace
source, grep it for the old single-value literal** before routing new data
through it; the 09-22 marketplace work parametrised the miner and `refresh.py`
but not this one.

**`retro_gen.py`'s `WOMEN_SIGNAL_RE` had no Italian/Spanish forms.** eBay IT/ES
titles say `donna` / `Wmn` / `mujer`, none of which matched, so 11 women's-cut
retro shirts in today's batch would have been filed as men's. Added
`\bdonna\b|\bwmn\b|\bmujer\b`. Same root cause as the 09-16 `portiere`/`bambino`
gaps: a regex written against English/Spanish titles silently under-matches the
moment a new marketplace's language arrives.

**20 cross-product duplicate offers created in one run, the documented
`refresh.py` (team, type)-only match.** Found by diffing the URL→product-ids map
against `git show HEAD:src/data/products.ts` rather than eyeballing the whole
282-entry list -- **that diff is the cheap way to separate today's damage from
the ~275 pre-existing bare-year/full-range twins**, and it is worth doing after
every pass. Resolved each by keeping the copy whose product `season` matched the
offer title's own detected season (and the `-kids` product for the one kids
listing that landed on an adult block). Net: 262 cross-product URLs, *below*
HEAD's 275, because some refreshes also collapsed pre-existing twins.

**3 blocklisted listings were back in `products.ts`.** `refresh.py` never checks
`manual_exclusions.py` (only the miners do), so a blocklisted item that still
appears in a store's feed is re-inserted as an ordinary add-offer every pass.
The standing post-pass re-grep caught them (a Brazil GK `IF3900` on two stores,
a $28.98 Bahia eBay listing). **Keep running that grep after the refresh step,
not just after mining.**

**Photo review, 6 drops, every one an already-documented class**: Columbus Crew
"26/27 Authentic" whose jock tag reads **23** (third appearance, after 09-15 and
09-22); Flamengo "2026/27" at $49.90 with an **AI-generated** floating-shirt
photo; Peñarol home 2024 on a **footyheadlines.com-watermarked** press render
(exactly the 09-22 listing's class, different item id); Chelsea "Home Kit
2026-2027 Authentic EPL" that is a **2015 Nike women's-cut polo**, style code
`819607-L10A`; Japan "2026 World Cup Pre Match" with a **trefoil** logo (adidas
Originals lifestyle tee); and a NY Red Bulls kids pick that is **DN2956
Climalite** (~2019) -- the same shirt 09-15 flagged, and kids blocks hardcode
`season: "2026"`. All six are now in `manual_exclusions.py`. **A class that
recurs three times deserves a blocklist entry, not a third hand-drop.**

**Slovakia's two "new" DeporteOutlet products were dropped a second time.**
`eslovaquia|home` + `|away` (Macron, real SFZ crest, €19.99) carry no season
anywhere -- not in the title, not in the feed's description, and the merchant
page's only kit-plausible year is **2024**. Same call as 09-22: an outlet
clearing undated old stock is not a current-season product. Worth remembering
that a genuine photo plus a genuine crest still isn't a date.

**The two real CSV-feed finds were both PlanetFoot 26/27 thirds** -- Girona
(`786189-03`) and St. Pauli (`785511-03`), the mint-green pair whose *home*
siblings (`786186-01`/`785499-01`) were the 09-22 finds. Same store, same
release wave, style code again the deciding evidence. Both photo-verified
(Etihad Airways on the Girona, congstar + FC ST. PAULI 1910 on the other).

**Shop Real Betis' `size` column is now empty on all 1931 rows**, so `pick.py`
returned a hard zero (its silent wrong-column failure mode). Switched that store
to `pick_no_size.py` over its in-stock rows (`stock != 0`, 782 of 1931) -- 5
picks, one of which was the documented **Minishirt** (a non-wearable display
item), dropped by hand. Its feed is otherwise ~all 23/24 stock at stock=0.

`team_collision_scan.py`: 8 current flags (6 real -- Club América under
`israel` via **Israel Reyes** yet again, PSG under `francia` and `jordania`,
River Plate under `argentina`, Celtic under `escocia`, Colo-Colo under `chile`),
and **2 of them were in the ADD set, not NEW** -- `espana|third` (Celta Vigo)
and `jordania|away` (an Air Jordan Brazil shirt) would have attached a wrong-team
offer to a real product with no new id to notice. Excluded via `refresh.py`'s
5th arg. Of 12 flags on the retro *merge* sets, **0 were real** -- all the
documented filler-name keepers (Watford/ENGLAND ×4, Parma/ITALIA ×5,
Paraguay/Palmeiras the player, Stoke/Estados Unidos the player).

Retro: 112 raw NEW picks across the three marketplaces, 55 survived filtering
(219+6+13 `\bretro\b` reproductions, 15+1 kids -- the IT/ES sets needed
`giovane`/`giovanile`/`bambini` added to the kids check -- 33 wrong-team,
2 price outliers over $250 including a signed 2008 San Jose shirt). Four were
re-keyed rather than created: `ajax|third|2022` → its `202223` twin,
`sanjoseearthquakes|home|2023/24` → the `2023` on file, `canada|away|2020/21` →
`canada-retro-2020-away` (all the 09-19 single-year rule), and
`minnesotaunited|home|2017` → `2017/18`, which is what its own title says.
**Generate one marketplace at a time and re-run the new-vs-merge classification
in between** -- 17 of the IT keepers and 13 of the ES ones were the same global
eBay item as a US pick, and would have produced duplicate ids otherwise.

All CSV-feed season conflicts were noise again except the two PlanetFoot thirds:
4 had their exact link AND decoded image already on file (AdidasPT Tiro 25 x2 --
Newcastle and a Juventus black `JN7…` **colorway** variant, BSTN Inter Miami
`JN8479`, ForumSport Alaves), `noruega|home` 2025 and `internacional|home` 25/26
are the same older-stock skips as every pass since 09-13 (**10th** pass), and
ForumSport's `barcelona|prematch` photo is dated 2024 in its own filename.
`ebay_check_stale.py`: 23 of 200 (11.5%), normal band. DecathlonIE and ProSoccer
genuine zeros as always. Rakuten FTP needed its usual per-file reconnect
(LojaPST timed out once and was recovered on retry).

## Daily pass (2026-09-25) -- the three eBay marketplaces share one quota, and the stale-checker was skipping what it never checked

All 15 Awin jersey feeds + the 5 Rakuten Brazil stores + the 2 TradeTracker
stores + one `ebay_mine_cycle.py` batch per marketplace. Soicos skipped again --
no `claude-in-chrome`. Umbro (MID 41001) still absent from the Rakuten FTP
listing (10th pass). **6 new products** (1 CSV-feed, 0 eBay current, 0 kids,
5 eBay retro -- 6569 -> 6575 blocks); `tsc`/dupe-id/build all clean.

**The three eBay marketplaces are not independent daily batches -- they share
one app credential, so they share one daily Browse API quota.** EBAY_US ran
first at batch 60, completed 42 of its 60 teams, and exhausted the day's quota;
EBAY_IT and EBAY_ES then took 40 consecutive 429s each and advanced **zero**
teams. A probe ~40 minutes later still 429'd, so this is the hard daily cap,
not a short burst window. The damage is cumulative and was already visible in
the state files before this pass: **US was on cycle 4 (162/384) while IT and ES
were both still on cycle 1** (140 and 143), because US has gone first every
night since IT/ES were added on 09-22. `daily_scan.sh` now says batch **20**
for all three and to **rotate which marketplace goes first** (day-of-year mod
3), so a bad-quota day starves a different one each time instead of the same
two forever. **When a new marketplace/region of an existing source is added,
check whether it shares the original's rate limit before treating it as an
independent daily job.**

**`ebay_check_stale.py` advanced its cursor by the whole batch size even when
the quota stopped it on the first call.** Today it "checked" 200 offers,
actually checked 0, and moved the cursor 3700 -> 3900 -- those 200 offers would
not have been looked at again until the cursor wrapped the entire 5610-offer
catalog, about 28 days. Now it counts what it actually checked and advances by
that (`checked`, not `len(batch)`), and prints "Checked N of M". The bad cursor
move was reverted before committing. **This only surfaced because the miner ran
first and ate the quota** -- the ordering that made the bug visible is the same
ordering the fix above changes, so it could easily have stayed hidden.

**`handball` was not excluded anywhere -- only `rugby` was.** Sport is Good
ES *and* FR both sell Fenix Toulouse *Handball* kit, and "Maillot Gardien Fenix
Toulouse Handball 2026/27" came through as a brand-new `toulouse|goalkeeper`
product on both stores. `balonmano` only ever matched by accident (the `balon`
of the accessories line); the English/French/Portuguese/Italian spellings
matched nothing. Added `\bhandball\b|\bh?andebol\b|pallamano`. Same root cause
as the 09-24 `donna`/`wmn`/`mujer` gap and the 09-16 `portiere`/`bambino` one:
**the sport/gender/age filters were written against Spanish titles and
under-match the moment another language shows up.** adidas feeds were immune
only because they have a real `custom_2` sport-category column.

**Shop Real Betis' "Minishirt" got picked as that store's `third` for the
second pass running.** It is a miniature shirt on a hanger, a display item. The
existing `\bmini\b` never matched it -- it is one word. Added `\bminishirts?\b`;
with it out of the way the picker returned the real 25/26 third kit instead, so
this was costing a genuine offer, not just adding a junk one.

**Slovakia's undated DeporteOutlet pair went to the blocklist on its third
drop.** `eslovaquia|home`+`|away` (Macron, real SFZ crest, EUR19.99, no season
anywhere) had been hand-dropped 09-22 and 09-24. The Awin `pclick.php?p=` id
is not stable, but `is_manually_excluded` is also passed the **image** URL, and
sportspar's article number lives in that path -- so `60004581-1_600x600.jpg` /
`60004584-1_600x600.jpg` are what hold it down.

**Photo review, 8 drops.** The three eBay current candidates were all the same
dropship mould (phone photo on a floor, $28.98-29.99, "JERSEY <team> <season>"
title): Schalke 04 GK 26/27 and Paris FC away 26/27 both wear the adidas
**trefoil** (Originals lifestyle, not the performance mark) and the Schalke
also says **CLIMACOOL** on the hem, a technology retired years before that
season; El Salvador home 26/27 has no federation crest at all, just the letters
"ES". Two kids picks were unlicensed **kit sets** (shirt + shorts, no real
crest): El Salvador home and a "TRAJECITO DE GUATEMALA". Plus three collision
drops. **But the $28.98 template price is NOT by itself a drop signal** -- 11
of the 50 eBay ADD offers had that exact title shape and price, and the four
sampled by photo (Canada away, Albania home, Uzbekistan home, Finland home) all
showed real Nike/Macron marks and real federation crests. Drop on what the
photo shows, not on the title template.

`team_collision_scan.py`: 0 flags on every CSV-feed set (NEW, ADD and CONFLICT
alike), 14 on eBay. 9 were real and dropped -- **5 `jordania` retro picks that
are all Air Jordan PSG shirts** and 1 kids Brazil shirt under the same key
(the brand-vs-country collision, 3rd pass running), a `finlandia|home|2020`
that is actually a Denmark Eriksen shirt, and `india|away|2022`/`india|third|
2022/23` which are Kerala Blasters and NorthEast United, Indian *clubs*, not
the national team. The other 5 were the documented filler-name keepers
(Burnley/England, Parma/ITALY x4).

**Crystal Palace 26/27 home+away were left unapplied on purpose.** Both are
unambiguously real (Macron, real crest, the new **Temporal** sponsor that
replaced NET88, so genuinely not old stock) and both showed up in two stores --
but one is white with a red/blue sash and the other is black, and Palace's home
kit is red-and-blue stripes, which is what the 25/26 home on file looks like.
The only slot evidence is the merchant's own "Domicile"/"Extérieur" label, and
both merchant pages just echo the feed title back. Filing a white sash shirt as
`crystalpalace-home-202627` is a guess, so they stay skipped per the standing
"skip rather than guess" rule -- flagged for the user to settle the slot once.

The one CSV-feed find was **Udinese home 26/27** (Macron `400125330001`, in
FootStoreFR and SportIsGoodFR), confirmed against the 25/26 on file as a
genuinely different design. It arrived as a season_conflict, not as a new
product. Its second offer had to be inserted by hand: `refresh.py` correctly
refused it as ambiguous once both `udinese-home-202526` and `-202627` existed
and neither carried SportIsGoodFR yet.

**Rakuten's FTP truncates every file and rejects range resume** (`550 ...
InvalidRange`, status 416), so `curl` and `ftplib` alike end with "transfer
closed with N bytes remaining". The data is fine anyway: every one of the five
decompressed with its `TRL|` line present and a record count matching the rows
exactly. **Check the TRL count before treating a short Rakuten transfer as a
failed one** -- the server under-delivers gzip padding, not records.

Heritage scan: 4 real hits kept out of the ADD sets (`chile|home` "93/94" on
AdidasES, `liverpool|away` "95" on BSTN IT *and* UK, `manutd|away` "90/92" on
BSTN UK). The DeporteOutlet hits that scan also prints (`...-01`, `-02`, `-03`)
are style codes, not years -- that regex cannot tell them apart, so read the
titles rather than excluding the whole list. Retro: 251 raw, 8 collision +
8 `\bretro\b` reproductions + 6 price outliers dropped, 224 merged into
existing products (179 of those already on file with the same URL, 43 price
refreshes, 2 genuinely new offers), 5 new products. `honduras|third|2024` was
re-keyed to `2024/25`, which is what its own title says (the 09-19 single-year
rule). Store and currency censuses clean. DecathlonIE and ProSoccer genuine
zeros as always. All venue lookups this pass were Wikidata misses, so
`venue_cities.json` is unchanged.

## Daily pass (2026-09-26) -- the eBay quota is already gone by 06:07 UTC, and the jersey colour index had been frozen for five weeks

All 15 Awin jersey feeds + the 5 Rakuten Brazil stores + the 2 TradeTracker
stores + one `ebay_mine_cycle.py` batch per marketplace (rotation ES, US, IT --
day-of-year 269 mod 3 = 2). Soicos skipped again -- no `claude-in-chrome`.
Umbro (MID 41001) still absent from the Rakuten FTP listing (11th pass).
**1 new product** (6575 -> 6576 blocks); `tsc`/dupe-id/duplicate-URL/build all
clean. Store and currency censuses clean.

**The shared eBay quota is already exhausted when the 06:07 UTC cron fires.**
Yesterday's rotation fix worked as designed -- ES went first and got its batch
in ahead of the others -- but ES still only completed **2 of 20 teams** before
three consecutive teams 429'd, and US and IT then advanced **zero**. This is
not the rotation failing; it is that there is almost no quota left at that hour.
Probed the bare Browse API by hand four times between 06:40 and 06:45 UTC: 429
every time, with no mining running. `ebay_check_stale.py` likewise checked 0 of
200 (the 09-25 cursor fix held -- cursor stayed at 3700 instead of skipping 200
offers for a month).

**Stop guessing at this from 429s -- eBay will just tell you.** The Developer
Analytics API reports the real counter, costs one call, and needs no extra
credential or scope beyond the `client_credentials` token this pipeline already
mints:

```bash
# GET https://api.ebay.com/developer/analytics/v1_beta/rate_limit/
#   -> Browse / buy.browse: limit=5000 remaining=0 reset=2026-09-27T07:00:00.000Z window=86400s
```

That single call settled what three days of 429-reading had not. **The limit is
5000 Browse calls per day and it resets at 07:00 UTC**, and at 07:06 UTC today
-- minutes into a fresh window, with all mining stopped -- `remaining` was
already **0**. First hypothesis this run was that the 06:07 UTC cron simply
lands in the dregs of the previous window, so moving it past 07:00 would fix
it; polling the API by hand every ~90s from 06:46 through 07:06 UTC
**disproved that** (429 straight through the boundary), and the counter says the
new window is exhausted too. Note `buy.browse.item.bulk` sits untouched at
5000/5000, so the accounting is per-resource and real.

So the quota is not being eaten by this scan: today's mining spent roughly
**250 of 5000** calls. The other consumer sharing the credential is the live
site -- `src/app/api/ebay-shipping/route.ts` calls Browse `getItem` per
(item, buyer country) on real traffic. It does cache (`next: { revalidate: 3600 }`),
but the key space is ~6.2k eBay offers x every visitor country, so an hourly
TTL over that many keys can still burn thousands of calls a day. **Not changed
here** -- it is a production behaviour change on an inference, and the standing
rule is to hand those to the user. Two cheap options, in order of laziness:
raise that `revalidate` from 3600 to 86400 (shipping charges are eBay's own
estimates; the comment above it already says they do not move minute to minute),
which cuts that route's consumption ~24x for a one-line diff; or ask eBay to
raise the 5000/day cap. Until one of them happens, **expect the nightly eBay
batches to keep returning near-zero regardless of batch size or rotation** --
and re-read the rate_limit endpoint first thing next time rather than inferring
from 429s.

**`productDominantColors.json` had not been regenerated since 2026-08-21 --
1312 of 6575 products (20%) had no real colour.** `productColorKey()`
(`src/lib/colorClassify.ts`) falls back to `classifyColor(colorHex)` for any id
missing from that file, and `colorHex` is a **team brand** colour shared by
every one of that team's shirts -- so a fifth of the catalog was being filtered
by its club's colour rather than by the actual garment. Root cause is why the
step was never in the nightly scan: `extract_dominant_colors.mjs` re-downloaded
all ~6.5k photos every run *and* overwrote the output with only that run's
successes, so one flaky-network run would have destroyed thousands of good
entries. Fixed by making it incremental and merge-not-overwrite (`--all` forces
a full re-extract), exactly the pattern `refresh_boots.py`'s equivalent already
used; 1304 new products extracted, 0 errors, 9 left (no image at all), and it
is now wired into `daily_scan.sh` with `src/data/productDominantColors.json`
added to the safety-net allowlist. **When a data file has a generator that
isn't in the nightly scan, ask why -- here the answer was a real hazard in the
generator, and the file silently rotted for five weeks.**

**Editing `daily_scan.sh` from inside its own run corrupts that run.** Bash
reads a script incrementally by byte offset, so the 09-25 session's in-place
edit shifted everything after the cursor and the log ends in
`syntax error near unexpected token ')'` -- the whole safety net and the
teamMeta check never ran that night. Write the new content to a temp file,
`bash -n` it, and `mv` it into place: rename gives the file a new inode and the
running shell keeps reading the old one through its open descriptor. Did it
that way this time.

**Two blocklisted kids listings were still in `products.ts`.** The unlicensed
El Salvador and Guatemala "kit sets" added to `manual_exclusions.py` on 09-25
were blocklisted but never actually removed from the catalog -- blocklisting
only stops *future* mining. Removed both offers (each product had a second
offer, so no product was orphaned). **Adding to `manual_exclusions.py` is half
the job; re-run the post-refresh blocklist grep and delete what is already
on file.**

**A machine-translated eBay ES title said "visitante" over a home shirt.**
`chequia|away|2022/23` (EUR62.67) is a red Puma shirt with the FACR lion --
Czechia's home kit; their away is white. Filing it would have created a bogus
`chequia-retro-202223-away`. Re-keyed to `chequia|home|2022/23`, which already
exists on file, so it landed as a real offer instead. eBay ES titles are
auto-translated from English and the home/away word is exactly the kind of
thing that survives translation while pointing at the wrong garment -- **on
EBAY_IT/EBAY_ES, treat the slot word in the title as weaker evidence than the
photo's colour.** First instance of a marketplace-specific false positive for
IT/ES, which the 09-22 notes had recorded as "none found so far".

**Crystal Palace 26/27 home+away stay unapplied for a second day**, but the
question is now sharper than 09-25 left it. Both are real (Macron, real eagle
crest, Temporal sponsor) and appear in FootStoreFR and SportIsGoodFR. The one
the feed calls **Domicile** is white with a red/blue sash, and Palace's home is
red-and-blue stripes -- which is what `crystalpalace-home-202526` on file
actually looks like -- so the feed's label is **provably wrong** for it, and
that makes the "Extérieur" label on the black one untrustworthy too. Checked
the raw feed rows directly this time: `product_type`, `color` and the
description carry no slot information beyond echoing the title. So these are
almost certainly the away and third kits in some order, and picking which is a
coin flip. Still skipped per "skip rather than guess" -- **this needs the user
to name the two slots once** (style codes: white `600153340001`, black
`600153380001`).

Heritage scan: the same 4 real hits as 09-25, all kept out of the ADD sets
(`chile|home` "93/94" on AdidasES, `liverpool|away` "95" on BSTN IT *and* UK,
`manutd|away` "90/92" on BSTN UK). `team_collision_scan.py`: **0 flags on every
CSV-feed set and on the eBay ES sets** -- note the scan takes an out_dir and
looks for `current/kids/retro_picks.json` inside it, so pointing it at a
per-store pick *file* silently reports 0 for everything; call `flag()` directly
for the CSV stores. Season conflicts were all the documented noise: 5 whose
exact link and decoded image are already on file (AdidasPT Tiro 25 x2, Inter
Miami on both BSTNs, ForumSport Alaves), `noruega|home` 2025 (**11th** pass),
`internacional|home` 25/26 and `realbetis|training` 25/26 as older stock, and
the ForumSport `barcelona|prematch` 2024-dated photo. The one CSV-feed find was
**Forward Madison FC away 2025/26** (hummel, real flamingo crest, Dairyland
sponsor) in the FootStoreFR/SportIsGoodFR mirror pair -- the club had only retro
products until now. Shop Real Betis returned the real 25/26 third kit this time,
confirming the 09-25 `\bminishirts?\b` fix recovered a genuine offer.
DecathlonIE and ProSoccer genuine zeros as always. Rakuten's five files all
arrived with a `TRL|` count matching their rows exactly.

**Gear ids embed the feed's language, so mirror-store flips churn them daily.**
Noted, not fixed. `balls.ts` went 777 -> 1258 with 390 ids gone and 871 new in
one run, and the ids are brand+title+colour slugs built from whichever mirror
supplied the row that day -- `nike-ballon-de-football-...` (FR) vs
`nike-balones-de-futbol-...` (ES) are the same real ball. Same class as the
09-24 products.ts mirror-fusion fix (`d0089ef`), not yet applied to gear. This
breaks stable URLs/favourites for the gear sections; it is a design change with
real blast radius, so it is flagged for a deliberate pass rather than done
unattended at 06:00.

## Daily pass (2026-09-27) -- the blocklist never applied retroactively, and the Telegram channel had been dry-running for two days

All 15 Awin jersey feeds + the 5 Rakuten Brazil stores + the 2 TradeTracker
stores + one `ebay_mine_cycle.py` batch per marketplace (rotation US, IT, ES --
day-of-year 270 mod 3 = 0). Soicos skipped again -- no `claude-in-chrome`.
Umbro (MID 41001) still absent from the Rakuten FTP listing (12th pass).
**10 new products** (1 eBay IT current, 9 eBay retro -- 6576 -> 6586 blocks);
`tsc`/dupe-id/build all clean. Store and currency censuses clean, `teamMeta`
clean (361 teams, every club has a league).

**`ebay_mine_cycle.py`'s pick files accumulate across days, so a blocklist
entry never applied retroactively.** The miner's own `is_manually_excluded()`
check only stops an item being *re-mined*; anything already written to
`current/kids/retro_picks.json` stays there forever. Cost: the same three fake
dropship listings blocklisted on 09-25 (Schalke 04 GK, Paris FC away,
El Salvador home) came back through the nightly photo review **by their same
item ids**, two passes running, plus the two blocklisted kids "kit sets".
`is_manually_excluded` returned `True` for all of them the whole time. Fixed by
re-applying the blocklist on load (`drop_excluded()` in `ebay_mine_cycle.py`) --
5 stale entries evicted immediately. **A blocklist that only filters new data
is half a blocklist when the data file is cumulative.**

**`broadcast_price_drops.mts` read `process.env` directly and never loaded
`.env.local`, so the Telegram channel published nothing after 09-25.** Every
other credentialed script here reads `.env.local` itself, and this file's own
runbook line says "sin TELEGRAM_BOT_TOKEN y TELEGRAM_CHANNEL_ID **en
.env.local** hace un ENSAYO" -- but under cron `process.env` is empty, so it
took the dry-run branch every night and exited 0. Nothing could catch this,
because "ENSAYO" is *also* the correct behaviour when the vars genuinely don't
exist: the failure and the success print the same line. Now it reads the file
if the vars aren't already exported (exporting still wins). Published 3.
**When "misconfigured" and "correctly disabled" produce identical output, the
feature will silently stay off.**

**The eBay quota is drained by the live site within a minute of the window
opening -- confirmed, not inferred.** Read the rate_limit endpoint first thing
(06:08 UTC): `remaining=1010`, so the US batch ran immediately and completed all
20 teams, and IT got 17 of 20 before the quota went. Then at **07:01:44 UTC** --
44 seconds into a brand-new window (`reset` had already rolled to 09-28), with
all mining stopped -- `remaining` was **0**, and `buy.browse.item.bulk` sat
untouched at 5000/5000. That settles the 09-26 open question: it is
`src/app/api/ebay-shipping/route.ts` on real traffic, not the nightly scan
(which spent ~350 of 5000). ES therefore advanced **0 teams for the second day**
(still 145/384, cycle 1) while US reached 182/384 cycle 4. **The rotation cannot
fix this** -- it only chooses who starves. Still needs the user's call on the
two options from 09-26: raise that route's `revalidate` from 3600 to 86400
(one-line, ~24x less consumption) or ask eBay to raise the 5000/day cap.
Worth knowing: `ebay_check_stale.py` checked **200 of 200** (19 dead, 9.5%,
normal band) on a quota that was nominally exhausted -- its `getItem` calls bill
to a different resource than search.

**Shop Real Betis' feed has a real `stock` column and the converter was
throwing it away.** 1149 of its 1931 rows are `stock=0`, and both of its picks
this pass were sold out -- including a EUR109.95 "Camiseta Portero Real Betis
Forever Green 2025" (real hummel/Parley shirt, genuinely not the navy maze-print
25/26 GK on file) that would have been added as a new product nobody can buy.
This is the third pass in a row this store's picker chose something unbuyable
or non-wearable (09-25: a minishirt; earlier: a stock=0 replica) -- the README
already said "give this one extra scrutiny", but the actual fix was one
condition in the conversion step. With sold-out rows dropped the picker returned
the store's real home/away/third/GK/training instead. **Extra scrutiny is not a
substitute for filtering out what the feed already tells you is unbuyable.**

**Photo review, 9 drops.** Besides the three relisted fakes above (adidas
**trefoil** on a match jersey and CLIMACOOL on the hem for Schalke/Paris FC; no
federation crest at all, just "ES", for El Salvador): `colombia|third` was a
**Deportivo Cali** shirt (club-vs-country, blocklisted; note `colombia-third-2025`
already on file is an **Atlético Nacional** from an earlier pass -- same bug,
not fixed here). In the retro set, `colombia|home|2016` is **white** and
Colombia's home is yellow, `italia|third|2014/15` is orange with a **#1** so it
is the goalkeeper shirt (re-keyed, Italy had no orange third),
`manutd|third|2019/20` is visibly the **2015/16** third (Chevrolet + climacool,
retired long before 2019), `inglaterra|home|1998/99` is an "ALL SIZES"
made-to-order reproduction, and `guatemala|away|2023/24` (EUR16.07) carries no
brand mark anywhere and a generic crest. **Confirming the 09-25 finding again:
the $28.98 template price is not a drop signal** -- the sampled ADD offers at
that price (Guatemala training, Albania away, Bolivia home) all showed real
Umbro/Macron/Marathon marks and real federation crests.

`team_collision_scan.py`: **0 flags on every CSV-feed set**, 47 on eBay, of
which 42 were real and dropped (the documented filler-name keepers are
Burnley/England and Parma/ITALY x4 as always). Biggest clusters: `espana|third`
x7 all clubs (Valencia, Real Madrid, Real Betis, Barcelona x3, Sevilla -- 4th
pass confirming bare "Spain" never means the national team on a third shirt),
`jordania` x8 all Air Jordan PSG, `portugal|third` x4, `francia|third` x4.
Heritage scan: the same 4 real hits as 09-25 and 09-26 (`chile|home` 93/94 on
AdidasES, `liverpool|away` 95 on BSTN IT *and* UK, `manutd|away` 90/92 on
BSTN UK), all kept out of the ADD sets. All 15 CSV-feed season conflicts were
documented noise: AdidasPT Tiro 25 x2, Inter Miami on both BSTNs and ForumSport
Alaves (exact link already on file), `noruega|home` 2025 (**12th** pass),
`internacional|home` 25/26 and `realbetis|training` 25/26 as older stock, and
the ForumSport `barcelona|prematch` 2024-dated photo.

**One product carried the same offer twice.** `levante-away-202526` already had
two ForumSport offers at HEAD (two different `pclick.php?p=` ids for one real
product -- the documented unstable-id problem), and today's refresh rewrote both
to the same current pick, turning a near-duplicate into a byte-identical one.
Removed; a one-pass check for identical offer lines within a block found no
others. **`refresh.py` replaces per store, so any pre-existing double-insert
becomes an exact duplicate the moment both rows point at the same live product.**

**Crystal Palace 26/27 home+away stay unapplied for a third day**, unchanged
from the 09-26 analysis: both real (Macron, real eagle crest, Temporal sponsor),
both in FootStoreFR and SportIsGoodFR, and the feed's "Domicile" label is
provably wrong for the white sashed one since Palace's home is red-and-blue
stripes. Almost certainly the away and third in some order. **Still needs the
user to name the two slots once** (style codes: white `600153340001`, black
`600153380001`).

`refresh_boots.py`: 82 new, 177 dropped, 371 price changes, FutbolEmotion feed
refreshed cleanly (no WARNING line), legacy `{fe_kept: 60, forum_kept: 60}`.
`refresh_gear.py`: guantes 6 new / 45 dropped / 59 price changes, pelotas 14 /
42 / 49, ropa 146 / 470 / 755, entrenamiento 31 / 46 / 32. Tickets: 2 new
events, 13 dropped (past/sold out); every venue lookup was a Wikidata miss again
so `venue_cities.json` is unchanged. Price drops: 4514 across all seven sections
(camisetas 238, botas 35, entradas 3691, ropa 491, guantes 24, pelotas 27,
entrenamiento 8). Dominant colours: 10 new, 0 errors. DecathlonIE and ProSoccer
genuine zeros as always. Rakuten's five files all arrived with a `TRL|` count
matching their rows exactly -- but **bound the FTP transfer**: `curl` with no
`--max-time` hung for 5+ minutes on the last bytes of the first file and the
run had to be restarted (`--max-time 150` is enough for four of them, Santos
needs more).

## Daily pass (2026-09-28) -- the eBay quota was finally there, and a reproduction seller hides behind a back-only photo

All 15 Awin jersey feeds + the 5 Rakuten Brazil stores + the 2 TradeTracker
stores + one `ebay_mine_cycle.py` batch per marketplace (rotation IT, ES, US --
day-of-year 271 mod 3 = 1). Soicos skipped again -- no `claude-in-chrome`.
Umbro (MID 41001) still absent from the Rakuten FTP listing (13th pass).
**66 new products** (4 current, 0 kids, 62 eBay retro -- 6586 -> 6652 blocks);
`tsc`/dupe-id/duplicate-URL/build all clean. Store and currency censuses clean,
`teamMeta` clean (361 teams, every club has a league).

**The quota problem did not happen today, and reading `rate_limit/` first is
why we know that rather than guessing.** At 06:08 UTC the endpoint reported
`buy.browse remaining=4790/5000`, so all three marketplaces ran their full
20-team batch back to back and **all three completed 20/20 with zero 429s** --
IT 177/384 cycle 1, ES 165/384 cycle 1, US 202/384 cycle 4. The counter read
4860 at the end of the run. That is the opposite of 09-26 (`remaining=0` at
07:06, minutes into a fresh window) and of 09-27 (`remaining=0` at 07:01:44),
both of which pinned the drain on `src/app/api/ebay-shipping/route.ts` under
real traffic. So that drain is **bursty, not constant** -- which matters for
the pending decision: the one-line `revalidate` 3600 -> 86400 change is still
worth making, but "the batches always return near-zero" (09-26's prediction) is
not true every day. **Keep reading the endpoint at the start of every run**;
three days of data now say the answer changes day to day.

**New false-positive class: the back-only-photo reproduction seller.** Three
IT retro picks (`argentina|home|1994` Batistuta, `francia|away|2000` Zidane,
`italia|away|2000` Totti) are the same operation -- a pristine "vintage" shirt
on a **wooden hanger against a plain white slat wall, photographed only from
the back**, with a keyword-stuffed title of the shape
`PAÍS Maglia HOME/AWAY Shirt <torneo> <año> <JUGADOR> <N> Soccer Jersey <más
jugadores>`. Every famous shirt, every famous player, never a crest or a brand
mark in frame, all around €55-60 for shirts that cost hundreds when real. The
regex `Maglia\s+(HOME|AWAY)\s+Shirt` found all three at once. This is the
`\bretro\b`-reproduction rule wearing a different hat: **the tell is not the
word "retro" in the title, it is that the photo never shows the front.** A
front photo is what the whole verification step depends on -- treat its absence
as a drop, not as "inconclusive".

**Crystal Palace 26/27 resolved and applied after three days pending.** The
user's answer settled it: the Palace **inverted its colours this season** --
white at home, stripes away -- so the feed's "Domicile" label on the white
sashed shirt was right all along and the 09-26 reasoning ("Palace's home is
red-and-blue stripes, therefore the label is provably wrong") rested on an
assumption that stopped being true for 26/27. Applied `600153340001` (white
"Eagle Sash") as **home** and `600153380001` (black "Eagle Black") as **away**,
each with its FootStoreFR + SportIsGoodFR offers; eBay US separately produced
the **third** ("Eagle Wings", the diagonal lightning print), which is a genuine
new product the CSV feeds did not carry. **A club's own colour convention is
evidence with an expiry date** -- when a feed label contradicts what you know
about a team, consider that the team changed, not only that the feed is wrong.

**Photo review, 6 current drops, all blocklisted.** `jordania|goalkeeper` on
**both** IT and ES is a **Brazil** CBF shirt (Jordan the brand); `mali|home` is
a real Airness Mali with a real FMF crest but an unmistakably ~2010-2012 design
sold as "2026" (retro-titled-as-current, the 09-10 class);
`boca|training` at the $28.98 template price shows the adidas **2024** training
top under a "26-27" title; `riverplate|training` is a CARP-monogram tee with
**no supplier mark anywhere** (River is adidas) plus "Ask for available sizes";
`como|away` invents a "Champions League Edition" for a club that is not in the
Champions League and carries CLIMACOOL on the hem; `argentina|away` is an
adidas **Originals trefoil** filigree lifestyle jersey, same class as the 09-24
Japan prematch. Also dropped the eBay offer for the (real) Crystal Palace home
because that listing says **"All Sizes"** -- the 09-27 made-to-order tell -- so
the product landed with its two genuine store offers instead.

**The `jordania` collision is not automatic: one of them was really Jordan.**
`jordania|away` on eBay US is a **Kelme** shirt with the real JFA crest reading
"JORDAN" -- Jordan qualified for the 2026 World Cup and Kelme is their actual
supplier, so it stayed in the ADD set. Four passes of Air Jordan noise under
this key make it tempting to drop the whole team; **check the crest before
excluding a key wholesale.**

**Six ambiguous season conflicts skipped rather than guessed**, which is the
documented outcome and worth naming so they are not re-litigated every night:
`espana|training` (teal Euro-2024-era adidas top titled 26/27),
`inglaterra|away` (a real Nike red graffiti-print England away that cannot be
dated confidently against the black 2025 on file), `iraq|home` (a genuinely
different Jako Iraq home from the one on file, but the title only says "26"),
`caboverde|home` (real Tempo shirt, but the listing sells home *and* away),
`manutd|goalkeeper` (2025/26 against the 2026/27 on file -- older stock), and
`brasil|prematch`, whose eBay item id was already on the product.

**Three of today's retro products were bare-year twins of a two-year season and
had to be un-created.** `brasil-retro-2006-home`, `colombia-retro-2014-home` and
`honduras-retro-2024-third` each pointed at the same eBay item as an existing
`…-200607-…`/`…-201415-…`/`…-202425-…` product -- the 09-19 single-year rule,
which the NEW-vs-MERGE classifier does not apply because it compares the exact
generated id. The post-insertion duplicate-URL diff against
`git show HEAD:src/data/products.ts` caught all three plus three *pre-existing*
bare-year twins that today's merge had written the same offer into
(astonvilla 2018, liverpool 2007 and 2011); in every one of the six the offer
**title's own season was the two-year form**, so the two-year product kept it.
Net 262 cross-product duplicate URLs, **below** HEAD's 264. **Run that diff
after every pass** -- it is still the only thing that catches this.

**CSV feeds: zero new products for the 8th time**, all 15 stores plus the 2
TradeTracker and the 5 Rakuten ones, apart from the two Crystal Palace shirts
that were already sitting in the conflict set. All season conflicts were the
documented noise: exact link and image already on file (AdidasPT Tiro 25 x2,
Inter Miami on both BSTNs, ForumSport Alaves), `noruega|home` 2025 (**13th**
pass), `internacional|home` 25/26 and `realbetis|training` 25/26 as older stock,
and the ForumSport `barcelona|prematch` photo dated 2024 in its own filename.
Shop Real Betis' in-stock filter (added 09-27) held -- 782 of 1931 rows, real
home/away/third/GK/training picks, no minishirt and no sold-out row.
DecathlonIE and ProSoccer genuine zeros as always. Rakuten's five files all
arrived with a `TRL|` count matching their rows, but **every one of them needed
all three `curl` retries** -- the transfer completes and then the connection
hangs, so the retry loop is doing real work even though the first attempt's
file was already good. Bound it and check the trailer rather than the exit code.

`team_collision_scan.py`: **0 flags on every CSV-feed set**, 47 on eBay. The
real ones were dropped (PSG under `jordania` x6 across IT and ES, Kerala
Blasters under `india` x2, Peñarol/Nacional/Boca under `uruguay` x4, Zakho SC
under `iraq`, CSD Municipal under `guatemala`, Gabrovo under `bulgaria`, EC
Vitória under `brasil`, three Thai clubs under `tailandia`, a MIFA **Malaysia**
shirt under `india`, and an **Arsenal** shirt under `inglaterra` that was in the
IT *ADD* set, not NEW). The documented filler-name keepers are Burnley/England,
Parma/ITALY x4, Everton/England x4 and Fulham/England as always. One the scan
could not see: **`newcastle|home|2019` is Newcastle United *Jets*, the Australian
A-League club** -- the flag said `australia`, which reads like the usual
country-word noise, and only the title makes it a different club.
`ebay_check_stale.py`: **31 of 200 (15.5%)**, above the 9.5-12% band of the last
week but not an outlier worth acting on yet.

**`retro_extract.py` still reads "Como 1907" as the season 1907.** Two picks
(`como|home|1907`, `como|away|1907`, both at the $28.98 template price) came
through with that season. The README's own false-positive list says this was
fixed by masking the matched `TEAM_PATTERNS` span before season detection, and
the mainline `pick.py` path does not show it -- so the mask is either not
applied or not effective on the retro path. Dropped by hand this pass;
**worth a real look next time rather than another hand-drop.**

`refresh_boots.py`: 77 new, 43 dropped, 213 price changes, FutbolEmotion feed
refreshed cleanly (no WARNING line), legacy `{fe_kept: 60, forum_kept: 58,
forum_dropped: 2, products_removed: 1}` -- but its colour step reported
**`ok: 0, errors: 8`** on the 8 new boot photos, the first nonzero error count
in a while; not blocking (those boots fall back to a brand colour) but if it
repeats it is a real extractor or CDN problem. `refresh_gear.py`: guantes 3 new
/ 5 dropped / 29 price changes, pelotas 1 / 10 / 23, ropa 29 / 140 / 330,
entrenamiento 6 / 10 / 21; `check_gear_ids.py` OK. Tickets: 5 new events, 10
dropped, every venue lookup a Wikidata miss again so `venue_cities.json` is
unchanged. Price drops: 664 across the seven sections (camisetas 57, botas 19,
entradas 542, ropa 38, guantes 3, pelotas 4, entrenamiento 1); Telegram
published 3 -- the `.env.local` fix from 09-27 is holding. Dominant colours:
66 new, 0 errors.

## Daily pass (2026-09-29) -- "Bayern Monaco" is Munich, and the back-only photo is the single biggest retro false positive

All 15 Awin jersey feeds + the 5 Rakuten Brazil stores + the 2 TradeTracker
stores + one `ebay_mine_cycle.py` batch per marketplace (rotation ES, US, IT --
day-of-year 272 mod 3 = 2). Soicos skipped again -- no `claude-in-chrome`.
Umbro (MID 41001) still absent from the Rakuten FTP listing (14th pass).
**116 new products** (10 FansJerseyHub current, 0 kids, 0 women, 106 eBay retro
-- 6729 -> 6842 blocks after three merges); `tsc`/dupe-id/duplicate-URL/build
all clean. Store and currency censuses clean, `teamMeta` clean after one fix.
Quota was healthy all night: `rate_limit/` read 3040/5000 at 06:08 UTC and
4640/5000 after the window rolled, **all three marketplaces completed 20/20
with zero 429s** -- ES 185/384 cycle 1, US 222/384 cycle 4, IT 197/384 cycle 1.

**`team_collision_scan.py` has a language false positive worth naming: in
Italian, Bayern Munich is "Bayern Monaco".** 20 of the 35 eBay IT flags were
`bayern|* -> monaco ('Monaco')` on perfectly genuine Bayern shirts, because
`monaco`'s `TEAM_PATTERNS` entry matches the Italian name of the *city*. Two of
them (`bayern|home|1975`, `bayern|home|1991/93`) were nearly dropped by an
automated re-run of the same heuristic over the retro NEW set before the titles
were read. **Any scan that compares a team name against another team's pattern
needs to survive the fact that one club's name is another club's city in a
third language** -- do not act on this scan's output without reading the title.
Of 90 eBay flags total, 51 were real and dropped (PSG under `jordania` x8,
Spanish/Italian/English clubs under their country keys, Peñarol/Nacional/Boca
under `uruguay`, Kerala Blasters under `india`, Gabrovo under `bulgaria`); the
documented filler-name keepers (Burnley/England, Parma/ITALY x4, Everton x4,
Fulham/England, PSG/Qatar Airways) held. **0 flags on every CSV-feed set**, as
always.

**The back-only photo is not one seller's quirk -- it is the single largest
false-positive class in eBay retro.** The 09-28 entry found it as a three-listing
pattern (`Maglia HOME Shirt ...`, wooden hanger, white slat wall) and wrote the
rule "the tell is not the word retro, it is that the photo never shows the
front". Reviewing all 189 retro candidates by photo this pass, **25 of the 59
hand-drops were back-only photos** across at least a dozen unrelated sellers --
more than every other reason combined. The shape is always the same: a player
name and number fill the frame, so the listing looks informative while showing
nothing that can be verified. There is no title signal for it, so it cannot be
automated; **budget for the photo pass, it is where the value of this step is.**
A related sub-class: a back-only photo often *also* hides a different club --
`italia|away|1995/96` (Del Piero) and `italia|away|1997/98` (Zidane) are
**Juventus**, `italia|home|1998/99` (Totti) is **AS Roma**, `italia|third|2006/07`
(Pirlo) is **AC Milan**. One seller files Serie A club shirts under `italia` and
photographs only the back; the national-team crest would have settled all four
instantly had the front been shown.

**Three new title filters, all cheap and all real.** Added to the retro pre-pass
(not to `extract.py` -- these only matter for the retro dimension):
- **reissue/reprint**: `ristampa` (Italian), `reimpresión`, `reprint`, `reissue`.
  Caught 3 outright plus, by eye, a "Score Draw official retro" England 1996/97,
  an adidas **Originals** Real Madrid 1984 Zanussi and an Umbro Man Utd 1998 --
  same call as the Denmark-86 heritage reissue already on the blocklist.
- **signed/match-worn**: `firmata`/`firmado`/`signed`/`autograf*`, `match worn`.
  A signed Aston Villa 2021 at EUR160.94 is priced for the signature, not the
  garment -- useless on a price-comparison site, same reasoning as the $699
  Sevilla ceiling that produced `MAX_JERSEY_PRICE`.
- **women's cut leaking into the men's retro pass**: `RETRO_EXCLUDE_RE` does not
  filter women's the way `EXCLUDE_RE` does (deliberate -- those are real
  products), but since 2026-09-28 women's is its own dimension with its own
  miner, so a `donna`/`mujer`/`women's` title in the *men's* retro set is now
  simply misfiled. 11 caught by regex and 1 more by eye (`Woman L`, singular --
  the regex wanted `women`).

**`retro_extract.py` still reads "Como 1907" as the season 1907** -- third pass
running, `como|home|1907` and `como|away|1907` again. Dropped by hand again. The
README has claimed since August that masking the matched `TEAM_PATTERNS` span
before season detection fixed this; it demonstrably has not on the retro path.
Also seen once more: `juventus|home|1905/05` out of "Juventus 2005 Home
Centenario 1905-2005".

**Shop Real Betis' `size` column is now empty in every one of its 1931 rows**,
so `pick.py` returned **zero** picks -- the exact silent-failure mode the README
warns about ("running with wrong columns doesn't error, it returns zero picks").
It only surfaced because yesterday's pick file was still on disk and showed a
fixed `S,M,L,XL,XXL` range, which is `pick_no_size.py`'s fallback, not a real
size list. Re-run with `pick_no_size.py` it produced the same 5 real picks as
every other day. **Check a zero against yesterday's file, not against
plausibility** -- this store legitimately returns few picks, so "0" did not look
wrong on its own. The 09-27 `stock=0` filter held: 1149 of 1931 rows sold out,
782 kept.

**`ebay_check_stale.py` reports "quota hit or network trouble" for both, and
they need different responses.** It stopped after 41 of 200 offers; reading
`rate_limit/` immediately after showed `buy.browse remaining=4200/5000`, so it
was network, not quota -- a plain re-run then completed 200/200. Combined 241
checked, 21 dead (8.7%), just under the 9.5-12% band. **Read the rate-limit
endpoint before believing that message**; one of its two branches is retryable
in the same run and the other is not.

**The 09-28 "Third Away" fix produced this pass's only new current products.**
FansJerseyHub calls the third kit "Third Away"; with `third` now beating `away`,
9 genuinely new third kits appeared that the catalog had never had a slot for
(Nottingham Forest, Olympiacos, Paris FC x Jefe, Cruzeiro, Fulham, Palmeiras,
Haiti, Málaga, Braga) -- all photo-verified with correct crest, supplier and
sponsor, and none of those teams had *any* third on file. A 10th
(`atleticonacional|third` 2026/27) came out of the season-conflict set and is a
genuinely different shirt: grey/black Nike against the green 2025/26 already on
file, confirmed against that product's own photo. **This is what a
classification fix looks like a day later -- not a diff, a gap that fills in.**

**eBay current produced zero new products.** Three listings were blocklisted by
photo: an "England third" on eBay ES that is a **New England Revolution** shirt
("EST. 1996", tag reads `NE 3 JSY AU` -- the Revolution are not a TeamKey, so
there is nothing to re-file it under), a Como 1907 away invented as an "Edizione
Champions League" for a club not in the Champions League (same tell as 09-28),
and a Croatia away 2026/27 that is an adidas **Originals trefoil** lifestyle
jersey (the 09-24 Japan / 09-28 Argentina class). Conflicts skipped as
documented noise: `manutd|goalkeeper` on all three marketplaces (older stock),
`espana|training` and `inglaterra|away` (unverifiable season, 2nd pass),
`iraq|home`, `caboverde|home` (sells home *and* away), `brasil|prematch` (item
id already on the product), `riverplate|training`, `celtavigo|third` (older
stock). `wolves|home` 2026/27 was skipped for a reason worth recording: real
SUDU shirt with the real MIDNITE sponsor, but printed **RAUL #9** -- Jiménez
left Wolves in 2024 -- and a heraldic coat of arms where the current crest is a
wolf head. **Two anachronisms beat one plausible supplier.**

**The duplicate-URL diff earned its keep again: 3 new collisions, all the
bare-year-twin class.** `brasil-retro-2006-home` vs `…-200607-home`,
`astonvilla-retro-2018-third` vs `…-201819-third` (the classifier compares the
exact generated id, so it cannot see these), plus
`pumasunam-away-202526`, whose only offer was the FansJerseyHub "Third Away"
that now correctly belongs to `pumasunam-third-202526`. All three un-created,
the Brazil one's unique eBay ES offer moved onto the two-year product, and **all
three given `PRODUCT_ID_ALIASES` entries** -- these are merges, not deletions of
things that should never have existed, so the favorite has a legitimate
successor. Net 259 cross-product duplicate URLs, **below** HEAD's 261.

**`brighton` had no `TEAM_LEAGUE` entry and nothing had noticed for lack of a
product.** Creating `brighton-retro-201314-away` was the first Brighton product
in the catalog, and `check_team_leagues.py` immediately flagged it -- without an
entry, `teamMeta` treats a key as a *national team*, so Brighton would have been
served as a country. Added `brighton: "premier-league"`. **A new team key is a
metadata change, not just a product** -- run that check after any pass that
creates a team's first product.

`ebay_gb_retro.py`: 300 fichas reviewed, **103 with the same model on eBay UK**
(34%, in line with the ~40% of the 09-28 first batch), 2882 single-store retro
products left to check. Three were dropped before applying -- two youth sizes
("Youths Small 128", "Boys") and one `Ladies` -- so this pass needs the same
kids/women filter the main retro pass has; 100 applied. Spot-checked 5 by photo
(Sweden 24/25 away, Roma 14/15 away, Valencia 22/23 away, Real Madrid 14/15 and
19/20 thirds), all genuine and correctly matched on team, kit and season.

**CSV feeds: zero new products for the 9th time** apart from the FansJerseyHub
thirds above, across all 15 Awin stores, the 2 TradeTracker and the 5 Rakuten
ones. All season conflicts were documented noise, and six were verified as the
*exact same offer already on file* rather than assumed (AdidasPT Tiro 25 x2,
Inter Miami on both BSTNs, ForumSport Alaves, FansJerseyHub Sunderland);
`noruega|home` 2025 is now the **14th** pass, the ForumSport `barcelona|prematch`
photo is still dated `20240702` in its own filename, and `internacional|home`
and `realbetis|training` are older stock as always. DecathlonIE and ProSoccer
genuine zeros as always. Rakuten's five files all arrived with a matching `TRL|`
count (Santos needed 2 attempts).

Women's pass: 189 picks across 13 stores, **0 new products**, offers refreshed
in 9. One conflict is structurally unresolvable and should stop being
re-litigated: `barcelona|third` women's 2026/27 against the 2025/26 on file --
the women's id convention (`{team}-{type}-women`) **has no season in it**, so a
new season cannot become a new product and the only options are overwrite or
skip. Skipped.

Kids: exactly one new candidate across all three marketplaces
(`brasil|away` on eBay ES), dropped -- "infantil 9-12M" is **babywear**, not the
kids sizing this catalog uses. 117 existing kids offers refreshed/inserted.

`refresh_boots.py`: 99 new, 33 dropped, 294 price changes, FutbolEmotion feed
refreshed cleanly (no WARNING line), legacy `{fe_kept: 59, forum_kept: 58,
fe_dropped: 1, products_removed: 1}`; colour step `ok: 16, errors: 0` -- back to
zero after 09-28's first nonzero count, so that was transient.
`refresh_gear.py`: guantes 20 new / 6 dropped / 37 price changes, pelotas 16 / 0
/ 33, ropa 206 / 39 / 291, entrenamiento 26 / 12 / 43; `check_gear_ids.py` OK.
Tickets: **0 new and 0 dropped** out of 2573 events, and every venue lookup was
a Wikidata miss again so `venue_cities.json` is unchanged (5th pass). Price
drops: 4673 across the seven sections (camisetas 79, botas 14, entradas 4407,
ropa 143, guantes 13, pelotas 13, entrenamiento 4); Telegram published 3.
Dominant colours: 194 new, 0 errors. GTINs: 2264 of 12273 offers (18.4%).

## Daily pass (2026-09-30) -- the eBay quota was gone before the run started, and the 24h cache is not enough

All 15 Awin jersey feeds + the 5 Rakuten Brazil stores + the 2 TradeTracker
stores. Soicos skipped again -- no `claude-in-chrome`. Umbro (MID 41001) still
absent from the Rakuten FTP listing (15th pass). Pro:Direct ES skipped as
designed (its cron is Sunday 04:00 and it was added 09-29, so the file does not
exist yet; next build 2026-10-04). **3 new products** (2 CSV current, 1 women's,
0 kids, 0 eBay -- 6839 -> 6842 blocks); `tsc`/dupe-id/duplicate-URL/build all
clean, `teamMeta` clean (362 teams), `check_retro_kit`/`check_women_type`/
`check_gear_ids` all OK.

**All three eBay marketplaces advanced ZERO teams, and so did every other eBay
step.** `rate_limit/` read `buy.browse 0/5000` at 06:08 UTC and **still 0/5000
at 08:30** -- ninety minutes after the window rolled at 07:00. US, IT and ES
each stopped after 3 consecutive rate-limited teams (US stays 222/384 cycle 4,
IT 197/384 cycle 1, ES 185/384 cycle 1); no cycle-state file changed, so there
was nothing to commit. `ebay_gb_retro.py` cut its batch at 0 fichas and
`ebay_check_stale.py` checked **0 of 200**.

**That last one corrects the 09-27 note.** It claimed the stale checker's
`getItem` calls "bill to a different resource than search". Today every other
resource was untouched at full limit -- `buy.browse.item.bulk` 5000/5000,
`buy.feed` 10000/10000, the whole TradingAPI list at 5000/5000 -- and
`buy.browse` alone was 0. The stale checker got nothing. **`getItem` on the
Browse API bills to `buy.browse` like search does**; 09-27's 200/200 run
happened on a quota that was not really exhausted, not on a separate budget.

**The `revalidate` 3600 -> 86400 fix is already in place (b8c2495, 09-27) and
the quota still drained.** It held for two days (09-28 `remaining=4790`, 09-29
`3040` then `4640`) and then stopped holding. The arithmetic says why it cannot
be relied on: the catalog carries **7132 distinct eBay item ids**, and
`/api/ebay-shipping` caches per item id, so a single complete crawl of the
product pages costs 7132 calls against a 5000/day cap -- **over the limit even
with a perfect 24-hour cache and zero repeat visitors**. Raising the TTL again
changes nothing; the fix has to cut the number of *distinct* items fetched or
raise the cap. Options worth the user's call, cheapest first: skip the live
lookup for crawler user-agents (Googlebot executes JS and is named in b8c2495's
own message as a trigger); only fetch on user interaction rather than on render;
precompute shipping into a data file the way `offerGtins.json` works; or ask
eBay to raise the 5000/day application limit. **Do not just bump `revalidate`
again -- that lever is already pulled.**

Because no new eBay teams were mined, the accumulated `current/kids/retro_picks.json`
files hold exactly yesterday's data, so the eBay insertion paths were skipped
on purpose: re-running them would re-apply identical offers at prices that are
days old. **A cumulative pick file with zero new rows is not a reason to
re-import it.**

**CSV feeds produced two genuinely new current products, both out of the
season-conflict set, both verified against the existing product's own photo.**
`corinthians-away-202627` (FootStoreES, Nike IM7010-010): the 25/26 on file is
plain black with white raglan panels and a centred crest, the 26/27 is black
with white pinstripes and a left-chest crest. `feyenoord-home-202627`
(FansJerseyHub): same red/white halves as the 25/26, but the new one adds
**black shoulder yokes and black collar trim** that the 25/26 does not have --
the existing product's stored photo is a BACK view, so a front view had to be
pulled from the same store's image series before the call could be made.
**When the photo on file is a back view, fetch another one rather than
comparing a front against a back.**

**One new product candidate dropped and blocklisted: `hamburg|away` 2026/27.**
Real HSV diamond crest, real HanseMerkur sponsor, real Plan International sleeve
patch -- and the adidas mark is the **Originals trefoil** on both the chest and
the neck label, with **CLIMACOOL** on the hem and "MADE IN THAILAND" inside.
Fourth pass in a row for this exact class (Schalke/Paris FC 09-27, Argentina/
Como 09-28, Croatia 09-29). **A match jersey never carries the trefoil**, and
the real crest and real sponsor are what make these worth blocklisting by slug
rather than trusting the next pass to catch them again.

**The four documented heritage reissues showed up again and were kept out of
the ADD sets**: `chile|home` 93/94 on both adidas feeds, `liverpool|away` 95 on
both BSTNs, `manutd|away` 90/92 on BSTN UK, `dinamarca|goalkeeper` 86 on
FootStoreES. The bare-2-digit-suffix scan also flagged 5 DeporteOutlet rows that
are **style codes, not seasons** (`756502-03`, `773344-01`, `P2GABX08-43`) --
that regex ends on `\d{2}$`, so any title ending in a hyphenated SKU trips it.
Read the suffix before dropping.

**Of 21 CSV season conflicts, 5 were verified as the byte-identical offer
already on file** (ForumSport Alaves, AdidasPT Newcastle + Juventus "Tiro 25",
Inter Miami on both BSTNs -- same URL, same product id), rather than assumed.
The rest were older stock: `noruega|home` 2025 is now the **15th** pass, plus
the FansJerseyHub "Third Away" 25/26 set (Benfica, Porto, Sunderland, Crystal
Palace, Inter Miami, Panama) against 26/27 already on file, `internacional|home`,
`realbetis|training` and the ForumSport `barcelona|prematch` photo still dated
2024 in its own filename.

**`team_collision_scan.py` takes a DIRECTORY, not a pick file** -- pointing it
at `/tmp/picks/X_ADD.json` prints `0 flagged` three times and scans nothing. The
zero looked exactly like the genuine zero this scan has produced on CSV feeds
for nine passes, which is what made it worth catching. Re-run against a merged
`current_picks.json` in a temp dir, and **sanity-check the scan by feeding it a
known collision first** (an "Arsenal FC England" title under `inglaterra` must
flag `arsenal`): 0 flags on every CSV-feed set, now actually measured.

**Shop Real Betis: `size` is empty in all 1931 rows for the second pass running**,
so `pick_no_size.py` again, and the same 5 real picks came out. The 09-27
`stock=0` filter held (1149 sold out, 782 kept). New this pass: its **home and
away picks both have an empty `imageURL`** in the feed and were correctly
dropped by `split_picks.py`'s `no_image` guard, leaving only GK and third in the
ADD set. Not a pipeline bug -- the feed row genuinely has no photo.

Women's pass: 195 picks across 13 stores, **1 new product**
(`barcelona-training-women`, Nike HJ6998-552 Strike Dri-FIT, real crest and real
Spotify sponsor, women's cut on a female model), offers refreshed in 9 stores.
The structurally-unresolvable conflict is unchanged and should stop being
re-litigated, but it now has a **newer-season** instance worth naming: ForumSport
offers Real Madrid women's **26/27** against the 25/26 on file, and because the
women's id convention (`{team}-{type}-women`) carries no season, the only options
are overwrite or skip. Skipped, consistent with 09-29's Barcelona third -- but
note the trade-off differs when the pick is *newer* than what is on file, since
skipping leaves the product permanently showing a stale season.

`refresh_boots.py`: 73 new, 30 dropped, 1027 price changes, legacy
`{fe_kept: 59, forum_kept: 58}`, colour step `ok: 21, errors: 0`. **It printed
the `WARNING: no se pudo refrescar el feed de FutbolEmotion` line (read
timeout)**, so that store's sizes/stock are a day stale.
`refresh_gear.py`: guantes 7 new / 3 dropped / 250 price changes, pelotas 19 /
3 / 479, ropa 158 / 41 / 3973, entrenamiento 19 / 14 / 1087; `check_gear_ids.py`
OK. Tickets: 6 new events, 12 dropped, of 2567; every venue lookup a Wikidata
miss again so `venue_cities.json` is unchanged (6th pass). Price drops: 7466
across the seven sections (camisetas 165, botas 92, entradas 3713, ropa 2286,
guantes 52, pelotas 301, entrenamiento 859); Telegram published 3. Dominant
colours: 4 new, 0 errors. GTINs: 2279 of 12667 offers (18.0%).

## Daily pass (2026-10-01) -- `retro_offer_merge.py` had no ageGroup guard, and the eBay stale rate tripled

All 15 Awin jersey feeds + the 5 Rakuten Brazil stores + the 2 TradeTracker
stores + Pro:Direct UK + one `ebay_mine_cycle.py` batch per marketplace
(rotation IT, ES, US -- day-of-year 274 mod 3 = 1). Soicos skipped again -- no
`claude-in-chrome`. Umbro (MID 41001) still absent from the Rakuten FTP listing
(16th pass). Pro:Direct ES skipped as designed (no `/tmp/feeds/PRODIRECT_ES.csv`;
its Sunday 04:00 cron next builds 2026-10-04). **115 new products** (19 CSV
current, 13 women, 0 kids, 2 eBay current, 76 eBay retro net of merges -- 6655
-> 6753 blocks after the un-creations below); `tsc`/dupe-id/duplicate-URL/build
all clean, `check_retro_kit`/`check_women_type`/`check_gear_ids` OK, `teamMeta`
clean (362 teams).

**All three eBay marketplaces completed 20/20 with zero 429s** -- IT 217/384
cycle 1, ES 205/384 cycle 1, US 242/384 cycle 4. `rate_limit/` read
`buy.browse remaining=4740/5000` at 08:08 UTC before the batches and **4999/5000
after them**, having spent well over a thousand calls in between. The counter
went UP across a run that definitely consumed quota, so **the rate-limit endpoint
is not a reliable live meter** -- useful as a rough go/no-go signal at the start
of a run (09-30's flat `0` was real), useless for attributing consumption. Do not
reason about what a run cost from the delta.

**The real find: `retro_offer_merge.py` writes men's picks into women's and kids
retro products.** Its identity key is the generated id
`{team}-retro-{seasonSlug}-{type}`, which carries no age group, so a men's eBay
retro pick lands on whichever block has that id -- and the catalog has
age-grouped retro products sharing exactly those ids. **19 blocks were hit
tonight** (13 women's, 6 kids), and `roma-retro-202324-home` (an `ageGroup:
"women"` product) had its *only* offer replaced by a men's eBay one, leaving a
women's product advertising a men's shirt. All 19 reverted to their HEAD
content, and the script now skips any block containing `ageGroup:` -- the same
guard `refresh.py` has had for kids since the start. This was invisible to every
existing check: ids were unique, the TS compiled, and the duplicate-URL diff
only caught it because the men's offer *also* landed on the men's twin. **An id
that does not encode a dimension cannot be used as that dimension's key.**

**`ebay_check_stale.py`: 80 of 200 dead (40%)**, against a 9.5-12% band all
month and an 18% all-time high on 2026-08-28. Checked rather than assumed: five
of the reported-dead ids were re-queried directly against Browse `getItem` and
all five returned a real `errorId 11001 "The specified item Id was not found"`,
so the rate is genuine churn, not a checker fault. Worth watching -- if it holds
at this level the catalog's eBay half goes stale roughly three times faster than
the stale checker's 200/day cycle can walk it.

**`retro_gen.py` run once per marketplace produces duplicate ids.** The same
retro shirt listed on two eBay sites generates the same `{team}-retro-{season}-
{type}` id twice, and the per-marketplace loop inserted both. 12 duplicate ids
this pass (13 of the 114 retro candidates shared an image URL across IT/ES);
merged into one block each with both offers. **Dedupe across marketplaces before
generating, not after.**

**The duplicate-URL diff earned its keep again: 11 new collisions.** Seven were
the bare-year-twin class the NEW-vs-MERGE classifier structurally cannot see
(`dortmund-retro-2021-third` vs `...-202122-third`, same for intermilan 2021,
lazio 2018, rbleipzig 2020 home+away, roma 2019, fiorentina 1992) -- all seven
were created tonight, all seven un-created, and in every case the offer was
already on the two-year product so nothing was lost and no
`PRODUCT_ID_ALIASES` entry was needed. The other four were pre-existing sibling
pairs that tonight's refresh wrote a second copy into
(`juv-goalkeeper-third-202526`/`juventus-goalkeeper-home-202627`, the two
Flamengo away twins, `estunis`/`tunez` third, the two Roma 2023/24 homes); each
had exactly one side where the URL was new tonight, so removing that side
restored HEAD's assignment. Net cross-product duplicate URLs **3, below HEAD's
4**. The four pre-existing sibling pairs are a real structural duplicate worth
a separate look, not a nightly fix.

**`ComoFC` vs `ComoFCShop` -- the double-spelling trap, caught the same night
instead of a week later.** `refresh.py` reported `Inserted: 6, Replaced: 0` for
Como, which is impossible for a store that already had offers on those exact
products. The store-name census said why: the catalog spells it `ComoFCShop`
(15 offers) and the pipeline had just created 6 orphans under `ComoFC`. Removed
and re-applied under the right name (`Replaced: 6`). **A pure-insert count on a
store that should mostly refresh is the tell** -- this is the third merchant
(after the two found 09-15 and 09-16) where the feed name and the catalog name
differ, so check the census before applying a store you have not touched
recently.

**`apply_women.py`'s dry-run summary lies.** Without `--apply` it printed
`SECO: 0 fichas nuevas`; with `--apply` the same input produced **13 new
products** (all real, all photo-verified: Arsenal home/away/training, Juventus
home/away/third, Hungary home/away, Barcelona and Real Madrid prematch,
Frankfurt third, Roma third, Strasbourg home -- every one a women's cut on a
female model with the right crest and sponsor). The per-store `new_products:`
lines are correct; only the final summary line is wrong. **Do not use the dry
run to decide whether a women's pass needs photo review** -- it will tell you
there is nothing to review.

**One rugby shirt caught at the photo gate.** Pro:Direct UK's "Macron Scotland
26/27 Home Replica Shirt" under `escocia|home` is **Scottish Rugby**: the crest
is the SRU thistle, not the SFA lion rampant, the sponsor is Arnold Clark and the
supplier Macron (Scotland's football team is adidas). Exactly the class the
README has warned about since August, and the first one in weeks that got all
the way to a generated block before the photo stopped it.

**Other drops, all photo-verified**: `croacia|prematch` on FootStoreES is an
adidas **Originals trefoil** shirt (4th instance of that class, after Japan
09-24, Argentina/Como 09-28, Croatia 09-29 -- and note this one came from a
*licensed retailer*, not a dropship eBay seller, so the tell is the garment, not
the source); `dinamarca|goalkeeper` 86 is the documented heritage reissue, 2nd
pass; `liverpool|away` 95 on both BSTNs kept out of the ADD sets as always.
On eBay: VfB Stuttgart "third" and "away" 26/27 from the $28.98 template line --
the seller's "away" is a black/gold shirt while the catalog already holds
Stuttgart's REAL 26/27 away (red/white geometric), which makes the matched
gold colourway sold as "third" unverifiable; **the same seller's Stuttgart HOME
is the genuine white Jako shirt, so this is a per-listing drop, not a per-seller
one**. Also `como|away` 2026/27 (trefoil + a UCL sleeve patch for a club not in
the Champions League, 3rd pass under this key) and a **Juventus** shirt that
`team_collision_scan.py` found sitting under `torino|away` -- "Torino City Flag"
in the title, and it had already been applied before the scan ran. All
blocklisted.

**Run `team_collision_scan.py` BEFORE applying, not after.** The Juventus/Torino
offer above was in the ADD set, applied, and then flagged -- it had to be pulled
out of `products.ts` by hand. The scan is cheap and the fix after the fact is
not. Sanity-checked the scan again by planting an "Arsenal FC England" title
under `inglaterra` (it flagged); **0 flags on every CSV-feed set** for the tenth
pass, 31 on eBay of which the real ones were dropped (Leeds under `bournemouth`,
an AliExpress Fulham, Newcastle **Jets** under `newcastle`, an Italy/Zaccagni
shirt under `lazio`) and the documented filler-name keepers held (Everton/
England, Lazio/Italy, Sunderland/England, PSG/Jordan-the-brand).

**eBay retro photo pass: 114 candidates, 31 dropped, and back-only photos were
again the single biggest class (17 of 31)** -- the 09-29 finding reproduces
exactly. The rest: 6 malformed season keys (`1905/05` from "Centenario
1905-2005", `2015/15`, `2015/17`, `2023/23`, `2024/45`, `2023/34` -- all from
`detect_season` reading two unrelated years as a range), 3 where the photo
showed a different kit type than the title claimed (a navy AIA Spurs **away**
sold as 2018 home, a yellow Arsenal **away** sold as a 2023 third), 1 wrong team
(an **Ecuador** shirt under `valencia` -- "Enner Valencia" is a player name, the
same class as Jordan/Brazil), 1 reissue ("reedición", a word `RETRO_EXCLUDE_RE`
did not have), 1 signed (visible autographs, title said only "auténtica"), 1
kids/amateur reprint, and 1 that was **not a garment at all**: a $18.99 "Name
Set Heat Transfer Choose Player" -- lettering, not a shirt, the same class as
the sponsor patch that produced `MIN_JERSEY_PRICE` back in August.

**`ebay_gb_retro.py`: 300 fichas reviewed, 66 with the same model on eBay UK
(22%)**, below the ~34-40% of the first two batches; 1959 single-store retro
products still unchecked. The kids/women filter the 09-29 entry asked for still
is not there, and it cost two offers again (a "Boys" Club Tijuana and a Castore
"Size 12UK"), both pulled by hand after insertion. Spot-checked 4 by photo
(Ajax 24/25 away, Blackburn 18/19 home, Algeria 2022 home, Arsenal 16/17 away),
all genuine and correctly matched.

**CSV feeds produced 19 new products, the most in a month, and 15 of them are
Pro:Direct UK's first real nightly pass** (added 09-30, 198 offers inserted
against the 18 it had). Genuinely new kits with no slot on file: Wolves away and
third (SUDU/DEBET), Gladbach third (125 Jahre), Lens third (120ème
anniversaire), Shakhtar third, Lille prematch, Athens Kallithea third, plus
eight 26/27 kits that came out of the season-conflict set and are visibly
different shirts from what is on file (Chelsea home, Everton away + third,
Feyenoord away + third, Fenerbahçe third, Galatasaray away, Marseille home).
AdidasES gave Japan 26/27 home, AdidasPT Newcastle 26/27 home, FootStoreES
Chivas 26/27 home and Croatia's Tiro 26 training. The rest of the 42 conflicts
were documented noise: `noruega|home` 2025 is now the **16th** pass, the
ForumSport `barcelona|prematch` photo still dated 2024, `internacional|home` and
`realbetis|training` older stock, the FansJerseyHub "Third Away" 25/26 set
against 26/27 on file, and the AdidasPT Tiro 25 / Inter Miami / Alaves exact
duplicates. DecathlonIE and ProSoccer genuine zeros as always.

**Rakuten: check the trailer, not curl's exit code -- the README said so and the
first attempt ignored it.** A fetch loop that keyed on `curl`'s status reported
`FAIL` for all five Brazil stores; the files were fine. Re-run with the trailer
check, **all five arrived on the first attempt** with `TRL|` counts matching
their rows (Santos 8380, Inter 4138, Cruzeiro 979, Timão 431, PST 2970).

**Shop Real Betis' `size` column is empty in all 1931 rows for the third pass**,
so `pick_no_size.py` again (note its argument order differs from `pick.py`:
`csv price title link image out`, not `csv price shipping out ...`); the same 5
real picks, and the 09-27 `stock=0` filter held (1149 sold out, 782 kept).

Women's pass: 219 picks across 13 stores, **13 new products** (see above),
offers refreshed in 9 stores. The structurally-unresolvable conflict is
unchanged and was skipped again without re-litigating (`realmadrid|home` and
`barcelona|third` 26/27 against 25/26 on file -- the `{team}-{type}-women` id
has no season).

Kids: **zero new products** -- all 35 eBay kids picks mapped to existing kids
blocks (17 offers inserted, 13 refreshed). Six picks dropped first: two
shirt-and-shorts **sets** with a printed Son #7, three player-printed shirts
(Declan Rice, Haaland in toddler 3T, Burkardt) and nothing else. Worth noting a
regex overreach caught in review: a `\bkit\b.*\b(size|talla)\b` filter also
matched a perfectly normal "Fiorentina ... Home **Kit** NWT **Size** 8Y", which
is one jersey. **"Kit" in an eBay title usually means the shirt, not a set** --
the set tell is "shorts"/"set corto"/"conjunto".

`refresh_boots.py`: 69 new, 61 dropped, 115 price changes, legacy
`{fe_kept: 58, forum_kept: 55, forum_dropped: 3, products_removed: 1}`, 47
products fused via 308 redirects, colour step `ok: 44, errors: 0`, and **no**
FutbolEmotion WARNING line (feed refreshed cleanly).
`refresh_gear.py`: guantes 41 new / 3 dropped / 87 price changes, pelotas 51 /
10 / 157, ropa 319 / 52 / 1035, entrenamiento 15 / 10 / 688; `check_gear_ids.py`
OK. Tickets: 62 new events, 37 dropped, of 2592; every venue lookup a Wikidata
miss again (7th pass) so `venue_cities.json` is unchanged. Price drops: 5650
across the seven sections (camisetas 107, botas 34, entradas 4370, ropa 1000,
guantes 35, pelotas 84, entrenamiento 20); Telegram published 3. Dominant
colours: 90 new, 0 errors. GTINs: 2347 of 13617 offers (17.2%).

## Daily pass (2026-10-02) -- the eBay blocklist never worked on IT/ES, and women's cuts were becoming men's retro fichas

All 15 Awin jersey feeds + the 5 Rakuten Brazil stores + the 2 TradeTracker
stores + one `ebay_mine_cycle.py` batch per marketplace (rotation ES, US, IT --
day-of-year 275 mod 3 = 2). Soicos skipped again -- no `claude-in-chrome`.
Umbro (MID 41001) still absent from the Rakuten FTP listing (17th pass).
Pro:Direct ES skipped as designed (no `/tmp/feeds/PRODIRECT_ES.csv`; Sunday
04:00 cron next builds 2026-10-04) and **Pro:Direct UK skipped too** -- its file
is from 09-30 18:59, ~35h old, past the documented 24h rule. **23 new products**
(0 CSV current, 0 women, 0 kids, 1 eBay current, 22 eBay retro -- 6753 -> 6776
blocks); `tsc`/dupe-id/duplicate-URL/build all clean, `check_retro_kit`/
`check_women_type`/`check_gear_ids` OK, `teamMeta` clean (362 teams).

**All three eBay marketplaces completed 20/20 with zero 429s** -- ES 225/384
cycle 1, US 262/384 cycle 4, IT 237/384 cycle 1. `rate_limit/` read
`buy.browse 4400/5000` at 06:12 UTC, which is why the eBay batches were run
FIRST and the CSV work second: the window rolls at 07:00 and 09-26/09-30 both
lost the whole night to a quota that was already drained by the live site.
Reading it again at 07:22 gave a flat `5000/5000` straight after the roll, so
10-01's "not a reliable live meter" stands -- it is a go/no-go signal only.

**The real find: every eBay blocklist entry was dead on eBay IT and eBay ES.**
The entries were written `ebay.com/itm/<id>`, but an IT link is `ebay.it/itm/
<id>` and an ES link `ebay.es/itm/<id>` -- so the substring never matched and
`is_manually_excluded()` returned False on the other two marketplaces. **This
file's own multi-marketplace section asserted the opposite** ("matched by
`ebay.com/itm/<id>` substring, which is identical across marketplaces since it
is the same global item id") -- the item id is global, the domain is not.
Proved by the Juventus-under-`torino` shirt blocklisted on 10-01 after it had
to be pulled out of `products.ts` by hand: it came straight back the next
night through eBay IT. All 57 entries normalised to a bare `/itm/<id>`, which
holds on every marketplace; the id is 12 digits and globally unique, so there
is no false-match risk. **Blocklist an eBay item by `/itm/<id>`, never with a
domain in front.**

**Women's cuts were silently becoming MEN'S retro products.** Four reached
generated blocks before a title scan caught them (Nottingham Forest 23/24 away,
Sunderland 07/08 home, Spurs 21/22 away, and an Atletico 17/18 whose title says
`taglia Donna M` outright). Root cause is dated: `mujer|women|dama|feminin`
left `EXCLUDE_RE` on 2026-09-28 so the women's pass could exist at all, and
nothing replaced it on the men's retro path. `WOMEN_SIGNAL_RE` already existed
and matches all four with no false positive on a men's title, so the fix is one
guard in `ebay_mine_full.py`'s `mine_retro` -- plus the same guard in
`ebay_gb_retro.py`, which is the kids/women filter asked for on 09-29 and again
on 10-01 after it cost two hand-pulled offers a second time. **`"boys"`/
`"girls"` had to go in a script-local regex, NOT `KIDS_SIGNAL_RE`**: a bare
`\bboys\b` would flag every **BSC Young Boys** listing, which is a real club in
the catalog -- the same self-collision class as the `\bjunior\b` vs "Boca
Juniors" bug. `GB_KIDS_EXTRA_RE` uses a `(?<!young )` lookbehind and also
catches British kid sizing (`"Size 12UK"`). While the detector was fresh it was
run over the whole catalog: **9 kids/women `eBay GB` offers from earlier passes
were still sitting on men's retro fichas** (including the exact Club Tijuana
"Boys" and Castore "Size 12UK" that 10-01 pulled by hand) -- all 9 removed,
every product kept another offer.

**Bare-year twins, caught BEFORE creation this time: 30 of 82 candidates.**
10-01 created seven of these and un-created them via the duplicate-URL diff;
checking the generated id against `products.ts` first is strictly cheaper, and
their offers were re-keyed to the real two-year season and merged (21 landed, 8
were already on file). **New sub-class worth naming: an INTRA-BATCH twin.**
`roma-retro-2012-home` and `roma-retro-201112-home` were both about to be
created in the same run, so neither was on file yet and a check against
`products.ts` structurally cannot see it -- found only by re-scanning the
candidate set against itself. The bare-year one was dropped and its offer
re-keyed into the two-year ficha, so nothing was lost.

**A slug blocklist cannot hold FootStoreES.** The Denmark goalkeeper "86"
heritage reissue reached the NEW set for the third pass running: it IS
blocklisted, but by FootStoreFR's `ued=` slug, and FootStoreES links are
unstable `pclick.php?p=` ids that carry no slug at all (documented 09-11).
`extract.py` already passes the image URL to `is_manually_excluded()`, so the
fix was only to blocklist the part that is stable in BOTH stores -- the bare
hummel style code `222880-3389`, which sits in the image filename. Same move
for the Croatia "prematch" 2026 (`kf4656`), an adidas **Originals trefoil**
shirt with a real HNS crest -- 5th instance of that class and 2nd pass for this
exact shirt. **Blocklist the manufacturer style code, not the store's slug.**

**CSV feeds produced ZERO new products**, and that is a measured zero, not a
skipped review: all 3 NEW and all 17 season conflicts were resolved by hand.
**6 of the 17 were verified byte-identical to an offer already on file** (same
URL string, not merely the same product): AdidasPT Newcastle + Juventus "Tiro
25", Inter Miami on both BSTNs, ForumSport Alaves and PlanetFoot Nashville.
`flamengo|home` "2026/27" on FootStoreES is adidas **JM5651 against JM5652 on
file -- the replica of the same 2026 kit whose authentic version is already
there**, confirmed by photo (identical hoops, crest, gold star and collar; only
the fabric and cut differ), so the "2026/27" in the title is the store's error.
The rest were older stock: `noruega|home` 2025 is now the **17th** pass, the
ForumSport `barcelona|prematch` photo still dated 2024 in its own filename, plus
`internacional|home`, `realbetis|training` and the FansJerseyHub "Third Away"
25/26 set against 26/27 on file.

**The one new eBay current product came out of the conflict set, not the NEW
set**: `riverplate-training-2026` (adidas Tiro 26, real CARP shield, adidas
PERFORMANCE logo -- note the CLIMACOOL on the hem is NOT a tell on its own, the
09-30 Hamburg drop was trefoil *plus* CLIMACOOL). The actual NEW-set entry was
dropped: `mainz|third` is the **same seller reusing one photo across two
listings**, one titled "away" (already on file as `mainz-away-202526`) and one
"third" -- byte-identical image id, so at least one of the two is mislabelled
and the shirt is already in the catalog. **A shared image id across two listings
of different kit types makes both unverifiable.**

**eBay retro photo pass: 43 candidates after the id/text filters, and back-only
photos were AGAIN the biggest class -- 16 of 43 (37%)**, the third pass running
that this reproduces. Text filters first removed 9: six malformed season keys
(`2015/15`, `2015/17`, `2023/34`, `1905/05` from "centenario 1905-2005",
`2023/23`, `2024/45`), one `REEDICIÓN`, one `firmada` (signed), and one that is
not a garment at all -- another `"Name Set ... Heat Transfer Choose Player"` at
$18.99, the identical listing class to 10-01's. A `"parches EPL"` Chelsea
Drogba shirt tripped the not-a-garment filter as a FALSE positive (those are
sleeve patches ON a real shirt) and was only settled by the photo, which turned
out to be back-only anyway. **`retro_offer_merge.py`'s ageGroup guard (added
10-01) did its job: 35 age-grouped blocks were correctly skipped.**

`team_collision_scan.py` run BEFORE applying, as 10-01 insisted: sanity-checked
again with a planted "Arsenal FC England" title under `inglaterra` (flagged),
**0 flags on every CSV-feed set for the eleventh pass**, and 49 on eBay. The
real ones were dropped and blocklisted -- Italy/Zaccagni under `lazio`,
Italy/Buongiorno under `napoli`, Man City/De Bruyne under `napoli`,
Chile/Zamorano and Racing Club/Lautaro under `intermilan`, Leeds under
`bournemouth` and Newcastle **Jets** under `newcastle` (both 2nd pass), an
AliExpress Fulham, a signed Monaco, and a Monaco listing titled both "Away" and
"Third". The documented filler-name keepers held (Everton/England, Lazio/Italy,
Napoli/Italia, Torino/Italia, Sunderland/England, Monaco/France, Lens/France,
Elche/Spain, PSG/Jordan-the-brand, PSG kids/Qatar-the-sponsor).

**`ebay_check_stale.py`: 51 of 200 dead (25.5%)** -- down from 10-01's 40% but
still double the 9.5-12% band the rest of the month held.

`ebay_gb_retro.py`: 300 fichas reviewed, **84 with the same model on eBay UK
(28%)**, up from 22% on 10-01; 86 offers inserted, 1561 single-store retro
fichas still unchecked. Spot-checked 4 by photo (Iceland 22/23 and 18/19 away,
Crystal Palace 24/25 away, Egypt 24/25 away) -- all genuine, all front views,
right crest and right supplier.

**DecathlonIE's zero was measured, not assumed** (the standing rule): its
`Fashion:size` is populated on all 41689 rows and its 25 licensed club jersey
rows are all 23/24 or 24/25, which `analyze()` correctly drops as old stock.
ProSoccer footwear-only as always. **Shop Real Betis' `size` column is empty in
all 1931 rows for the fourth pass** (`pick_no_size.py` again, argument order
`csv price title link image out`), the 09-27 `stock=0` filter held with the
identical 1149 sold out / 782 kept split, and its home and away picks again
have an empty `imageURL` and were dropped by `split_picks.py`'s `no_image`
guard. **Rakuten: all five Brazil feeds arrived first try** with `TRL|` counts
matching their rows (Santos 8380, Inter 4138, Cruzeiro 979, Timão 431, PST
2970), checked on the trailer and not on curl's exit code.

**`ComoFCShop` applied under the right name** this time -- the store-name census
was read BEFORE applying rather than after a suspicious `Inserted: 6,
Replaced: 0`, and every CSV store came back a pure refresh (`Inserted: 0`) as a
store already in the catalog should.

Women's pass: 213 picks across 13 stores, **0 new products**, offers refreshed
in 9 stores. 10-01 warned that `apply_women.py`'s dry run lies, so the zero was
confirmed the only way that holds -- by diffing the block ids before and after
`--apply`, not by reading its summary line.

`refresh_boots.py`: 108 new, 173 dropped, 713 price changes, legacy
`{fe_kept: 45, fe_dropped: 13, forum_kept: 55, products_removed: 1}`, 98
products fused via 308 redirects, colour step `ok: 68, errors: 0`, and **no**
FutbolEmotion WARNING (it mined 476 offers, so that feed was live).
`refresh_gear.py`: ropa 71 new / 215 dropped / 2393 price changes,
entrenamiento 16 / 17 / 262, pelotas 19 dropped / 276 price changes;
`check_gear_ids.py` OK. Tickets: 4 new events, 8 dropped, of 2588 -- and
**`venue_cities.json` finally moved after 7 straight passes of total Wikidata
misses**: Gürsel Aksel Stadium resolved to İzmir (Q5995439). Price drops: 5169
across the seven sections (camisetas 131, botas 323, entradas 3676, ropa 912,
guantes 60, pelotas 39, entrenamiento 28); Telegram published 3. Dominant
colours: 23 new, 0 errors. GTINs: 2362 of 14066 offers (16.8%).

## Daily pass (2026-10-03) -- three separate bugs that deleted real data without failing

All 15 Awin jersey feeds + the 5 Rakuten Brazil stores + the 2 TradeTracker
stores + one `ebay_mine_cycle.py` batch per marketplace (rotation US, IT, ES --
day-of-year 276 mod 3 = 0). Soicos skipped again -- no `claude-in-chrome`.
Umbro (MID 41001) still absent from the Rakuten FTP listing (18th pass).
**Pro:Direct ES and UK both skipped, and that is the headline**: `/tmp` was
empty at the start of the run (it is cleared on reboot), so neither weekly
file existed -- see the boots section below for what that cost.
**26 new products** (1 CSV current, 0 women, 0 kids, 1 eBay current, 24 eBay
retro -- 6776 -> 6802 blocks); `tsc`/dupe-id/duplicate-URL/build all clean,
`check_retro_kit`/`check_women_type`/`check_gear_ids` OK, `teamMeta` clean
(362 teams).

**All three eBay marketplaces completed 20/20 with zero 429s** -- US 282/384
cycle 4, IT 257/384 cycle 1, ES 245/384 cycle 1. `rate_limit/` read
`buy.browse 4300/5000` at 08:5x UTC before the batches and **2750/5000 after**
them. That delta (~1550) is in the right direction and roughly the right size,
unlike 10-01's counter that went UP across a run -- but one well-behaved
reading does not overturn 10-01/10-02: still treat it as a go/no-go signal
only, not a meter.

### 1. A missing feed made `refresh_boots.py` publish a mutilated catalog

`mine_boots.py` prints `<store>: feed not found, skipped` and carries on, and
`boots.ts` is rebuilt **entirely** from what was mined -- so a store whose feed
is absent simply ceases to exist. With no `/tmp/feeds/PRODIRECT_ES_BOOTS.json`
the run deleted **all 1.104 Pro:Direct ES offers and 692 whole products**
(3497 -> 2805) and reported it as a cheerful `products missing from today's
feed (dropped): 750`. Nothing errored. FutbolEmotion has had a guard for this
since 09-21 (falls back to the previous snapshot and prints a WARNING); no
other store did.

Fixed in `refresh_boots.py`: before writing, any store that **has** offers in
the auto-generated section of `boots.ts` but contributed **zero** today aborts
the run instead of rewriting the file. Scoped to the `AUTO-GENERATED-BOOTS-BELOW`
sentinel on purpose -- the hand-seeded Soicos blocks (NikeCL/NikeAR/PumaAR) and
ForumSport live above it and would otherwise trip the guard every single night.
Verified both ways: with the feed missing it aborts naming `Pro:Direct ES` and
leaves `boots.ts` byte-identical, and the 12 stores that did mine are not
flagged. **Boots were therefore NOT refreshed tonight** -- the three boots
files were reverted to HEAD rather than commit the deletion, and the Saturday
20:00 `--all` cron rebuilds the feed. `refresh_gear.py` and `refresh_tickets.py`
read feeds that were all present, so neither was affected.

Do not "fix" this next time by rebuilding the feed inline: with no previous
JSON, `prodirect_es_boots_feed.py` falls back to the full sitemap walk
(`if full or not os.path.exists(out_path)`), which is ~7.000 products at 0.5s
each -- about 5 hours. It was started, measured, and killed.

### 2. The retro miner had no kids filter at all, and Italian age sizes became seasons

`mine_retro()` in `ebay_mine_full.py` grew a `WOMEN_SIGNAL_RE` guard on 10-02
but never a kids one -- `ebay_gb_retro.py` has checked both since that day, so
the two retro paths disagreed. On top of that `KIDS_SIGNAL_RE` did not know
`anni` (Italian for "years") and its units-word branch required the dash to
have **no spaces**, so eBay IT's `"TAGLIA 11 - 12 ANNI"` matched nothing.

The damage is the interesting part: `detect_season` then read the age range as
a season, so **one** Union Berlin 2020/21 youth shirt (its own title says
`HOME FOOTBALL SHIRT 2020 2021 ADIDAS YOUNG M 11-12 ANNI`) was about to become
**three** retro products -- `unionberlin-retro-201112-home`, `-201314-` and
`-201516-` -- two of them sharing one image id. A Lyon `11 - 12 ANNI` kids
shirt was also headed for the men's `lyon-retro-202223-home`, which is exactly
the 10-01 damage class. **A kids age range is also a fake-season generator, not
just a kids leak.**

Fixed in three places: `anni` added and the dash loosened to `\s*[-/]\s*` in
`KIDS_SIGNAL_RE`; the kids guard added to `mine_retro()`; and `GB_KIDS_EXTRA_RE`
(the `boys`/`girls`/`Size 12UK` regex with the `(?<!young )` lookbehind that
saves BSC Young Boys) **moved out of `ebay_gb_retro.py` into `extract.py` as
`KIDS_EXTRA_RE`**, since the retro miner now needs the same filter and two
copies of that lookbehind would drift apart. Regression-checked that
`26-27`/`2024-25` seasons and `BSC Young Boys` still do **not** match.

### 3. `retro_offer_merge.py` kept one offer per product and silently dropped the rest

It did `o = offers[0]`. The same retro model is routinely listed on eBay US,
IT and ES, and each is a genuinely different offer with its own price and
shipping -- so **55 real IT/ES offers were being thrown away every pass**.
Now it loops the list; each store has its own replacement regex, so they do
not overwrite each other. Re-running after the fix inserted 42 more and
refreshed 12. Its `no such product: 11` is **not** a failure count, by the way:
that counter is shared with the ageGroup guard, so those 11 are age-grouped
retro blocks correctly refused.

**The night's false-positive class: a CLUB whose title also names its country.**
Five of them, and `team_collision_scan.py` is structurally blind to every one
because **none of these clubs is in `TEAM_PATTERNS`** -- the scan can only
report a collision between two teams it already knows. Universidad de Chile
under `chile|third` (it was the *only* NEW eBay current candidate), SD
Deportivo Quito under `ecuador|away` (kids), SonderjyskE and FC Nordsjaelland
under `dinamarca`, Grasshoppers Zurich under `suiza`. The tell is always the
title, never the key. Worth remembering before trusting a clean scan: **0 flags
means no collision between known teams, not no collision.**

**eBay retro photo pass: 46 candidates after the id/text filters, 20 dropped,
and back-only photos were AGAIN the biggest class -- 11 of 46 (24%)**, the
fourth pass running that this reproduces. Text filters first removed 11: four
malformed season keys (`2017/17`, `2023/23` x2, `2023/34` from "2023/2034"),
three reissues (`reedicion`, two "Reissue"), four kids. Note the malformed-season
rule must only reject **impossible** ranges (second year <= first, or a gap over
3): a first attempt at "second must be first+1" also threw out `2006-08`,
`2008-10` and `2010/12`, which are real national-team kit cycles. Other drops:
an AC Milan 2004/05 third printed `RONALDO 99` (he joined Milan in 2007), an
Inter listing titled both "Visitante" **and** "Tercera" (type unresolvable, same
class as the blocklisted Monaco 2018), and a white shirt sold as a Lille HOME
(Lille's home is red).

**Bare-year twins, 17 caught before creation**, all against two-year fichas
already on file, offers re-keyed. But the twin check only ran on the NEW set,
and **the duplicate-URL diff then found 8 collisions the twin check cannot
see** -- 4 where the *merge* path wrote one listing onto both a bare-year and a
two-year existing ficha (peru 2018, estadosunidos 2022, escocia 2020/21-vs-2020/22,
turquia 2006-vs-2006/08) and the 4 documented pre-existing sibling pairs. In
every one, exactly one side's URL was new tonight; removing that side restored
HEAD's assignment, and two blocks created tonight were un-created. **Run the
twin check over the MERGE set too, not just the NEW set.**

Careful with the removal: two blocks came out **empty**, because `refresh.py`
had *replaced* that store's existing offer line with the duplicate URL, so
deleting the line deleted the product's only offer. Both were restored to their
HEAD content (`estadosunidos-retro-2022-home`, `juventus-training-art-202526`).
Net cross-product duplicate URLs **3, exactly HEAD's 3, zero new**.

**CSV feeds produced exactly one new product, and the conflicts were the usual
noise, measured not assumed.** `croacia|prematch` arrived from BOTH Foot-Store
feeds as adidas **kf4659** -- and this is a KEEP, not a repeat of the `kf4656`
blocklisted on 10-02: the chest logo is the adidas **Performance** three-bars,
not the Originals trefoil, with a real HNS checkerboard crest and a `CRO` sleeve
wordmark. **The style code is the identity; two codes one digit apart are two
different garments.** Of the 19 conflicts, 5 were verified byte-identical to an
offer already on file (AdidasPT Newcastle + Juventus "Tiro 25", Inter Miami on
both BSTNs, ForumSport Alaves, PlanetFoot Nashville); `flamengo|home` "2026/27"
is **again** adidas JM5651, the replica of the JM5652 already on file (2nd pass,
photo-confirmed by the style code in the image filename); the ForumSport
`barcelona|prematch` photo is **still** dated `20240702` in its own filename;
`noruega|home` 2025 did **not** appear this pass after 17 straight.

**Four eBay season conflicts were the same kit with the seller's season wrong**,
confirmed by comparing against the on-file product's own photo: noruega away
(blacked-out NORGE, identical neck tape and hem tag), ecuador away (gold
Marathon wordmark and crest, identical polo collar), chile away (adidas
Originals pink floral, identical), japon prematch. `refresh.py` refuses these
by design -- its season guard only lets an offer land on a ficha of the season
the **title** claims -- so they were inserted straight onto the verified product
ids instead, keeping the real listing title. The Ecuador **third** from the same
set was dropped: navy polo with the FEF crest but **no Marathon wordmark
anywhere**, which the real Ecuador kits all carry -- unlicensed replica.

**Kids: 25 picks, zero new products**, all mapped to existing kids blocks (US 15
refreshed, ES 10 inserted, IT 0 picks). Eight dropped first, and the photo
caught one the title could not: a Mexico listing calling itself a `"Sports
Uniform"` is a **shirt-and-shorts SET** -- the documented set tell is
"shorts"/"conjunto", and this title has neither. Also a Belgium `"Sizes Youth to
Adult"` template photographed as an adult hanger shot, two more clubs-under-
countries, and four player-printed.

Women's pass: 208 picks across 13 stores, **0 new products**, offers refreshed
in 9 stores -- and per 10-01 the zero was confirmed by diffing the block ids
before and after `--apply`, not by reading the summary line. Note
`mine_women.py` wants `/tmp/feeds/FORUMSPORT_jerseys.csv` (plural), which is
not the name the ForumSport prefilter step naturally produces.

`ebay_check_stale.py`: **57 of 200 dead (28.5%)**, up from 10-02's 25.5% and
still well above the 9.5-12% band the month held before 10-01's 40% spike.

`ebay_gb_retro.py`: 300 fichas reviewed, **86 with the same model on eBay UK
(28.7%)**, 95 offers inserted, 960 single-store retro fichas still unchecked.

Gear: ropa 43 new / 243 dropped / 158 price changes, entrenamiento 4 / 6 / 4,
guantes and pelotas both a flat 0/0/0; `check_gear_ids.py` OK. Tickets: 1 new
event, 9 dropped, of 2580 -- and **the Gigsberg feed was refused as stale**
(last imported 09-09, 24 days, limit 7), so it contributed nothing. Every venue
lookup a Wikidata miss again (59 of them), so `venue_cities.json` is unchanged
for the 8th pass out of 9. Price drops: 4485 across the seven sections
(camisetas 55, botas **0** -- boots.ts was not rewritten, see above --, entradas
4391, ropa 24, guantes 1, pelotas 13, entrenamiento 1); Telegram published 3.
Dominant colours: 26 new, 0 errors. GTINs: 2407 of 14678 offers (16.4%).
## Daily pass (2026-10-04) -- `team_collision_scan.py` reports a clean 0 when you hand it a file

All 15 Awin jersey feeds + the 5 Rakuten Brazil stores + the 2 TradeTracker
stores + Pro:Direct ES **and** UK (both rebuilt by the Sunday 04:00 cron
this morning, 3h and 2h old) + one `ebay_mine_cycle.py` batch per marketplace
(rotation IT, ES, US -- day-of-year 277 mod 3 = 1). Soicos skipped again --
no `claude-in-chrome`. Umbro (MID 41001) still absent from the Rakuten FTP
listing (19th pass). **24 new products** (0 CSV current, 0 women, 0 kids,
0 eBay current, 19 eBay retro, 5 Pro:Direct -- 6802 -> 6826 blocks);
`tsc`/dupe-id/duplicate-URL/build all clean, `check_retro_kit`/
`check_women_type`/`check_gear_ids` OK.

**All three eBay marketplaces completed 20/20 with zero 429s** -- IT 277/384
cycle 1, ES 265/384 cycle 1, US 302/384 cycle 4. `rate_limit/` read
`buy.browse 4970/5000` at 06:08 UTC (before the 07:00 roll) and 4930/5000
after the roll, with the three batches charged to the *previous* window.
Read it as a go/no-go signal only, as 10-01/10-02/10-03 all insist.

### The bug: a file path makes the collision scan silently vacuous

`team_collision_scan.py` takes a **DIRECTORY** and reads
`<dir>/current_picks.json`, `<dir>/kids_picks.json`, `<dir>/retro_picks.json`.
Hand it a file path -- the obvious thing to do, and what this pass did first --
and `flag()` hits its `if not os.path.exists(path): return []` guard three
times and prints a perfectly healthy-looking:

```
== current: 0 flagged
== kids: 0 flagged
== retro: 0 flagged
```

It does not error, does not warn, and is indistinguishable from a genuinely
clean run. Every eBay and CSV scan this pass ran that way at first and all
"passed". Caught only by the 10-02 habit of **planting a known collision**
(`"Arsenal FC England"` under `inglaterra`) as a sanity check -- the plant
came back 0 flagged too, which is the only reason the invocation got a second
look. **Always plant a positive control; a scan that cannot fail is not a
scan.** Re-run correctly: **25 real flags** (US 20, IT 2, ES 3, all on the
retro set bar one current).

Most flags were the documented filler-name keepers -- a CLUB whose title also
names its country (Santos/Brazil, Gremio/Brazil, Penarol/Uruguay,
Porto+Benfica/Portugal, PSV/Netherlands, Celtic/Scotland, Lens/Francia) or a
PLAYER whose name collides with a club (Everton Cebolinha at Gremio, Enner
Valencia at Ecuador, Federico Valverde at Penarol, Dest/USMNT at Ajax). Those
are scan false positives: the garment really is that team's. The one real
collision was **a Jamaica "Bob Marley" third mined under `ajax|third|2023`** --
and note Ajax *also* had a Bob Marley third, so the kit alone cannot settle
it; the photo is **back-only**, so the crest is invisible, and it carries a
`BOB MARLEY 10` name print. Dropped as unverifiable on the back-only rule
rather than on team identity. The twin check had already dropped it as an
ambiguous bare-year, so nothing had to be pulled out of `products.ts`.

### Clubs under national-team keys, again -- now six in one night

`escocia|home` from **Pro:Direct UK is a SCOTLAND RUGBY shirt**: Macron (SRU
supplier), `Arnold Clark` (SRU sponsor), the thistle crest and stag-antler
sleeves, against the adidas SFA lion rampant on file. First rugby false
positive in weeks and the title gives away nothing -- "Macron Scotland 26/27
Home Replica Shirt" reads like football. Also Shakhtar Donetsk under
`ucrania`, FC Basel under `suiza`, LDU Quito under `ecuador`, Valerenga under
`noruega`, FC Sion under `suiza`, Dynamo Kiev under `ucrania`. **Club Santos
Laguna (MEXICO) under `santos` (= Santos FC, BRAZIL) three separate times**
-- current home, current away and a kids shirt (Puma, Soriana/Penoles
sponsors, "CLUB SANTOS LAGUNA" crest). A same-name club in another country is
now a recurring class, not a one-off.

### Other drops the title could not catch

- A kids **USWNT 2019 AWAY** (`ONE NATION ONE TEAM`, four stars) filed as the
  men's `estadosunidos|home` kids shirt -- wrong team *and* wrong kit.
- A Mexico kids "jersey" that is a **cotton graphic TEE**. The Italian title
  said `Maglietta` (t-shirt), not `maglia`. New tell worth keeping.
- `turquia|home`: the title hid a player print as `"stampa marmo audace #10"`;
  the photo is a back-only CALHANOGLU 10.
- An `australia|home|2019` retro that is a **women's cut** -- 2019 was the
  Women's World Cup, so a "2019 World Cup Australia" shirt is a Matildas shirt
  by default. Worth a standing check on that year.
- A `mexico|away|1986` that is a modern adidas **Originals reproduction**, new
  at $31.
- Six player-printed shirts (Klaassen, Gimenez, Kallstrom, Wambach, Raul
  Jimenez, De Bruyne, Meunier #15 on the chest).

All 19 blocklisted by bare `/itm/<id>` (or the store slug for Pro:Direct),
per the 10-02 rule.

### Retro: zero back-only photos, breaking a four-pass streak

486 distinct retro keys / 498 offers. 444 landed on existing fichas (193
inserted, 99 refreshed, 166 already on file by URL, **3 age-grouped blocks
correctly refused** by the 10-01 guard). Of 42 NEW candidates: 1 text drop
(the Chile `XL 15-16` kids shirt whose age range became season `2015/16` --
the 10-03 fake-season class, same listing that also leaked into the current
set), 11 twins, 11 verified drops, **19 created**. The malformed-season rule
(`second <= first`, or gap > 3) was regression-checked against the README's
own list and correctly keeps `2006-08`/`2008-10`/`2010/12` and `1999/00`.

**Back-only photos were 0 of 22 this pass**, after 24%/37%/24% on the three
previous ones. No change was made to explain it; worth watching rather than
concluding the class is gone.

Twins: 5 bare-year NEW picks re-keyed onto the existing two-year ficha, and
**6 dropped as genuinely ambiguous** -- `santos|home|2012`, `gremio|home|2022`,
`ajax|home|2023`, `ajax|third|2022`, `ajax|third|2023`,
`estadosunidos|away|2015` all had BOTH candidate seasons already on file, so
there is no non-guessing way to pick one. Three picks were re-keyed the other
way, to the season their own title states: Ukraine home+away `2002` -> `2002/04`
("2002-04" in both titles) and Ecuador home `2009` -> `2009/10`.

### Pro:Direct conflicts split cleanly into "older stock" and "real new kit"

24 season conflicts across ES+UK, and the split is worth naming because it is
not the usual all-noise: 10 are the pick being OLDER than the ficha on file
(gladbach, manutd GK, inter GK, leverkusen, palermo, valencia, lille,
kallithea) -- skip; 5 are a genuinely NEWER kit with no ficha, confirmed by
photo against the on-file shirt and **created** (RB Leipzig away red/gold vs
navy pinstripes on file, RB Leipzig third, Lazio third navy/gold art-deco polo
vs blue geometric crew on file, Fenerbahce away white/gold 1907-2027
anniversary polo vs yellow/navy on file, Senegal prematch 2026); and 4 are the
SAME kit under a different season convention -- MLS plays calendar year, so
`nyredbulls|home` "2026" and `lafc|home` "2026" are the truer label for fichas
filed as `2026/27`, plus `galatasaray|home` and `rangers|third`. Those 4 were
inserted onto the verified existing id, keeping the real listing title, same
move as the eBay national-team conflicts.

Same treatment for 3 eBay IT conflicts (Sweden home, Chile away adidas
Originals floral, Ecuador away Marathon polo) -- all photo-confirmed the same
kit as the on-file 2026 ficha with the seller's "26/27" wrong. The 4th,
`saopaulo|goalkeeper`, needed nothing: **its URL was already in `products.ts`**,
the same listing on the same ficha.

### Everything else

**CSV feeds produced zero new products, measured.** All 14 conflicts resolved:
5 byte-identical to an offer already on file (AdidasPT Newcastle + Juventus
"Tiro 25", Inter Miami on both BSTNs, ForumSport Alaves, PlanetFoot Nashville),
`flamengo|home` is adidas **JM5651 against JM5652 on file** for the 3rd pass
(replica vs authentic of one kit -- the style code in the image filename is the
identity), the ForumSport `barcelona|prematch` photo is **still** dated
`20240702` in its own filename (4th pass), rest older stock. DecathlonIE's zero
measured again: `Fashion:size` populated on all 41689 rows, every dated jersey
row 2022-24/25 old stock.

**Rakuten: INTER's first download was truncated** -- 3219 lines ending on a
product row with no `TRL|` trailer, and curl exited 0. Re-downloaded clean at
4138, matching 10-02 exactly. This is precisely why the rule is to check the
trailer and not the exit code; it has now actually fired. Other four fine.
Shop Real Betis reproduces for the 5th pass: `size` empty in all 1931 rows,
identical 1149 sold-out / 782 kept split, home+away dropped by the `no_image`
guard.

**Duplicate-URL diff found 5 new cross-product collisions**, all with exactly
one side new tonight, all reverted to HEAD's assignment: a Juventus GK URL on
both `juv-` and `juventus-` keys and a Tunisia one on both `estunis-` and
`tunez-` (two live instances of the one-club-two-keys class), `flamengo-away`
bare-year vs two-year, and `gremio-retro-202021-home`, which came out EMPTY on
removal and was restored to its HEAD block -- the exact 10-03 trap, caught by
checking before writing. Net 3 duplicates, exactly HEAD's 3.

Worth flagging separately: **117 products carry no offer at all** (118 at
HEAD, so pre-existing and slightly improved tonight, not caused by this pass).
They render as empty cards. Nothing in the pipeline currently prunes or
refills them.

`ebay_check_stale.py`: **52 of 200 dead (26%)**, in line with 10-02's 25.5%
and 10-03's 28.5%, still roughly double the 9.5-12% the month held before
10-01.

`ebay_gb_retro.py`: 300 fichas reviewed, **75 with the same model on eBay UK
(25%)**, 75 offers inserted, 920 single-store retro fichas still unchecked.
Sampled 4 by photo, all genuine front views -- note the Samsunspor 23/24 away
"100" badge is the **Turkiye centenary** (1923-2023) that Turkish clubs wore
that season, not a club anniversary, so it is correct for that ficha.

Boots: 107 new / 169 dropped / 57 price changes, legacy
`{fe_kept: 44, forum_kept: 50, fe_dropped: 1, forum_dropped: 5,
products_removed: 1}`, 67 fused via 308s, colour `ok: 59, errors: 0`, no
FutbolEmotion WARNING. **ProSoccer mined 0** ("respuesta no JSON" on page 13)
and the 10-03 abort guard did NOT fire -- correctly: ProSoccer has zero offers
in `boots.ts` at HEAD too, it only appears in the store union type, so there
was nothing to lose. Verified by a full store census against HEAD; every store
still present, Pro:Direct ES even grew 1104 -> 1124. Gear: guantes 1/1/0,
pelotas 1/1/4, ropa 21/13/62, entrenamiento 5/5/2. Tickets: 1 new, 6 dropped,
of 2575 -- **Gigsberg refused as stale again** (last import 09-09, 25 days,
limit 7). Wikidata missed all 59 venues, so `venue_cities.json` is unchanged
for the 10th pass out of 11. Price drops: 1949 across the seven sections
(camisetas 47, botas 16, entradas 1886, resto 0); Telegram published 3.
Dominant colours: 25 new, 0 errors. GTINs: 2415 of 15038 offers (16.1%).


## Daily pass (2026-10-05) -- a cached pick list makes the blocklist non-retroactive, and three rugby shirts in one night

All 15 Awin jersey feeds + the 5 Rakuten Brazil stores + the 2 TradeTracker
stores + one `ebay_mine_cycle.py` batch per marketplace (rotation ES, US, IT --
day-of-year 278 mod 3 = 2). Soicos skipped again -- no `claude-in-chrome`.
Umbro (MID 41001) still absent from the Rakuten FTP listing (20th pass).
**Pro:Direct ES and UK both skipped**: their weekly files are 26.6h and 26.0h
old, just past the documented 24h rule. **41 new products** (1 CSV current,
0 women, 0 kids, 4 eBay current, 36 eBay retro, minus 2 un-created by the
duplicate-URL diff -- 6667 -> 6706 blocks); `tsc`/dupe-id/duplicate-URL/build
all clean, `check_women_type`/`check_retro_season`/`check_club_in_national`/
`check_gear_ids` OK.

**All three eBay marketplaces completed 20/20 with zero 429s** -- ES 285/384
cycle 1, US 322/384 cycle 4, IT 297/384 cycle 1. `rate_limit/` read
`buy.browse 4190/5000` at 06:09 UTC (before the 07:00 roll) and a flat
`5000/5000` after it, with all three batches charged to the previous window --
the same behaviour 10-01/10-02/10-04 describe. Go/no-go signal only.

### The real find: `ebay_gb_retro.py` re-applies its whole cached pick list

`main()` ends with `apply(state["picks"])`, and `state["picks"]` is the
**accumulated** dict of every pick the script has ever found -- not just this
batch's. `is_manually_excluded()` is only consulted at SEARCH time (line 138),
so any pick cached *before* it was blocklisted gets re-inserted on every
subsequent run, forever. That is why the run reported `75 fichas con el mismo
modelo` but `insertadas en products.ts: 103`, and why **22 offers blocklisted
in earlier passes for WRONG_KIT/NOT_JERSEY came straight back** (Aston Villa
22/23, Barcelona 24/25, the Suiza 2008 fan tee, the Tottenham 23/24 third sold
as away, ...). Fixed with one guard in `apply()`. All 22 removed again.
**A script that applies a cached list must re-check the blocklist at apply
time, not only at fetch time.**

### The GB pass has no player-print, back-only or not-a-garment filter

It has had kids/women filters since 10-03, and nothing else. A 4-item photo
spot-check turned up a **back-only "KAKA' 22"**; a title scan over all 103
inserts then found **19 bad ones** -- two that are not garments at all
(`Drogba 11 Nameset ... Heat Transfer`, `Verratti 6 Nameset Heat Press
Transfer`, the same class as the 10-01/10-02 "Name Set" drops), one kids tee
(`T Shirt ... 13-15yrs`), and 16 player prints (Henry, Messi, Paqueta,
Naismith, Gunter, Rabiot, Alexander-Arnold, Haaland, Heinze, Neymar, Totti x2,
Kane, Elmohamady, a bare `#4`). All removed and blocklisted. The retro miner
proper drops these; this script still does not.

### Three rugby shirts and a volleyball shirt, all from Sport is Good

The CSV feeds produced **zero** new current products from the NEW sets, but
four conflict picks were other sports, all from the ES/FR mirror pair and all
invisible to `team_collision_scan.py` (0 flags on every CSV set again, control
planted and firing): `sudafrica|home` x2 is the Nike **SPRINGBOKS** (one crest
literally reads "SOUTH AFRICA RUGBY"), `gales|home` is the Macron **WRU**
shirt with Vodafone, and `francia|away` is Errea **FRANCE VOLLEYBALL** (MAIF +
Betclic, no FFF cockerel anywhere). Blocklisted by manufacturer style code
(`ib6784`, `iu4543`, `600155310001`, `smkh6c0041100frv`) per the 10-02 rule,
with the real adidas `ky2209` South Africa shirt and Crystal Palace's
`600153340001` checked as negative controls. **The supplier is the tell: a
national team that plays football in adidas does not wear a Nike shirt.**

### Copa America shirts carry a FRONT number -- it is not a player print

Nearly dropped three good retro shirts over this. Peru 2015 (`9`), Ecuador
2024/25 (`23`) and the Paraguay 2019 shirt all show a number on the chest,
which on a UEFA shirt would mean a squad/player shirt. For CONMEBOL it is the
tournament convention. Kept all three; still dropped `gales|home|2006/07`,
which has a chest number AND no supplier mark at all.

### Retro: 36 of 60 kept, and back-only photos fell to 12%

617 distinct retro keys / 668 offers across the three marketplaces. Text
filters removed 9 (2 malformed `2020/24`, 4 reissues, 2 signed, and note
`2022/24` is correctly KEPT -- gap 2, a real national-team cycle). 524 keys
merged into existing fichas (352 inserted, 81 refreshed, 136 already on file by
URL, **7 age-grouped blocks correctly refused** by the 10-01 guard). Of 77 NEW:
10 bare-year twins re-keyed onto the two-year ficha on file, 4 dropped as
genuinely ambiguous (both seasons already on file), 1 intra-batch twin folded,
2 dropped on the collision scan, 60 photo-reviewed -> **36 created**.
**Back-only was 7 of 60 (12%)**, against 24%/37%/24%/0% on the four previous
passes. The other 17 drops: 5 clubs or wrong teams under a national key
(Celtic and an SPFL club under `escocia`, Kryvbas and Shakhtar under `ucrania`,
and a **PARAGUAY** shirt under `palmeiras` -- green club, red-and-white
striped photo, caught only by the photo), 4 player prints, 2 print-on-demand
mockups (one showing `ANY NAME 00`), 2 unlicensed repros with no supplier mark,
plus a pair of **SHORTS**, a **SUPER FALCONS** (women's Nigeria) shirt on the
men's key, a signed Sweden shirt whose title never said so, a maroon Mexico
**training** top sold as home, and a Nike **pre-match** top sold as Norway away.

### Do not compare eBay URLs including their tracking params

The duplicate-URL check initially compared full URLs and reported 0 collisions;
`chile|home|2015` and `peru|home|2015` are the **same eBay item** (375890699865)
differing only in `_skw=`. It was briefly blocklisted as a Chile false positive
-- which would have killed the real Peru offer it had correctly landed on.
**Compare the bare `/itm/<id>`.** Re-run that way, the diff found 7 new
cross-product duplicates: 3 bare-year-vs-two-year pairs where the NEW ficha was
the duplicate (penarol 2022, peru 2018, ucrania 2002 -- the 10-03 class the twin
check cannot see because it only runs on NEW *bare-year* keys, not on NEW
*two-year* keys against an existing bare-year ficha), plus the 4 documented
pre-existing sibling pairs. Two blocks un-created, net duplicates **113,
exactly HEAD's 113**. Blocks with zero offers: **117, same as HEAD**.

### eBay current and kids

4 new current products, all photo-verified: **Club Leon home 2026** (Charly,
Telcel + Cementos Fortaleza), and three out of the CONFLICT set where the photo
showed a genuinely different kit from the ficha on file -- Chivas GK 26/27
(**Nike**, where the 25/26 on file is **Puma**: a real supplier change), Cruz
Azul away 26/27 (blue polo collar vs the 25/26 V-neck), Tigres home 26/27.
4 more conflict offers were the SAME kit with the seller's season wrong and
went onto the verified existing id (LA Galaxy away -> `-2025`, MLS being
calendar-year; Norway away, Chile away and Japan prematch, the last three
reproducing 10-03 exactly). 6 dropped: a Tigres all-over-print TEE and an
Estudiantes **cotton ringer** tee sold as training, the Tigres away in adidas
**Originals trefoil with no crest**, a Santos "home" that is the striped second
kit, a `chile|third` whose own retail tag reads **"ANFP A JSY"** (it is the away
already on file), and a Mexico listing that is a **collage of five kits**.
Kids: 41 picks, **zero new products** (both NEW candidates were drops), 7
dropped first -- including a New Era **9TWENTY baseball CAP** mined as
`vancouverwhitecaps|third`, a `sanlorenzo|away` whose title says
**"ENNERRE - VOLLEY"**, and two USWNT shirts on the men's key (one with
**four stars** over the crest, which the men's team does not have).

### Everything else

**CSV feeds: one new product** -- a Real Betis "Forever Green" 2025 goalkeeper
shirt from the club's own store (hummel, coral/seaweed print, clearly not the
navy-maze 25/26 GK on file). Of 23 conflicts, **6 verified byte-identical to an
offer already on file** (AdidasPT Newcastle + Juventus "Tiro 25", Inter Miami on
both BSTNs, ForumSport Alaves, PlanetFoot Nashville); `flamengo|home` is adidas
**JM5651 against JM5652** for the 4th pass; the ForumSport `barcelona|prematch`
photo is **still** dated `20240702` (5th pass); two Spain 26/27 picks are
**"Lamine Yamal 19"** player prints; the rest older stock. The FansJerseyHub
Inter Miami third was photo-matched against the on-file adidas KA7502 and
inserted on the existing ficha. DecathlonIE's zero measured again (`Fashion:size`
on all 41689 rows, every dated jersey 2022-24/25). **Shop Real Betis' `size`
column is empty in all 1931 rows for the 6th pass** (`pick_no_size.py`).
**Rakuten: all five Brazil feeds passed the `TRL|` trailer check on the first
try while `curl` exited 18 ("transfer closed") on every one of them** -- the
clearest demonstration yet of why the rule is to check the trailer and not the
exit code.

Women's pass: 208 picks across 13 stores, **0 new products**, offers refreshed
in 9 stores -- zero confirmed by diffing block ids before and after `--apply`,
per 10-01, not by the summary line.

`ebay_check_stale.py`: **31 of 200 dead (15.5%)**, down from 26%/28.5%/25.5%/40%
on the four previous passes and back near the 9.5-12% band the month held
before 10-01.

Boots: 26 new / 42 dropped / 10 price changes, legacy `{fe_kept: 44,
forum_kept: 50}`, 0 fused via 308s, colour `ok: 9, errors: 0`, no FutbolEmotion
WARNING, and the 10-03 abort guard did not fire (Pro:Direct ES boots JSON was
rebuilt at 02:50). Note `boots.ts` and the gear `.ts` files came out
**byte-identical to HEAD** despite non-zero new/dropped counters -- those
counters are measured against the untracked `mined_*.json` state, while the
catalog itself is rebuilt deterministically; worth a look but not chased here.
Gear: ropa 30 new / 0 dropped / 0 price changes, entrenamiento 0/0/0.
Tickets: 4 new events, 11 dropped, of 2568 -- **Gigsberg refused as stale again**
(last import 09-09, 26 days, limit 7). Wikidata missed all 59 venues, so
`venue_cities.json` is unchanged for the 11th pass out of 12. Price drops: 912
across the seven sections (camisetas 8, botas 1, entradas 902, guantes 1);
Telegram published 3. Dominant colours: 37 new, 0 errors. GTINs: 2386 of 15108
offers (15.8%).

**Another session was editing this repo at the same time** (`src/data/teamMeta.ts`
and `src/lib/productMeta.ts` gained three team keys and a "Reebok DE"
`storeShipping` entry measured today, none of it from this pass). Those two
files were deliberately left uncommitted here. If concurrent sessions become
normal, this pass needs the same kind of guard the 09-22 `ebay_check_stale.py`
clobber got.

### Barrido retroactivo de la lista negra (misma pasada 10-05)

Con la guardia de `apply()` puesta, se barrió el catálogo entero contra
`MANUAL_EXCLUDE_LINK_SUBSTRINGS`: **10 ofertas bloqueadas en pasadas
anteriores seguían vivas** en fichas que conservan otras ofertas, y se
sacaron. Quedan **18**, todas únicas de su ficha: sacarlas dejaría 18 cartas
vacías nuevas (ya hay 117 y nada las poda), así que se dejan a propósito y se
anotan acá en vez de cambiar ese comportamiento de callado. Duplicados entre
fichas: **112, uno menos que HEAD**.

## Daily pass (2026-10-06) -- la descripción del feed dice el deporte, y bloquear por id de anuncio no sabe de claves

Los 16 feeds Awin de camisetas + las 5 tiendas Rakuten de Brasil + las 2 de
TradeTracker + una tanda de `ebay_mine_cycle.py` por mercado (rotación US, IT,
ES -- día del año 279 mod 3 = 0). Soicos salteado otra vez -- no hay
`claude-in-chrome`. Umbro (MID 41001) sigue ausente del listado FTP de Rakuten
(21ª pasada). **Pro:Direct ES y UK salteados**: sus archivos semanales tienen
~50 h, muy por encima de la regla de 24 h. **29 fichas nuevas netas**
(0 CSV, 1 mujer, 1 niños, 4 eBay current, 24 eBay retro, menos 2 fichas de
otro deporte borradas y 3 des-creadas por el diff de URLs duplicadas --
6731 -> 6756 bloques); `tsc`/id duplicado/URL duplicada/build limpios,
`check_women_type`/`check_retro_season`/`check_club_in_national`/
`check_retro_kit`/`check_gear_ids` OK.

**Los tres mercados de eBay completaron 20/20 con cero 429** -- US 342/387
ciclo 4, IT 317/387 ciclo 1, ES 305/387 ciclo 1. `rate_limit/` marcaba
`buy.browse 4340/5000` a las 06:10 UTC (antes del corte de las 07:00). Señal
de go/no-go nada más, como insisten las pasadas anteriores.

### El hallazgo: la `description` del feed dice el deporte, y nadie la leía

Sport is Good ES/FR (y Foot-Store) traen una `description` que nombra el
deporte con todas las letras -- *"la pasión del rugby sudafricano"*, *"los
apasionados del balonmano"* -- mientras el TÍTULO dice solamente "Maillot
Domicile France 2025/26" y `category_name` viene VACÍA. Ni el título, ni
`team_collision_scan.py`, ni la foto en miniatura delatan nada.

Resultado: **15 picks de otro deporte esta noche** (9 adultos + 6 de mujer), y
**10 ya estaban VIVOS en `products.ts`** metidos por pasadas anteriores --
balonmano de Francia en `fra-home-2026` y `francia-training-202526`, rugby de
Francia en `fra-away-2026`, rugby de Italia en `ita-home-2026`. Las fichas
`francia-third-women` y `francia-training-women` estaban hechas **enteras** de
camisetas de balonmano femenino (sus dos únicas ofertas cada una): se borraron
como productos, sin alias, que es lo que manda la sección de estabilidad de ids
para algo que no debía existir.

La pista que ya nombraba el 10-05 es el PROVEEDOR -- Francia juega al fútbol de
NIKE, Italia y Sudáfrica de ADIDAS, así que una "France" de adidas, una
"Italie" de Macron y una "Sudáfrica" de Nike son de otro deporte -- pero eso no
se automatiza. La descripción sí. `extract.py` ahora tiene `is_other_sport()`,
llamado en los dos bucles de pick (adulto y niños) justo al lado de
`is_manually_excluded()`:

**regla: se descarta si la descripción nombra otro deporte Y NO nombra fútbol.**

Las dos mitades importan. Medido sobre los 2259 picks de la noche con
descripción legible: rechaza 11 y los 11 son reales, **0 falsos positivos**. La
segunda del Barcelona 25/26 (homenaje a Kobe Bryant, la copia habla de
"baloncesto") y la de Estados Unidos del Mundial 2026 (cuya copia traducida
dice "fútbol americano") sobreviven las dos porque su descripción también dice
fútbol/LaLiga/Mundial.

**La primera versión del filtro tenía un bug que se vio solo al re-correr**:
usaba `coupe` y `premier` como palabras de fútbol, y en francés *"la coupe
moderne et ajustée"* es el CORTE de la prenda, no la Copa. Un maillot de RUGBY
de Francia (adidas KF1713) pasó limpio por eso. Peor: KF1713 apareció recién
**después** de sacar el balonmano, porque `pick_best` eligió el siguiente
candidato, que también era rugby. **Sacar un falso positivo puede destapar
otro abajo: hay que volver a medir, no asumir.** Ahora las copas van con nombre
completo (`coupe du monde`, `copa del mundo`) y `premier` es `premier league`.
14 controles positivos/negativos verificados antes de aplicar.

### Bloquear por id de anuncio no sabe de claves -- y eso borra ofertas buenas

`manual_exclusions.py` casa por SUBSTRING DE URL, así que una entrada
`/itm/<id>` vale para TODAS las claves a la vez. Dos anuncios de **Irlanda del
Norte** se minaron bajo `irlanda` (uno current, en el set ADD; uno retro 2020)
y los bloqueé por id. El re-armado del retro lo destapó: el mismo item se había
minado **también** bajo `irlandadelnorte`, que es un TeamKey real del catálogo,
donde la camiseta es CORRECTA. La entrada habría matado las dos.

Al barrer el catálogo después salió que el problema era más grande: entre las
entradas nuevas de la noche había 4 que bloqueaban camisetas legítimas, **dos
de ellas vivas en su ficha correcta** (`psg-home-kids` y
`argentina-retro-2023-home`, de las colisiones Qatar/PSG y Qatar/Argentina).
Además de borrarlas, `refresh.py` habría dejado de refrescarles el precio para
siempre, porque también consulta esta lista.

**Regla nueva, escrita en el archivo**: el id del anuncio va a la lista negra
sólo cuando la prenda es mala en CUALQUIER clave -- estampado de jugador, no es
una prenda, reproducción, foto que no muestra la camiseta, talle de niño en
ficha de adulto, otro deporte. Si el problema es sólo que se minó bajo la clave
equivocada **y el equipo de verdad existe en el catálogo**, se excluye la CLAVE
(5º argumento de `refresh.py`), nunca el anuncio. Distinto del caso LDU
Quito/Kerala Blasters, donde el club real no está acá y el anuncio no tiene
ninguna ficha correcta a la que ir.

### `ebay_gb_retro.py` no tenía filtro de estampado: 20 de 106, otra vez

El 10-05 se cayeron 19 de 103 a mano; esta noche **20 de 106** (~19% las dos
veces), siempre lo mismo: "Vieira 4", "Arteta #8", "RONALDO 9", "#14
Chicharito". Tercera pasada consecutiva arreglándolo a mano, así que ahora el
script lo filtra: `has_player_print()` (un `#N` suelto, o `<Palabra> N` con
lista de parada) más `NOT_A_GARMENT_RE` y `GB_SINGLE_AGE_RE` (la edad suelta
sin rango -- `KIDS_SIGNAL_RE` exige un RANGO para no confundirlo con una
temporada, y "UK Size 13 Years (XL)" entró como adulto).

Medido sobre los 106 títulos reales de la noche: **refusa 18, exactamente los
que había que refusar, 0 colaterales**. La lista de parada no es opcional --
sin ella marca `Lotto 23" Pit to Pit` (medida en pulgadas) y `Football Shirt 1
Star` (la estrella del escudo). Los 2 que el filtro NO caza siguen siendo
cosa de la foto: un `AC Milan Maldini Home 1997-98` cuya foto es **sólo de
espalda** con "MALDINI 3" -- el título nombra al jugador pero nunca el dorsal.

### `npm run build` se quedó sin heap

El build falló con `FATAL ERROR: Ineffective mark-compacts near heap limit` en
el paso de TypeScript, a ~2046 MB, que es el heap por defecto de Node.
`npx tsc --noEmit` solo pasa limpio: no son los tipos, es el tamaño del
catálogo. Con `--max-old-space-size=8192` compila sin problema. Como el cron
nocturno corre `npm run build` pelado y habría fallado igual todas las noches,
la bandera quedó dentro del script `build` de `package.json`.

### El resto

**Los feeds CSV dieron CERO productos nuevos**, medido. De 26 conflictos de
temporada: 6 byte-idénticos a una oferta ya en archivo (AdidasPT Newcastle +
Juventus "Tiro 25", Inter Miami en los dos BSTN, PlanetFoot Nashville) y el
link del Alavés de ForumSport también ya estaba; `noruega|home` de Foot-Store
ES/FR es el mismo descarte de stock viejo desde el 09-13 (**12ª** pasada);
`flamengo|home` es adidas **JM5651 contra JM5652** por 5ª vez; la foto de
`barcelona|prematch` de ForumSport sigue fechada `20240702` en su propio
nombre de archivo (**6ª** pasada); y las dos de España 26/27 de PlanetFoot son
estampados **"Lamine Yamal 19"** -- el 10-05 las descartó a mano y volvieron,
así que ahora hay entrada en la lista negra. Shop Real Betis repite por **7ª**
vez: `size` vacío en las 1931 filas, mismo corte 1149 agotadas / 782 vivas.
DecathlonIE y ProSoccer, ceros genuinos como siempre.

**Rakuten: las cinco pasaron el chequeo del trailer `TRL|` a la primera
mientras `curl` salía 18 ("transfer closed") en las cinco** -- otra vez la
demostración de por qué la regla es mirar el trailer y no el código de salida.

eBay current: **4 fichas nuevas** -- Hibernian away 25/26 (Joma, escudo de 150
años, patrocinio Bevvy.com), Botafogo third 2026 y Fluminense third 2026 (las
dos con proveedor y patrocinador correctos), y **Botafogo arquero 2026**, que
venía como conflicto pero la foto muestra un **Mizuno** contra el **Reebok**
25 en archivo: cambio real de proveedor, misma clase que el arquero de Chivas
del 10-05. 3 conflictos verificados como la MISMA camiseta fueron a la ficha
existente (Atlético Mineiro local y visitante, Fluminense visitante: Brasil
juega por año calendario). 9 descartes: Liverpool con estampado de Salah bajo
`egipto`, PSG bajo `qatar` tres veces (Qatar Airways es su patrocinador), un
"Ivory Coast Home / Away" cuyo anuncio vende las dos camisetas y cuya foto es
la blanca, un Qatar de adidas **Originals** (trefoil + "climacool"), un Celtic
que el título marca "DIFETTO", un Inter Miami con "Messi #10" y un Chivas
"personalizzata". Niños: 16 picks, **1 ficha nueva** (Austria local, Puma,
escudo de la ÖFB), 5 descartes -- incluido un Inter Miami "away" cuya foto es
**ROSA**, que es su primera, y un Irlanda genuino pero con patrocinio **eircom**
(1996-2008) sobre una ficha que lleva `season: "2026"` fijo.

Retro: 434 claves distintas / 473 ofertas; la lista negra refusó 12 picks al
armar. 368 claves fueron a fichas existentes (266 insertadas, 46 refrescadas,
92 ya en archivo por URL, **4 bloques con ageGroup correctamente rechazados**
por la guarda del 10-01). De 64 NEW: 10 gemelas de año simple re-claveadas
sobre la ficha de dos años, 8 descartadas por ambiguas, 1 plegada intra-tanda,
45 revisadas por foto -> **24 creadas**. De los 21 descartes, 17 salieron del
título (Antalyaspor con "#9 Eto'o" bajo `camerun` ×3, Al Ahly bajo `egipto` ×2,
**QPR bajo `rangers` ×2**, Malavan bajo `iran`, un equipo militar como selección
de Camerún, estampados, "Score Draw" que es marca de reproducciones) y 4 de la
foto: un Charlton vendido como visitante que es su **primera roja**, un
back-only con "BUTCHER 6" que además es AZUL, y **dos cuya única foto es la
bolsa precintada** -- la prenda no se ve nunca.

El diff de URLs duplicadas encontró **6 colisiones nuevas**, todas resueltas:
3 fichas de dos años creadas esta noche que duplicaban una de año simple ya en
archivo (Peñarol 2022, Club América 1988 y 2001 -- la clase del 10-03 que el
chequeo de gemelas no ve porque sólo corre sobre claves NUEVAS de año simple),
una oferta de PSV repetida, un Pulisic de EE.UU. que se había colado en una
ficha de Qatar, y el item de Irlanda del Norte que **había pisado la oferta
real de Irlanda** en `irlanda-retro-201920-away` -- restaurada desde HEAD, la
trampa exacta que describe el 10-04. Neto **115 duplicados, igual que HEAD**.
Bloques sin ninguna oferta: **116, uno menos que los 117 de HEAD**.

Barrido retroactivo de la lista negra: 11 ofertas sacadas (las 6 de otro
deporte más 5 que quedaron tras bloquear los Icardi y el Celtic de AliExpress).
Quedan **31 ofertas en 20 fichas** donde son la única oferta: sacarlas crearía
20 cartas vacías nuevas, así que se dejan a propósito, igual que el 10-05.

`ebay_check_stale.py`: **16 de 200 muertas (8%)**, de vuelta debajo de la banda
9,5-12% del mes, después del 15,5%-40% de la última semana.

Botas: 149 nuevas / 118 bajas / 790 cambios de precio, legacy `{fe_kept: 44,
forum_kept: 50}`, 70 fundidas vía 308, color `ok: 11, errors: 0`, sin WARNING
de FutbolEmotion, y la guarda de aborto del 10-03 no saltó. ProSoccer minó 0
otra vez (tiene 0 ofertas en `boots.ts` también en HEAD). Equipamiento: guantes
16/6/348, pelotas 22/14/597, ropa 305/164/5231, entrenamiento 13/13/1324.
Entradas: 21 altas, 19 bajas, de 2570 -- **Gigsberg rechazada por vieja otra
vez** (última importación 09-09, 27 días, límite 7). Wikidata no resolvió
ninguno de los 59 estadios, así que `venue_cities.json` queda igual por 12ª vez
de 13. Bajadas de precio: 15570 en las siete secciones (camisetas 287, botas
744, entradas 3689, ropa 8292, guantes 491, pelotas 880, entrenamiento 1191);
Telegram publicó 3. Colores dominantes: 54 nuevos, 0 errores. GTIN: 2385 de
15555 ofertas (15,3%).

Nota operativa: el enumerado genérico de `AWIN_FEED_URL_*` sigue bajando
`TICKETNET_DE` (2,4 MB) aunque el programa cerró el 2026-09-01 y
`mine_tickets.py` sólo usa UK y US. La variable sigue en `.env.local`; sacarla
de ahí es lo que corta la descarga.

## adidas Chile (`AdidasCL`, CLP, Awin 79922) -- integrado 2026-10-07

Feed `ADIDAS_CL.csv` (22.161 filas, UNA POR TALLA, CLP). Columnas para pick.py: `python3 pick.py f.csv search_price "" out.json product_name "Fashion:size" aw_deep_link aw_image_url` (sin `delivery_cost` ni `custom_2`; no hace falta prefiltrar: sobre el feed entero da los mismos 64 picks que filtrando `merchant_category` "Camisetas de equipos/*"). Mujer: ya esta en `mine_women.py`/`apply_women.py`. Ninos: no hay pasada automatica para tiendas Awin, se hizo a mano (`analyze_kids` -> pick -> `gen_kids_teams.py` -> `refresh.py --kids`); retro: `retro_extract.py ... awin AdidasCL` -> `retro_merge.py` -> `retro_offer_merge.py`.

- **Titulo**: `"<T> <T> Hombre XS - Hombre Futbol XS"` (titulo doblado + publico + talla + deporte + talla). Sin `TITLE_CL_SUFFIX_RE` cada talla era un titulo distinto y todas las fichas salian con UNA sola talla. `retro_extract.py` tiene su propio `split_title_size`, ahora delega en el de extract para este formato.
- **`pick.py` penalizaba "26/27"**: el sufijo de 2 digitos suelto (heritage "Liverpool 95") no incluia 27, asi que "Camiseta Local Liverpool FC 26/27" perdia contra "... Version Jugador" (titulo que no acaba en numero) y la ficha de hincha salia con el precio de la de jugador (119.990 en vez de 79.990). Arreglado (27 en el set cercano + "version jugador" penalizada como "authentic").
- **"Universidad de Chile" se archivaba como la seleccion de Chile** (`\bchile\b`): 5 ofertas de club iban a `chile-home-2026`. Equipo nuevo `udechile` (batch17, antes de `chile` en TEAM_PATTERNS). "Seleccion Chilena" / "Seleccion Peruana" no matcheaban (`chilena`, `peruana` agregados).
- Falsos positivos que NO entran solos: rugby All Blacks (sin patron de equipo), Mercedes/Audi F1, Fortnite, `Polera EQT`/`LFSTLR`/`Originals` sin tipo local/visitante (sin tipo no hay pick), conjuntos camiseta+short. Foto de `japon|prematch` (conflicto de temporada): la ficha existente (eBay, negra/blanca Originals) es OTRO diseno que el azul de CL, no se mezclaron. `italia|prematch` y `alemania|prematch` tienen varias fichas por colorway: `refresh.py` las salta como ambiguas; la oferta CL se puso a mano en `italia-prematch-white-2026` y `alemania-prematch-2026` (foto comparada), asi que cada noche el refresh vuelve a saltarlas sin tocar la oferta.

## adidas México y Colombia (`AdidasMX` MXN / `AdidasCO` COP, Awin 79918 / 79924) -- integrado 2026-10-28

Mismo recorrido que adidas CL (arriba), pero sus feeds NO tienen el esquema de CL, así que `download_feeds.py` los traduce al bajarlos
(`adidas_latam_feed.py`, igual que `to_google` con las FR): después de eso `ADIDAS_MX.csv` / `ADIDAS_CO.csv` se leen en `refresh_offers`,
`mine_boots`, `mine_gear`, `refresh_gear`, `mine_women`, `update_gtins`, `pick.py` y `retro_extract.py` con el mismo código que `ADIDAS_CL.csv`
(solo hay que dar de alta la tienda en cada tabla). Comprobado el 28-10 sobre los feeds crudos:

- **El precio de venta NO está en `search_price`.** `search_price` y `product_price_old` traen siempre el precio de lista; la rebaja (20/30/40/50 %: 439/549,
  1799/2999, 119970/199950) viene en `custom_1` (MX 21 % de las filas, CO 36 %). La traducción deja el menor de los dos en `search_price`. adidas.mx /
  adidas.co responden con un desafío anti-bot (como adidas.cl con 403), así que no se pudo contrastar con la tienda; si algún día un precio no coincide,
  empezar por aquí.
- `Fashion:suitable_for` es el DEPORTE (Fútbol, Originals, Golf...), no el sexo; `Fashion:size` y `mpn` traen el mismo código; `colour` es la categoría. Sexo/edad
  en el sufijo de `merchant_category` ("Jerseys/Mujer"), talla en el sufijo de `merchant_product_id` ("JZ2492-0002_XS"), color (familia: Blanco, Negro...) en la
  descripción ("... - Negro en adidas.mx"). Títulos MX "adidas Jersey X Negro - Hombre" (color pegado); CO "adidas Camiseta X Hombre M".
- **Tallas de bota MX** ("MX 5"): medido contra los EAN que MX comparte con CL/CO/ES (720 de 2.035 filas), MX + 2 = talla US de hombre/unisex y MX + 3 = talla US de
  mujer, sin excepciones; se traduce a "US n" y `cl_eu_size` hace el resto. Las de niño (MX 16-25, cm) no se usan: solo adulto, como CL.
- Categorías de MX/CO que no existen en CL (Jerseys, Calzado de Fútbol, Balones, Espinilleras, Playeras, Sudaderas, Chamarras, Guayos, Medias, Buzos...) se llevan al
  nombre de CL en `CATEGORY`. Los nombres propios (Balón, Playera, Chamarra, Buzo, Morral, Tula, Guayera...) los traduce `gearText.ts`.
- Envío: el feed no lo trae y las tiendas no se pueden consultar: `shipping: 0` = "a verificar" (`SHIPPING_KNOWN_FOR: []`), solo envían a MX / CO (`storeShipping`).
  Comisión 6 % PROVISIONAL (igual que CL; comprobar el EPC real en Awin).
- Camisetas: `pick.py ... product_name "Fashion:size" aw_deep_link aw_image_url` sobre el feed traducido -> `split_picks.py` -> `gen_new_teams.py` -> `refresh.py`
  (hombre), `mine_women.py` / `apply_women.py` (mujer), `mine_kids_awin.py` + `gen_kids_teams.py` + `refresh.py --kids` (niño; antes era a mano) y
  `retro_extract.py ... awin AdidasMX` -> `retro_merge.py` -> `retro_offer_merge.py`. Las que `refresh.py` salta por ambiguas (varias fichas del mismo equipo y tipo) se
  colocan a mano comparando la foto. No hizo falta ningún equipo nuevo: no hay Chivas / Cruz Azul / Pumas (Puma, Joma, Nike) ni Millonarios / Nacional en estos feeds;
  de México solo adidas viste al Club América y a los Tigres (ya estaban).
- **`extract.is_old_season`**: "93/94" (par de años de dos cifras consecutivos) no contaba como temporada vieja (`a < 25` solo cubría 20xx), y la camiseta retro
  "Selección Chilena 93/94" / "Newcastle 95/96" de adidas MX pasaba como actual y se pegaba a la ficha de la temporada en curso. Ahora `a >= 30` también es antiguo.
- `bestOffer()` (hubs, FAQ, fotos; sin país elegido) y `gearHubs`/`hubFaq` ya no eligen una oferta de una tienda que no envía a Europa (`servesEurope`): el CO al -50 % en
  pesos ganaba en euros a las de España (en 119 de 6.590 fichas la oferta global más barata era de adidas CL/MX/CO).

## Daily pass (2026-10-08) -- manual run, the cron's OAuth session had expired

The 06:07 cron run died at start with `Failed to authenticate: OAuth session
expired` and the 10-07 run never happened (PC off), so this pass was run by
hand from an interactive session following the `daily_scan.sh` prompt. eBay
rotation ES, US, IT (day-of-year 281 mod 3 = 2), 20/20 teams each, zero 429s.
`/tmp/feeds` survived (it was rebuilt 10-07) but every feed was re-downloaded.

- CSV feeds (17 Awin + 5 Rakuten BR + Futbol Factory + Shop Real Betis): zero
  NEW products; 26 season conflicts, 4 were real new-season kits and were
  created (Como GK 26/27, Nice home 26/27 Kappa 34286MW, RB Leipzig home 26/27
  Puma 784042-01, RB Salzburg away 26/27 Puma 784374-02 maroon). The FansJerseyHub
  Salzburg 26/27 is a DIFFERENT (navy/light-blue) shirt from the real maroon
  one -- not added. Palmeiras third "2026/27" from FansJerseyHub is the 2002/03
  retro. Besiktas 26-27 x3 ($28.98 template, Nike) not added. Umbro MID 41001
  still absent from the Rakuten FTP (22nd pass).
- Women's pass: 1 new ficha (realmadrid-third-women, adidas KC3958).
- eBay current: 2 new (Chivas training 26/27 Nike, New Zealand prematch Puma),
  3 same-kit conflicts inserted on the existing ids (LA Galaxy away 2025, Atletico
  Mineiro home/away on the 26/27 ids). 15 current + 6 conflict picks blocklisted
  (custom-print "personalizada", Messi/Ronaldo/Salah/Bakambu prints, a Reebok-
  labelled Panama fake, a training VEST, a kids shirt in the adult set).
- eBay kids: 1 new (South Africa youth home KY2221). eBay retro: 440 raw, 359
  after text filters (player print 44, "retro"/reissue 37), 8 re-keyed onto the
  two-year ficha on file, 13 created.
- ebay_gb_retro.py ran out of work (14 unreviewed single-store retro fichas
  left); its first inserted offer was a "Score Draw RETRO" reproduction
  (rangers 1990) -- removed and blocklisted.
- ebay_check_stale: 6 of 200 dead (3%).

## Daily pass (2026-10-09)

eBay rotation US, IT, ES (day-of-year 282 mod 3 = 0), 20/20 teams each, zero 429s. CSV feeds (22 Awin + 5 Rakuten BR + Futbol Factory + Shop Real Betis): zero NEW products; of ~25 season conflicts one was real (SportIsGoodES AC Milan training 26/27, Puma 786639-20, photo-checked, created as `acmilan-training-202627`). Croatia/Alavés/Nashville conflicts were already on file by URL. BSTN UK `manutd|away` "90/92" long-sleeve heritage shirt would have been refreshed into the current away ficha -- excluded by hand via refresh.py's exclude arg. Umbro MID 41001 still absent from the Rakuten FTP (23rd pass). DeporteOutlet's feed download timed out once and needed a retry.

- eBay current: 1 new (Columbus Crew home 26/27, polo collar/3 stars, not the 22/23 or 24/25 shirts on file), 44 offers inserted. PSG listings filed under `qatar` (2 NEW), a Zamalek shirt under `egipto`, a vest, a "Salah"-printed Egypt away and a bagged bootleg Ghana set were dropped (3 blocklisted). `team_collision_scan.py` does NOT catch PSG-under-Qatar (shorter match than the queried key).
- eBay retro: 315 raw offers, text filters + by-eye review dropped ~63 (name prints, retro/reissue wording, kids cuts, club shirts under national keys, Pulisic USA/Argentina/Barcelona shirts under `qatar`); 5 bare-year/two-year twins re-keyed; 172 inserted/20 refreshed on existing ids, 6 new fichas after photo review (3 more dropped by photo: SDFC "2024/25" is the 2025 shirt, an NZ shirt with a front number, a $446 Venezuela LS).
- `ebay_gb_retro.py`: only 6 single-store fichas left; 3 inserted, 1 removed (ELME Beijing Sport University team shirt under `china-retro-2018-home`).
- Women: 237 picks, 0 new. Stale check 8/200 dead (4%). `offerMpns.json` is now written by `update_gtins.py` as well -- commit it. `bootAliases.json`/`gearAliases.json` change when products fuse; commit them too (they hold the 308 redirects).

## Daily pass (2026-10-10)

eBay rotation IT, ES, US (day-of-year 283 mod 3 = 1), then GB; 20/20 teams each, zero 429s (US is on cycle 4 at 402/411, IT 377/411, ES 365/411, GB 20/50). CSV feeds (22 Awin + 5 Rakuten BR + Futbol Factory + Shop Real Betis): **11 NEW products, all from the clubs added to `TEAM_PATTERNS` on 10-09** (1a0882f) -- Wrexham home 26/27 + away 25/26, Cesena home 26/27, Eibar home/away/third 26/27, Sporting de Gijón home 26/27 + away/third 25/26, Coventry and Portsmouth home 26/27 (FansJerseyHub; both checked against the 26/27 launch coverage, since that store has listed old shirts as current before). They could not be generated before today: 8 of those clubs had no ficha and no `BATCH` entry, so `gen_new_teams.py` would have skipped them with "no metadata found". **`new_teams_batch18.py`** now holds them (names/colours copied from `productMeta.ts`), wired into `gen_new_teams.py`, `gen_kids_teams.py` and `retro_gen.py`. Plus Palermo third 25/26 (FootStore ES, the light-blue Puma, not the brown 26/27). The 7 ForumSport "25 prematch" conflicts are the same URLs already on file. Umbro MID 41001 still absent from the Rakuten FTP (24th pass). ProSoccer has 0 jerseys. Women: 237 picks, 0 new.

- eBay current: 13 new -- GB 9 (Watford away 25/26, Norwich away/third/GK 25/26 long-sleeve, Millwall GK 26/27, Charlton home 26/27, Birmingham home 26/27, Peterborough training 25/26, Leicester away 26/27), Sampdoria home/away 25/26 (US), Galatasaray training 25/26 and Panama away 2026 (ES, checked against the Reebok World Cup kit description; the "2026" home was NOT the same design and was skipped). 29 offers inserted. Dropped: Ronaldo-printed Al Nassr ×4, a Millwall away whose only photo is the sealed bag, a Haiti listing selling home+away, a Nike Galatasaray kids shirt (Puma since 2023), a "Puma x Salehe Bembury" NZ keeper collab.
- **`has_player_print` reads a season year as a shirt number** in titles like "Jamaica 26 x Bob Marley" (the real adidas 2026 range). The fix used today strips a standalone 24-27 first, but it must not touch a year that is part of "25/26" -- a first version did, turned "Galatasaray 25/26" into "Galatasaray 25/" and dropped 7 clean picks.
- eBay kids: 5 inserted, 0 new. eBay retro: 160 offers kept after text filters (23 prints/player names, 6 retro/reissue), 14 single/two-year twins re-keyed, 100 inserted + 7 refreshed on existing fichas; 18 new fichas after photo review (Cesena, Eibar, Granada, Jamaica, Real Zaragoza, Sampdoria, Seattle, Sporting).
- `ebay_gb_retro.py`: 300 checked, 94 matches, 132 inserted -- then **24 removed by title/photo**: its cached picks re-apply without the print filter on NAMES without a number (Pellegrini, Robben, Neymar Jr, Baresi SIGNED, matchworn Lasagna), "Retro Replica" reproductions, Pachuca under `mexico`, a women's cut, and a Portugal whose photo shows RONALDO 7. All blocklisted so the cached re-apply cannot bring them back.
- Blocklist sweep: 2 offers removed; 16 left where they are the only offer (same policy as 10-05). One of them, `lafc-retro-2010-home`, is a ficha for a season that cannot exist (LAFC's first season was 2018) -- left in place, id stability.
- `broadcast_price_drops.mts` died mid-batch on a photo Telegram could not fetch (a ForumSport image 404 behind weserv) AFTER posting 4, and the state file was only written after the loop, so those 4 would have been re-posted. Now: state is written after every send, and a 400 "failed to get HTTP URL content" falls back to a text post.
- Tickets: 27 new, 13 dropped of 2467; Gigsberg accepted this time (2053 matched). GTIN 2640 of 13487 (19.6%). Colours 418 new, 1 error. Price drops 1209.

## Daily pass (2026-10-11)

eBay rotation ES, US, IT (day-of-year 284 mod 3 = 2), then GB. **The Browse quota ran out at 08:33 local, seven minutes in**: ES completed its 20 (385/411), US 6 of its last 9 (408/411, cycle 4), IT and GB 0 (377/411, 20/50). `ebay_gb_retro.py` hit 429 on its first search -- and its cached-pick re-apply put back 44 eBay GB offers, **every one an item id already on file** (the listings the nightly dedupe had collapsed), so products.ts was restored to the pre-GB snapshot instead of churning them through dedupe again.

- CSV feeds (22 Awin + 5 Rakuten BR + Futbol Factory + Shop Real Betis + Pro:Direct ES/UK, fresh Sunday build): **6 new fichas** -- Croatia home/away 26/27 (FansJerseyHub; **Croatia is adidas since 2026-08-01**, the Nike deal ended 07-31, so these are not the Nike 2026 World Cup shirts on file), ASSE third 26/27 (green Hummel/Casino vs olive 25/26), Venezia third/prematch/training 26/27 (NOCTA, all different from the 25/26 on file), plus 33 offers inserted (Pro:Direct's weekly feed brought Lille/Venezia/Atalanta 26/27 etc). Galatasaray home 26/27 from Pro:Direct UK went onto `galatasaray-home-2026` by hand (same calendar-year convention as 10-04).
- **New false-positive class on Pro:Direct UK: RUGBY shirts with football-like titles.** "Castore England 26/27 Home/Alternate Replica Shirt" (O2 sponsor, red rose) and "Macron Wales 26/27 Home Replica Shirt" (Vodafone, WRU feathers) -- England and Wales football are Nike/adidas. Blocklisted by slug.
- Older-stock conflicts skipped as per 10-04 (FJH thirds 25/26 of Benfica/Porto/Sunderland/Palace, Pro:Direct Gladbach/Leverkusen/Valencia/Kallithea/Dynamo Kyiv/GKs, Internacional 25/26, Panama third 2025). Repeat skips: Noruega 2025, Flamengo JM5651/2, ForumSport Barcelona "25" prematch, Japón prematch CL, Palmeiras "26/27" (the 2002/03 retro). Umbro MID 41001 still absent from the Rakuten FTP (25th pass).
- Women: 237 picks, 1 new (`croacia-away-women`, adidas KF4690 EQT blue).
- eBay current: 2 new (Coventry third 26/27 Hummel, Wrexham third 25/26 Macron), 12 offers. Dropped the $28.98 template seller ×3 (Arminia home/away "26-27", ASSE home via eBay ES). **`has_player_print` reads "Ligue 1" as a shirt number** -- a clean FC Metz away was dropped by `ebay_proc`'s print filter and restored by hand. Kids: 4 inserted; Wrexham youth third 26/27 (cream) skipped, kids ids carry no season and the adult third on file is the 25/26 hoops.
- eBay retro: 21 new fichas after photo review, 42 keys onto existing fichas. Dropped 14: player names (Henry ×2, Bruce, Sean Johnson, Daniel Patrick ×2, Amir Murillo ×2, "Firmada"), a Genoa "Reedición", a sealed-bag-only Wrexham, a Wrexham press photo, a Sounders "24/25" with the 23/24 style code, and **a San Diego FC "24/25" ficha, removed after insertion -- SDFC's first season is 2025** (same class as 10-09). All blocklisted by item id.
- Tickets 4 new / 39 dropped of 2432; 3 stadiums unresolved by Wikidata. GTIN 2649 of 13461 (19.7%). Colours 31 new, 0 errors. Price drops 1370; Telegram posted 10.

## Daily pass (2026-10-12)

eBay rotation US, IT, ES (day-of-year 285 mod 3 = 0), then GB. **Started at 06:27 UTC, before the 07:00 UTC reset, with 4240 `buy.browse` calls still left in the old window** -- read the rate_limit API first; leftover quota from the expiring window is free. US finished cycle 4 (3 teams, 411/411; next run starts cycle 5), IT 20 (397/411), ES 20 (405/411), GB 20 (40/50); one 429 total. `ebay_gb_retro.py` then ran on 3450 remaining.

- CSV feeds (22 Awin + 5 Rakuten BR + Futbol Factory + Shop Real Betis): **zero NEW products**, 3 offers inserted (Man City home 26/27 FootStore ES, Real Madrid away 26/27 adidas ES, Atlético prematch 26/27 FootStore ES). Pro:Direct ES/UK skipped (Sunday build, 27 h old). Umbro MID 41001 still absent from the Rakuten FTP (26th pass). 28 season conflicts, all repeats of 10-04..10-11 skips or already on file by URL, except adidas PT "Tiro 25 Competition" Real Madrid JP4049 -- the same shirt as `realmadrid-training-brown-202526` (FootStore's offer there is literally `adidas_jp4049`), offer put there by hand (refresh.py skips the key, 5 colourway fichas).
- **adidas ES Man Utd 26/27 WARM-UP shirts were replacing the Tiro training shirt** on `manutd-training-202627` (white KE8894 at 70 EUR instead of red KC4872 at 55, the garment the other three offers sell). Blocklisted by image slug `Camiseta_calentamiento_Manchester_United_26-27` and re-run; the offer is back on KC4872. Check offer swaps, not just inserts: diff (ficha, store) -> title before/after refresh.
- Women: 237 picks, 0 new. Kids: 3 eBay IT offers on existing fichas (NYCFC home, SDFC home/away), 0 new.
- eBay current: **5 new GB fichas** (Bournemouth GK + presentation training 25/26, Brighton away 25/26, Leeds GK 26/27, Forest GK 25/26), 34 offers. Dropped 10: `has_player_print` misses **"Robertson 26 On The Back"** (the 24-27 year strip eats the number), "11 Barry", "Bonetti No.1"; a Burnley 25/26 home on the replica-factory wire-mesh backdrop at 22 GBP (Burnley still has no 25/26 home); Ipswich GK "UK 12" (women/kids size) and LS third; an 8-shirt Arsenal template collage; Forest away sealed bag only; an unverifiable sponsorless Chelsea "26/27"; and a Palace "away 26/27" that is the red-blue lightning **third** (Eagle Wings) -- the away is the black one. Everton GK 25/26 conflict = older stock, skipped.
- eBay retro: 58 offers onto 45 existing fichas (Coventry home "2010/12" re-keyed onto 2010/11, same Puma City Link shirt), 11 new fichas after photo review (Dynamo Kyiv aways 19/20-24/25 + third 20/21, FC Zürich x3, Slavia home 24/25, Coventry away 2010/12, Portsmouth home 13/14). Dropped 14: Daniel Patrick, Shevchenko signed match-issue, kids ("Giovanile"), 6 long sleeves, and two **SDFC "2024" aways** (first season 2025, same class as 10-09/10-11).
- `ebay_gb_retro.py`: 300 checked, 100 matches, 144 inserted, **25 removed** -- 3 of them SIGNED shirts (Lampard, Gerrard, Schär). Nothing filtered "signed" anywhere; `NOT_A_GARMENT_RE` now drops signed/autograph/firmada/autografata. Rest: player names (Henry, David Luiz, Vinicius, Gyökeres, Kimmich, Benzema, Immobile), LS x2, a women's Lyon, a France 7-8 kids, Admiral x Rolling Stones England 1982, a sponsorless Bournemouth render, a 4-star "Germany 2004", a Bayern "18/19" that is not the 18/19 kit, plus 7 retro/reissue by text. All blocklisted by item id.
- Tickets 2 new / 20 dropped of 2414; **13 stadium cities added to `venue_city_overrides.json`** (Bramall Lane, Brann, De Grolsch Veste, Den Dreef, El Molinón, Ghelamco, Encamp, Celje, Białystok, Stayen, Ta' Qali, Telia 5G Areena, Toughsheet). "Olympia" left unresolved (ambiguous). GTIN 2653 of 13636 (19.5%). Colours 15 new, 0 errors. Price drops 832; Telegram posted 10. Soicos skipped (no claude-in-chrome in this run).

## Daily pass (2026-10-13)

eBay rotation IT, ES, US (day-of-year 286 mod 3 = 1); 1220 `buy.browse` calls left in the old window at 08:28 local, zero 429s. **IT and ES both finished cycle 1** (14 and 6 teams, 411/411; next run starts cycle 2), US started cycle 5 (20/411). GB was not run.

- **`daily_scan.sh`'s prompt has been truncated since 2026-09-22 (c31e98e).** Line 34 has unescaped `"eBay"` / `"eBay IT"/"eBay ES"` inside the bash double-quoted `-p` string: the quote closes the string, and the space after `eBay` word-splits the argument, so Claude receives the prompt only up to "...exactly, so eBay" and the rest (Rakuten, tickets, GTIN, colours, price drops, Soicos...) is passed as stray extra arguments. Fix: escape them as `\"eBay\"` like the rest of the file already does. Not changed from inside the run (the session may not edit its own launcher); so this run did only the steps visible in the truncated prompt: CSV feeds + eBay US/IT/ES. Rakuten, women, GB, tickets, GTIN, colours and price drops were NOT run.
- CSV feeds (Awin incl. Gigasport DE/CH/FR, Clovis BR, ProSoccer -- all 0 jersey picks -- plus Futbol Factory and Shop Real Betis; Pro:Direct skipped, feed 2 days old): **zero NEW products**, 28 season conflicts all repeats of 10-11/10-12 skips. 1 offer inserted (FootStore ES on `nice-away-202627`, same Kappa 34286PW). **Shop Real Betis renamed its blue GK shirt to "Camiseta Fútbol Portero Hombre Azul 25/26" (no team name)**, so it stopped matching and the picker swapped in the "Forever Green" special-edition GK on `realbetis-goalkeeper-202526`; the blue offer was restored by hand. refresh.py will repeat this swap nightly until the title matches again or the Forever Green URL is blocklisted for that key.
- eBay current: 1 new (`almirantebrown-away-2026`, Retiel/Flybondi, photo-checked), 8 offers (mostly same item ids already on file via another site). Wrexham home "25-26" (IT/ES) = older stock, skipped; Wrexham third "27'" skipped (ambiguous). Kids: the only pick (Southampton youth, Under Armour = pre-2022 shirt) dropped -- kids ids carry no season.
- eBay retro: 165 offers after text filters (22 dropped), then 19 more by eye (long sleeves, "7/10"/"4.5/5" used-condition scores, Ashley Williams/Paul Mullin/"8 match worn", a 10Y kids); 21 bare/two-year twins re-keyed (+ Coventry home "2010/12" onto 2010/11 as on 10-12). 35 inserted / 44 refreshed / 50 already on file; **15 new fichas** after photo review (Watford, Millwall, Swansea x2, West Brom, Huddersfield x3, Hibernian, Charlton x3, Birmingham x2, Dynamo Kyiv away 13/14). All hand drops blocklisted by item id.

## Daily pass (2026-10-14)

eBay rotation ES, US, IT (day-of-year 287 mod 3 = 2), then GB; 4930 `buy.browse` calls left in the old window at 06:26 UTC, zero 429s. ES 20/411 and IT 20/411 (cycle 2), US 40/411 (cycle 5), **GB finished cycle 1** (50/50). `ebay_gb_retro.py` ran on the same leftover window (3740 left after it).

- **`daily_scan.sh` prompt fixed.** The 10-13 diagnosis was right but incomplete: escaping the `"eBay"` quotes on line 34 alone still cut the prompt at "lo revienta con Expression" -- seven more lines (32, 46, 50, 64, 66, 68, 70) carried unescaped pairs, previously masked because the line-34 break flipped quote parity. All escaped; `claude` now gets exactly 7 args with the whole prompt as one. Edited with `sed -i` (new inode), so the running bash kept reading the old copy. Test: replace `"$CLAUDE_BIN"` with a function that prints `$#` and run lines 24-75.
- **`has_player_print` read club names as shirt numbers**: "Hannover 96" and "FC Ingolstadt 04" dropped 11 clean picks (8 Hannover, 3 Ingolstadt). Added hannover/ingolstadt/schalke/bayer/mainz/darmstadt/paderborn and "ligue" (10-11) to `PRINT_STOPWORDS`. `NOT_A_GARMENT_RE` now also catches Italian "firmata" (2 signed shirts slipped through as "FIRMATA").
- CSV feeds (Awin minus the boots-only Gigasport/Clovis + 5 Rakuten BR + Futbol Factory + Shop Real Betis; Pro:Direct skipped, 3 days old): **zero NEW products**, 30 season conflicts all repeats or already on file by URL. 1 offer inserted (FootStore ES on `acmilan-training-202627`). **FootStore ES swapped its offer on `realmadrid-goalkeeper-202627` from the home GK to the THIRD GK shirt** -- reverted by hand. That ficha already mixes home/2ª/third GK across stores (FootStore FR = third, Futbol Factory/Futbol Emotion = 2ª) since 10-08/10-11; needs separate fichas some day. Umbro MID 41001 still absent from the Rakuten FTP (27th pass). Rakuten FTP downloads exit 18 (FTP close quirk) with complete files.
- Women: 239 picks, 0 new. Kids: 0 picks on every marketplace.
- eBay current: **5 new GB fichas** (Hull away/third 26/27, Rangers home GK + third 26/27 -- the 25/26 third on file is the indigo one, this is red/black -- and Sunderland GK 26/27), 18 offers. Dropped: the $28.98 "JERSEY X Home 26-27" template seller again (Hannover home/away, Anderlecht, Heerenveen), pre-orders "P.O (Read Description)" (West Ham third, Wrexham home/third), a West Ham LS away, a 152 GBP Spurs replica, a sponsorless West Ham GK. Older-stock conflicts skipped (Sunderland third, Celtic away/prematch, Coventry home).
- eBay retro: 248 offers after text filters, 17 more by eye (player names Amir Murillo/Chino Huerta/Lallana/Quinn/Ashley Williams, long sleeves, "L&S", signed, a REEDICIÓN); 23 twins re-keyed; 204 inserted / 11 refreshed; 2 new fichas (Hertha home 19/20, MK Dons home 24/25). Sponsorless Hertha "22/23" skipped.
- `ebay_gb_retro.py`: 84 single-store fichas left, 27 matched, 82 inserted, 5 removed by photo (Esbjerg under `dinamarca`, a $40 "Official Licensed" Milan 1996 reproduction, a Watford "home" that is not the yellow shirt, a name-printed Oakland Roots, a pink Indonesia "home"). All hand drops blocklisted by item id.
- Tickets 98 new / 34 dropped of 2478; 13 venue cities resolved. GTIN 2656 of 13838 (19.2%). Colours 19 new, 0 errors. Price drops 839; Telegram posted 10.

## Daily pass (2026-10-15)

eBay rotation US, IT, ES (day-of-year 288 mod 3 = 0), then GB; 1360 `buy.browse` calls left in the old window at 08:26 local, zero 429s. US 60/411 (cycle 5), IT 40/411 and ES 40/411 (cycle 2), GB 20/50 (cycle 2).

- CSV feeds (Awin minus boots-only Gigasport/Clovis + 5 Rakuten BR + Futbol Factory + Shop Real Betis; Pro:Direct skipped, 4 days old): **zero NEW products**, 29 season conflicts all repeats of 10-11..10-14 skips. Umbro MID 41001 still absent from the Rakuten FTP (28th pass). **FootStore ES swapped `realmadrid-goalkeeper-202627` to the third GK again** (third night running) and `francia-training-202526` to a LONG-SLEEVE Strike top -- both reverted by hand. The GK swap will keep happening until that ficha is split into home/third GK.
- Women: 240 picks, 2 new: `como-away-women` (official store, 26/27) and `alemania-third-women` (adidas KS5251 black/gold pinstripe long-sleeve -- checked: it IS the real Germany 2026 third, Pro:Direct sells the same women's LS).
- eBay current: 7 new (Urawa away 2026 Nike, Yokohama F. Marinos away 2026 adidas KM2391, GB: Millwall away 25/26, Peterborough home/away/third 25/26, Rotherham home 25/26), ~15 offers. Dropped/blocklisted the $28.98 "JERSEY X Home" template seller x5 and a "26-27 Al-Hilal" on the replica-factory wall. Norwich LS x3, Blackburn "P.O" pre-order and a "JACK 5" Millwall dropped by text. Reverted an eBay GB swap on `millwall-goalkeeper-202627` (Alternative GK -> Home GK listing). Hertha "Pro 26/27" home (IT/ES, single seller) skipped as ambiguous. Kids: 1 eBay offer (Al Hilal youth home).
- eBay retro: 55 inserted / 16 refreshed / 21 already on file, 7 re-keyed twins, 7 new fichas after photo review. Dropped: Boca shirts with "Martin Palermo" filed under `palermo`, a signed ("autografo"/"autógrafo") Jahn Regensburg, a Brugge third with a "26' Pit..." print (blocklisted); a Kaizer Chiefs "away 2016/17" that looks like the home pattern (skipped, not blocklisted). The eBay filter used today also drops long sleeve / L/S / signed / match-worn / pre-order by text.
- `ebay_gb_retro.py`: only 8 single-store fichas left, 61 offers inserted; photo sample (Leicester third, Serbia away, MK Dons, Brazil away, Senegal, Georgia, Watford, India) all fine.
- Tickets 2 new / 12 dropped of 2468. GTIN 2665 of 13735 (19.4%). Colours 18 new, 0 errors. Price drops 790; Telegram posted 10. Soicos skipped (no claude-in-chrome). `npx tsc` needs `NODE_OPTIONS=--max-old-space-size=6144` now (OOM with the default heap).

## Daily pass (2026-10-16)

eBay rotation IT, ES, US (day-of-year 289 mod 3 = 1), then GB; 4950 `buy.browse` calls left in the old window at 08:30 local, zero 429s. IT 60/411 and ES 60/411 (cycle 2), US 80/411 (cycle 5), GB 40/50 (cycle 2). `ebay_gb_retro.py` ran on the same window (3950 left before it).

- CSV feeds (Awin minus boots-only Gigasport/Clovis + 5 Rakuten BR + Futbol Factory + Shop Real Betis; Pro:Direct skipped, 5 days old): **zero NEW products**; 30 season conflicts, all repeats except FootStore ES **Paris FC training 26/27 (adidas KM1791)** -- created `parisfc-training-202627`, and the two adidas ES/PT "Paris FC Training Jersey" KM1791 offers that were sitting on `parisfc-training-202526` (JI6555) moved onto it. Umbro MID 41001 still absent from the Rakuten FTP (29th pass).
- FootStore ES swapped `realmadrid-goalkeeper-202627` to the third GK (4th night) and `francia-training-202526` to the long-sleeve Strike top again -- both reverted. The long-sleeve top is now blocklisted by image slug `nike_ib4606-480`; the RM third GK image (`kc3983`) was NOT blocklisted because FootStore FR's offer on the same ficha already uses it -- the ficha still needs splitting into home/third GK.
- Women: 242 picks, 1 new (`chile-away-women`, adidas KB3428 beige Originals; `brand` was missing from the generated block, added by hand).
- eBay current: 6 new (GB: Burnley home 25/26 Castore/96.com -- the first real one, unlike the 10-12 wire-mesh fake --, Ipswich GK 25/26, Stoke GK 26/27, Newcastle GK 26/27 pink, Forest away 26/27 green/Marex -- a different shirt from the white 25/26; US: Athletico Paranaense home 25/26 Umbro). Dropped/blocklisted the $28.98 "JERSEY X Home 2026" template seller x5 (Cerezo, Kawasaki, Shimizu) and a 17.99 GBP Arsenal 26/27 "Player Fit" (the previous eBay GB offer restored). Older-stock conflicts skipped (Bournemouth third, Everton GK, Dinamo Zagreb "26-27" template). Kids: 1 eBay ES offer (Al Hilal youth home).
- eBay retro: 40 inserted / 12 refreshed / 35 already on file, 3 re-keyed twins, 2 new fichas (Shimizu S-Pulse home 2014, Numancia away 24/25); Kaizer Chiefs "away 2016/17" skipped again; a "*LOOKING FOR*" wanted ad (Oakland Roots) and an "Al Hilal United" purple "home" blocklisted. `ebay_proc.py` now also drops "autograf" and "Martin Palermo".
- `ebay_gb_retro.py`: 14 single-store fichas left, 7 matched, 62 inserted; 1 removed (Preston "Womans Ladies Size 18").
- Tickets 6 new / 39 dropped of 2435. GTIN 2670 of 13746 (19.4%). Colours 11 new, 0 errors. Price drops 803; Telegram posted 10. Soicos skipped (no claude-in-chrome).

## Daily pass (2026-10-17)

eBay rotation ES, US, IT (day-of-year 290 mod 3 = 2), then GB; 3420 `buy.browse` calls left in the old window at 06:26 UTC, zero 429s. ES 80/411 and IT 80/411 (cycle 2), US 100/411 (cycle 5), **GB finished cycle 2** (50/50). `ebay_gb_retro.py` ran on the same window (only 4 single-store fichas left; 61 offers inserted, photo sample fine).

- **`mine_futbolemotion_jerseys.py` created `malaga-training-kids` from a pair of SHORTS**: Futbol Emotion files "Hummel Malaga Cf Training 2026-2027 Niño" (description: "pantalón corto") under "Fans > Camisetas oficiales"; only the URL (`/comprar/pantalon-corto/`) tells. The miner now drops any `/comprar/pantalon*` URL; the ficha (created by this morning's daily_refresh) was removed.
- CSV feeds (Awin minus boots-only Gigasport/Clovis + 5 Rakuten BR + Futbol Factory + Shop Real Betis; Pro:Direct skipped, 6 days old): **zero NEW products**; 30 season conflicts, all repeats except FansJerseyHub "PSG Third 2026/27" (black Jordan with rainbow stripe, cardboard tag) -- no official store lists a 26/27 PSG third yet, skipped. Umbro MID 41001 still absent from the Rakuten FTP (30th pass). Swaps reverted and blocklisted by URL slug: PlanetFoot `por-home-2026` -> Nuno Mendes N°25 print; Shop Real Betis `realbetis-home-202627` -> an April-2025 "Réplica" at 39.95. `manutd-training-202627` already mixes KC4872/KC4884/KC4885 colourways across stores (AdidasPT moved to black KC4885) -- left, needs splitting some day like the RM GK ficha.
- Women: 241 picks, 0 new.
- eBay current: 1 new (`westham-goalkeeper-202526`, Umbro orange, eBay GB), ~16 offers. J-League "2026/27" homes (Kawasaki/Cerezo/Shimizu) from a Japan-import seller at 160-196 EUR skipped as outliers; that seller also swapped `cerezoosaka-away-2026` eBay ES from 30 to 160 EUR -- reverted. Older-stock GB conflicts skipped (Sunderland third, Celtic away/prematch, Coventry/Wrexham home). Kids: 0 picks.
- eBay retro: 32 inserted / 9 refreshed / 27 already on file, 2 re-keyed twins, 1 new ficha (`latvia-retro-2022-home`, adidas HF1891). Dropped/blocklisted: Jubilo "Shunsuke Nakamura", Tijuana/Tampico "giovani bambini" kids, a Liepājas Metalurgs shirt under `latvia`. Cambodia "home 2024/25" (navy polo) skipped, unverifiable.
- Tickets 8 new / 12 dropped of 2431. GTIN 2676 of 13745 (19.5%). Colours 2 new, 0 errors. Price drops 771; Telegram posted 10. Soicos skipped (no claude-in-chrome).

## Daily pass (2026-10-18)

eBay rotation US, IT, ES (day-of-year 291 mod 3 = 0), then GB; 4550 `buy.browse` calls left in the old window at 06:38 UTC, zero 429s. US 120/411 (cycle 5), IT 100/411 and ES 100/411 (cycle 2), GB 20/50 (cycle 3). `ebay_gb_retro.py`: 3 single-store fichas left, 2 matched; its 62 "inserted" offers were all item ids already on file (cached re-apply, same as 10-11), so products.ts was restored to the pre-GB snapshot.

- CSV feeds (Awin minus boots-only Gigasport/Clovis + 5 Rakuten BR + Futbol Factory + Shop Real Betis + **Pro:Direct ES/UK, fresh Sunday build**): **zero NEW products**; 30 season conflicts, all repeats. Pro:Direct conflicts are 25/26 older stock or already on file by URL (Galatasaray 26/27 on `galatasaray-home-2026`, NY Red Bulls/LAFC "2026" on the 26/27 ids). Pro:Direct UK added England home/away 2026 and Ajax home 26/27 offers. Umbro MID 41001 still absent from the Rakuten FTP (31st pass).
- Swaps reverted: FootStore ES `realmadrid-goalkeeper-202627` -> third GK (6th time), Futbol Factory `acmilan-training-202526` 17.95 -> 39.95 and Shop Real Betis `realbetis-training-202526` blue -> pink (old offers still in their feeds and cheaper), FootStore ES `marseille-training-202526` -> warm-up 781554-23 (not blocklisted: SportIsGood ES already sells that warm-up on the same ficha, so the ficha mixes both), PlanetFoot `por-home-2026` -> **Rafael Leão N°17 print** (blocklisted, like Nuno Mendes on 10-17). FootStore ES "Camiseta local **OL Lyonnes** 2026/27" (adidas KM2002) was inserted on `lyon-home-202627` -- it is the women's club's own kit (different crest, Mastercard), removed and blocklisted by image slug.
- Women: 239 picks, 0 new; FootStore ES `chelsea-home-women` swapped to the 159 EUR Authentic -- reverted.
- eBay current: 0 new, ~20 offers. Dropped/blocklisted the $28.98 template seller (Venezia third, Curaçao home "26-27"), an Atlético Nacional "+ name + number" and a render-only Millwall home 26/27 at 17.54 GBP. Reverted eBay ES `fcbasel-away-202526` (79.73 -> 150.36 "auténtica") and eBay GB `millwall-goalkeeper-202627` (alternative -> home GK, as on 10-15). Kids: 3 eBay US offers (Pumas home/third, Curaçao home).
- eBay retro: 36 inserted / 13 refreshed / 17 already on file, 2 re-keyed twins, 3 new fichas after photo review (Ipswich home 19/20 adidas and 24/25 Umbro, Orlando Pirates away 19/20). Dropped: AEK "Rivaldo", a "Danneggiata" Sporting KC (both blocklisted), a $500 Pumas 98/99; skipped Venezia home "2022" (both 21/22 and 22/23 on file) and a $429 "Nike" Venezia 20/21.
- Tickets 14 new / 32 dropped of 2413; `Åråsen Stadion` -> Lillestrøm added to the overrides. GTIN 2677 of 13715 (19.5%). Colours 5 new, 0 errors. Price drops 702; Telegram posted 10. Soicos skipped (no claude-in-chrome).

## Daily pass (2026-10-19)

eBay rotation IT, ES, US (day-of-year 292 mod 3 = 1). Started at 06:25 UTC with only 920 `buy.browse` calls left in the old window: IT 20 (120/411, cycle 2), ES 20 (120/411, cycle 2), US 18 of 20 before the 429s (138/411, cycle 5; 2 teams stay pending). **After the 07:00 UTC reset the rate_limit API still reported remaining=0 with the next reset on 10-20 07:00, and a test search returned 429**, so neither eBay GB (stays at 20/50, cycle 3) nor `ebay_gb_retro.py` ran. The "free leftover quota before the reset" trick from 10-12 does not always apply: today's window looks rolling, not refilled.

- CSV feeds (Awin minus boots-only Gigasport/Clovis + 5 Rakuten BR + Futbol Factory + Shop Real Betis; Pro:Direct skipped, 26 h old): 0 NEW, 30 season conflicts, 29 of them repeats. The new one, FootStore ES "Maillot Tercero Inter Miami FC 2026/27" (adidas KE6326), is a **white** shirt with a geometric pattern, a different design from the blue 2025/26 third (KA7502/JN8479). Photo-checked against adidas ES's KE6325 and created as `intermiami-third-202627` (brand added by hand). adidas ES/PT only sell it with a Messi print, so it has no offers there. Umbro MID 41001 still absent from the Rakuten FTP (32nd pass).
- Swaps reverted: Futbol Factory `acmilan-training-202526` 17.95 -> 39.95 (again), FootStore ES `brasil-prematch-2026` green IH1662 -> blue IH1659, AdidasES `col-away-2026` -> Authentic 150, FootStore ES `marseille-training-202526` -> warm-up (again), FootStore ES `realmadrid-goalkeeper-202627` -> third GK (7th time), PlanetFoot `por-home-2026` -> **Ronaldo** print (blocklisted by slug, the 3rd player print on this ficha after Nuno Mendes and Leão).
- Women: 237 picks, 0 new, no swaps.
- eBay current: 0 new, 8 inserted. Dropped/blocklisted: Bahia "Player Version", Le Havre and Auxerre on the wire-mesh replica wall, a Paris FC template render, Venezia home/away/third "26-27" at 31 EUR (Chinese-labelled hangers, same replica factory) and a youth Pumas GK. St. Louis away "26/27" on IT is the same item id that is already on file via eBay ES. Kids: 1 inserted (Nashville third).
- eBay retro: 63 inserted / 19 refreshed / 36 already on file, 8 re-keyed twins, 2 new fichas (Burnley away 20/21 LoveBet, Cagliari away 24/25). Dropped: 3 Pumas "giovane" youth shirts, 2 long sleeves and a Pumas "giovani bambini" that `bad(retro=True)` lets through (its kids check is off for retro). Skipped: a Lecce 19/20 on the carpet-and-green-tag replica look, Venezia home "2022" and the 380-465 EUR Venezia 20/21 (both as on 10-18), Parma "02/2003".
- Tickets 1 new / 20 dropped of 2394. GTIN 2680 of 13889 (19.3%). Colours 2 new, 0 errors. Price drops 1470; Telegram posted 10. Soicos skipped (no claude-in-chrome).

## Daily pass (2026-10-21)

eBay rotation US, IT, ES (day-of-year 294 mod 3 = 0), then GB, started at 06:28 UTC with 1400 `buy.browse` calls left in the old window (reset 07:00): US 20 (178/411, cycle 5), IT 20 and ES 20 (160/411, cycle 2), GB 10 (**cycle 3 finished**, 50/50). After the reset the quota was back at 5000, `ebay_gb_retro.py` ran on it.

- CSV feeds (Awin minus boots-only + 5 Rakuten BR + Futbol Factory + Shop Real Betis; Pro:Direct skipped, 3 days old): Guingamp home/away/third 26/27 and Red Star home 25/26 (Kappa, FootStore ES) created. Dropped: Rayo home 26/27 FansJerseyHub (AI-generated photo), Freiburg away 26/27 (FansJerseyHub is the only source). Umbro MID 41001 still absent from the Rakuten FTP (32nd pass). Futbol Factory / Shop Real Betis need the `;`-to-`,` conversion first (`tradetracker_convert.py`) and Betis' `stock != 0` filter, otherwise `pick_no_size.py` returns 0.
- Removed after insertion (blocklisted): FansJerseyHub "Player Version" Fenerbahce home/away, Napoli third "Euro Jersey", a Neymar print on Santos. Price-up swaps >10 % reverted again (ForumSport France/England/Milan, Futbol Factory AC Milan training, FootStore ES Real Madrid GK).
- Women: 0 new fichas; FootStore ES Inter Miami home women "Messi" print created by `apply_women.py` and removed (blocklisted by awin id `p=46363351639`).
- eBay current: 0 new (Bulgaria away = render image, Schalke away season unverifiable, Portsmouth away 26/27 season unverifiable; Jordania/Argentina/Espana keys were Brazil/River/Celta). The $28.98 / 31.21 EUR / 31.47 EUR "JERSEY ..." template seller was removed again from inserts and swaps. Kids: 1 insert + refreshes, player prints excluded via the exclude arg.
- eBay retro: 334 raw, 185 keys after text filters (player numbers, reissue/retro/replica, kids, long sleeve); 15 new fichas after photo review (brasil away 2006, espana home 2018 / away 2012, francia 2016/17, italia 2023, schalke 2000 and 2016/17, canada x2, romania, bosnia x2, guatemala away, eslovaquia, israel). Photo-dropped: a Brazil 2020/21 "Copa America final" with a custom 10, a "2010/11" Brazil that is a 2019 shirt, an unbranded "SPORT" Honduras. The filter does NOT catch player names written as words (Kante, Pogba, Kane...): the merge-into-existing set needed a second pass by title.
- `ebay_gb_retro.py` re-applied its cache again: 75 "inserted", only 10 with an item id not already on file -- kept those 10, restored the rest.
- Pro:Direct skipped (stale). Boots / gear not re-run (no FAIL/WARNING in daily_refresh). Soicos skipped (no claude-in-chrome). Tickets 41 new / 16 dropped of 2414.

## Daily pass (2026-10-22)

eBay rotation IT, ES, US, then GB (day-of-year 295 mod 3 = 1): IT 20 (180/411, cycle 2), ES 20 (180/411, cycle 2), US 11 of 20 before the 429s (189/411, cycle 5), GB 0 of 50 (429s straight away, cycle 4 state saved). `ebay_gb_retro.py` not run (no quota). Pro:Direct skipped (Oct 18 files, >24 h). Umbro MID 41001 still absent from the Rakuten FTP (33rd pass). The Sport Recife (54213) download got truncated once (curl timeout) -- `gzip -t` before converting. Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL/WARNING in daily_refresh).

- CSV feeds: 1 new product, `nice-third-202627` (Kappa gold, FootStore ES; the 25/26 third is blue). Dropped + blocklisted: FansJerseyHub Rayo home 26/27 (AI photo) and Freiburg away 26/27 (only source), as on 10-21 -- they were NOT in the blocklist before and came back; now they are. Swaps reverted: FansJerseyHub `bar-away-2025` -> Lewandowski print, FootStore ES `estunis-third-202526` -> Pro 108 EUR, ForumSport `argelia-prematch-2026` +12 %. `diffoffers`-style check (compare min price per product+store before/after, flag >10 % rises and title changes) is the quickest way to catch these.
- Women: 0 new fichas kept; `intermiami-home-women` (Messi print) re-created by `apply_women.py` and removed again, `alemania-third-women` swapped to a long sleeve (+10 %) -- reverted, both blocklisted by awin id.
- eBay current: 1 new (Uruguay pre-match Nike 2026, real photo). Dropped: Jordania (Brazil/PSG), Argentina|third (River), Espana|third (Celta), Uruguay|third (Penarol), Colombia|third (Tolima), Rotherham away ($19.85 "S-6XL" template), Blackburn render, Cabo Verde "tempo" player-version replica. Swaps reverted (price up >10 % or print/template): 20 current, 5 kids. Blocklisted 8 item ids (Croatia "Mens Jersey 27" x2, Uruguay Nunez, Colombia Rios, Indonesia Beckham, PSG Dembele, France template, Argentina Messi).
- eBay retro: 466 picks -> 466 after text filters, 366 already on file by item id, 100 fresh; 41 offers inserted + 61 replaced into existing fichas (21 price-up replacements reverted), 19 new fichas after photo review. Photo-dropped: Argentina 2018 (front 10 print), Brazil 2020/21 (Copa America final patch + 10), Germany 1988 (adidas Originals reissue), England 1996/97 (reissue tag), Italy 1996/97 (reproduction look), Colombia 2015/16 (that is the AWAY, not home), Man Utd "2019/20" third (is the 2015/16 Chevrolet), Liverpool away 2021 (bagged, no photo of the shirt), Barcelona 2011/2015 (back-only photos). `dedupe_same_url.py` afterwards removed 40 repeated eBay rows: retro_offer_merge compares the URL with tracking params, so run it after every retro merge.

## Daily pass (2026-10-25)

eBay rotation IT, ES, US, then GB (day-of-year 298 mod 3 = 1), all four with a full 20 teams (IT 240/411, ES 240/411, US 249/411 cycle 5, GB cycle finished) and no 429s; `ebay_gb_retro.py` ran after. Pro:Direct skipped (Oct 18 files). Soicos skipped (no claude-in-chrome). Umbro MID 41001 still absent from the Rakuten FTP (34th pass); Cruzeiro (54198) download was truncated once -- retried, `TRL|` count checked. Boots / gear not re-run (no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated from `FORUMSPORT.csv` (4 product_types: oficiales, oficiales niño, portero, portero niño). `tsc` needs `NODE_OPTIONS=--max-old-space-size=8192` now (OOM at the default heap).

- CSV feeds: new fichas `kaizerchiefs-home/away-202627` and `redstarfc-home-202627` (FootStore ES, photo-checked), `celtic-away-202526` (adidas ES, from a season_conflict: only 26/27 was on file). Dropped: FansJerseyHub Besiktas away "Player Version", Corinthians LS player-version training. Rakuten BR player-name prints (Everton nº7, Néiser nº22, Matheus Bahia nº6, Santos third "Jogador") removed from inserts. Swaps reverted: 105+9 price-up >5 %, plus Real Madrid GK Local->Third, Inter treino black->grey, Roma LS training->warm-up.
- eBay: new `boca-goalkeeper-202627`, `boca-prematch-202627`, `stuttgart-away-202627` (US), `celtic-prematch-202526` (GB). Dropped: Jordania/Tailandia/Penarol/Tolima keys (clubs or Brazil under national keys), $28.98/31.31 "JERSEY ..." template seller (again), Rotherham away $19.85, Portsmouth/Watford GB, Kipsta "Italia" kids, kids shirts from 2014-2022 filed as current (Barcelona DJ7849, Colombia HD8853, Robben, Portugal 640889, RB Leipzig). All blocklisted by item id.
- eBay retro (IT/ES/US): 698 keys after text filters, 88 existing-ficha keys merged (19 price-up swaps reverted), 25 new fichas of 73 candidates after photo review. Photo-dropped: Inter 88/89 Uhlsport, Milan 1990 Mediolanum, Napoli 1984 CIRIO, Marseille 96/97, Italy 96/97 (all reproduction looks), Milan "2000-02" (is the 2003/04 Meriva shirt), Milan 2011/12 away (is 12/13), Udinese 2024/25 away ("Io sono Friuli" yellow), Bologna third.
- `ebay_gb_retro.py` re-applied its cache again: 81 "inserted", 16 with an item id not in HEAD, 7 kept after text review; the other 74 removed.
- Women: 0 new fichas, offers refreshed in 10 stores (9 price-up swaps reverted).

## Daily pass (2026-10-26)

eBay rotation ES, US, IT, then GB (day-of-year 299 mod 3 = 2), full 5000/5000 quota at the start, all four with 20 teams and zero 429s (ES 260/411 and IT 260/411 cycle 2, US 269/411 cycle 5, GB 20/50 cycle 5). Pro:Direct skipped (Oct 18 files). Soicos skipped (no claude-in-chrome). Umbro MID 41001 still absent from the Rakuten FTP (35th pass); Santos (54196) timed out once, `gzip -t` + retry. Boots / gear not re-run (no FAIL/WARNING in daily_refresh).

- CSV feeds: 1 new ficha, `paisesbajos-prematch-2026` (FootStore ES, Nike x Patta IH1678, photo-checked). Skipped: FansJerseyHub Pumas third 26/27 (only source), Tigres third 26/27 (AI-generated model photo, blocklisted), Besiktas "Player Version" x2 (blocklisted), ShopTimao LS "Jogador" training; all other season conflicts are repeats (FJH 25/26 thirds, PSG third 26/27, ForumSport "25" prematch, Internacional "26", Norway 2025). Rakuten player prints came back (Santos "Everton nº7" x3, Cruzeiro "Néiser Villarreal Nº22", Inter "Matheus Bahia Nº6") -- removed again and **now blocklisted by product code** (SID-02AH-374 etc.), they were not before. Swaps reverted: 113 price-up >5 %, Inter treino preto->cinza, Roma LS training->warm-up (again), Reebok UK titles "Reebok - X, Size: S".
- Women: 238 picks, 0 new, 10 price-up swaps reverted.
- eBay current: 4 new (`stuttgart-away-202627` Jako red ES, `werderbremen-training-202627` hummel US, `mainz-third-202526` Jako cream US, `leicester-training-202627` adidas GB). The $28.98 / 31.31 EUR "JERSEY X ..." template seller (Freiburg, Werder, Union, Augsburg, Köln, Mainz, Nice) blocklisted again by item id, plus Pogba/Knauff/Hincapie prints and a Stuttgart name+number transfer set. **`mainz-home-202526` and `werderbremen-third-202526` are now empty fichas** -- their only offers were that template seller.
- eBay retro: 38 dropped by text (Balotelli, Pizarro x3, Stindl, Golovin, Wirtz, Werner, Kainz, Glatzel, Valbuena..., shirt pins, a 15-16Y kids, a "7/10" used, generic "Camiseta de fútbol para hombre roja ... Red Bull Leipzig" knock-off titles), 300-400 EUR seller skipped for new fichas; 104 offers merged (8 price-up swaps reverted), 16 new fichas after photo review (Belgium away 08/09 was a render, dropped).
- `ebay_gb_retro.py` re-applied its cache again: 71 "inserted", 4 genuinely new item ids kept (a Zanetti print blocklisted).
- **Helper pitfall**: a quick "remove offers by item id" script that drops a block once it has no `store:` line also drops the ~100 legitimate empty-offers fichas (`offers: [\n    ],`). Never drop blocks when removing offers.
- Tickets 2 new / 28 dropped of 2326. GTIN 23492 of 36262. Colours 18 new, 0 errors. Price drops 808; Telegram posted 10.

## Daily pass (2026-10-27)

eBay rotation US, IT, ES, then GB (day-of-year 300 mod 3 = 0), 5000/5000 quota at the start, all four with 20 teams and zero 429s (US 289/411 cycle 5, IT 280/411 and ES 280/411 cycle 2, GB 40/50 cycle 5). **FootStore FR and Sport is Good FR feeds now answer 404** (this morning FootStore FR timed out, SIG FR was already 404; retried at ~10:00, both 404): their offers were left untouched by refresh_offers and they were left out of the adult/women passes (yesterday's file only). If it persists, check the Awin panel for those two programmes. Pro:Direct skipped (Oct 18 files). Soicos skipped (no claude-in-chrome). Umbro MID 41001 still absent from the Rakuten FTP (36th pass). Boots / gear not re-run (only the FR feeds failed, and a retry did not bring them back).

- CSV feeds: 1 new ficha, `redstarfc-away-202627` (Kappa black/green 33263MW, FootStore ES, photo-checked). Skipped: Norway "home 2025" FootStore ES (Nike IH0809 authentic of the 2026 home on file, 149 EUR one size), FansJerseyHub Panama third 2025 (only source), ShopTimao LS "Jogador" training. Santos "Everton nº 7" came back AGAIN through `refresh.py` as an INSERT into `everton-away-202627` (the product-code blocklist does not reach refresh.py) -- removed. Swaps reverted: 56 price-up >5 %, plus Corinthians "Patch Campeão", Cruzeiro "Rhuan Nº40", Santos/Inter training colour changes, Roma warm-up, Reebok UK "Size: S" titles (x6).
- Women: 239 picks (FR stores dropped from the manifest), 0 new, 7 price-up swaps reverted.
- eBay current: 3 new (`everton-goalkeeper-202627` Castore yellow GB, `leeds-prematch-202627` adidas GB, `nantes-away-202526` Macron map shirt ES from a season_conflict). Dropped: the $28.98 "Mens Jersey" template seller again (Norway training/third/away, Saudi training, Wales, Ecuador, Australia, Senegal, Nigeria, Mexico GK/training), Colo-Colo under `chile`, Real Madrid under `japon`, McTominay/Çalhanoğlu prints, $15-22 "World Cup" USA/Mexico listings, Mexico pre-match sweatshirts, a South Korea GK render, Ipswich "26/27" (HALO Umbro, season unverifiable), Bournemouth "25/26 third" (untagged), price outliers (Man Utd 248 GBP, Norway GK $210, Swiss stadium 109 EUR). 41 item ids blocklisted.
- eBay kids: 4 inserted + 4 refreshed; New Mexico United under `mexico`, a Chicharito 2014 print and a 2022 USA shirt excluded.
- eBay retro: 447 offers / 279 keys, 54 dropped by title (Bale x5, Larsson, Shevchenko, Zinchenko, Reyna, Musah, Dempsey, Iheanacho, Tomiyasu, Estay, Caicedo, Advíncula, Guerrero, Diego; adidas reissues Belgium 1986 / Chile 93-94 / Sweden 1994 JN3714 / Wales 1956; Hearts and Grenchen under national keys; >250). Merged 151 inserts + 72 replaced (14 price-up reverted); `dedupe_same_url.py` then removed 171 repeated rows. 11 new fichas after photo review; two more were twins of existing fichas under another season label (`escocia` Euro 2020 home = `-202021-`, Flamengo 2022 home = `-2022-`) and were merged instead. Photo-dropped: USA 2016 away (#12 print), Mexico "home 2017" (training top), Ukraine "away 2012" (the yellow home), Belgium away 08/09 (render), Australia away 14/15 / home 19/20 and Scotland away 2018 (season does not match the shirt).
- `ebay_gb_retro.py`: **"single-store retro fichas unreviewed: 0"** -- the pass has run out of fichas; its 63 "inserted" were all item ids already on file (cache re-apply), restored.
- Tickets 1 new / 25 dropped of 2302. GTIN 23490 of 36307. Colours 8 new, 0 errors. Price drops 887; Telegram posted 10.

## Daily pass (2026-10-28)

eBay rotation IT, ES, US, then GB (day-of-year 301 mod 3 = 1), started at 06:24 UTC with 1000 calls left in the old window; all four ran 20 teams, no 429s (IT 300/411 and ES 300/411 cycle 2, US 309/411 cycle 5, **GB finished cycle 5**). FootStore FR / Sport is Good FR still 404 (2nd day): left out of the adult and women passes. Pro:Direct skipped (Oct 18 files). Soicos skipped (no claude-in-chrome). Umbro MID 41001 still absent from the Rakuten FTP (37th pass). Boots / gear not re-run.

- CSV feeds: 0 new fichas. Skipped: FootStore ES Netherlands prematch (only XS left, the ficha was retired 10-27 for being sold out), FansJerseyHub Real Sociedad third 26/27 and Panama third 2025 (only source), ShopTimao LS "Jogador" training, all repeat conflicts. Swaps reverted: 51 price-up >5 %, Real Madrid GK third, Inter treino colour, Roma warm-up, Reebok UK "Size: S" titles; Santos "Everton Nº 7" insert removed again.
- Women: 1 new (`venezuela-home-women`, adidas CL JY5077, brand added by hand); Chelsea Authentic / Spain "2 Étoiles" swaps reverted.
- eBay current: 2 new (`penarol-home-2026` Puma, `wolves-goalkeeper-202526` SUDU black). The $28.98 / 31.52 EUR "JERSEY X" template seller is back on Brazilian/Portuguese clubs (Grêmio, Colo-Colo, Palmeiras, Braga, Peñarol, Santos) -- blocklisted. **"Charly"/"Club Santos ... Puma" = Santos Laguna under `santos`** (current and retro) -- blocklisted. Grêmio home "2026 Banrisul" on carpet without the sponsor dropped. Sunderland GK GB colourway swap reverted.
- eBay retro: 41 dropped by title on existing fichas (player names, reissues, Ad1das fakes, MAS Fès under `marruecos`, Olyroos U23), 20 new fichas after photo review; 3 twins merged (Flamengo 2024 -> 2024/25, Celtic Bumblebee 2009 -> 2009/10). Photo-dropped: Ukraine "away 2012" (yellow home again), Rangers LS third, São Paulo 2023 away/third (unverifiable), Flamengo 22/23 carpet replica.
- `ebay_gb_retro.py`: 17 single-store fichas, 70 "inserted" of which 7 new item ids -- kept 6 (a Corinthians CD4152 "2023/24" removed).

## Daily pass (2026-10-29)

eBay rotation ES, US, IT, then GB (day-of-year 302 mod 3 = 2), all four 20 teams, no 429s (ES 320/411 and IT 320/411 cycle 2, US 329/411 cycle 5, GB 20/50 cycle 6). **The 06:07 `download_feeds.py` failed 4 feeds with `OSError: [Errno 122] Disk quota exceeded`** (FootStore FR, ForumSport, Sport is Good ES/FR): `/tmp` is a 7.3 GB tmpfs and old `/tmp/s10xx` scratch dirs had filled it. Deleted them, re-downloaded the four (all OK, **FootStore FR / Sport is Good FR are back** via the standard feed) and re-ran `refresh_offers.py --only` for those stores, then refresh_boots/refresh_gear (their feeds had FAILed). **The same tmpfs also made `npm run build` die with exit 137 (OOM killer, swap full)**: deleting `/tmp/tsx-1000` (~850 MB, regenerable) and building with `--max-old-space-size=6144` passed. Clean `/tmp/s10xx` at the end of each pass. Pro:Direct skipped (Oct 18 files). Soicos skipped (no claude-in-chrome). Umbro MID 41001 still absent from the Rakuten FTP. Sportsafe UK is gear-only, not mined for jerseys.

- CSV feeds: 6 new fichas, all from the returning FR feeds and photo-checked: `rbsalzburg-home-202627` (Puma 784368-01), `heerenveen-home-202627` (Macron 600153560001), `nantes-home-202627` (Macron 400125970001), `wrexham-away-202627` (charcoal/red, the 25/26 was yellow), `auxerre-away-202627` (Authentique 400126090001), `auxerre-third-202526` (black, M only); brand set by hand. ~80 FR offers inserted on existing 26/27 fichas. Skipped: Netherlands prematch (XS only), Sport Recife "Away 2026" gold (M only, photo 403, ambiguous vs the 26/27 gold on file), Internacional "26", FJH-only conflicts, ShopTimao LS "Jogador". Santos "Everton Nº 7" insert removed again. Reverted 100 price-up swaps plus Spain "2 Étoiles", Corinthians "Patch Campeão", Cruzeiro "Rhuan Nº40", Santos/Inter training colours, Roma warm-up, Real Madrid GK third, Reebok UK "Size: S".
- **Pitfall**: passing store names through `while read f s c` splits on spaces, so I used `Futbol_Factory` / `Shop_Real_Betis` and refresh.py inserted 25 offers under those labels. Removed and redone. Quote store labels.
- Women: 1 new (`marseille-home-women`, Puma 784255-01), 9 inserts; reverted 20 price-ups, Spain 2 Étoiles, Chelsea Authentic, a long-sleeve Germany third.
- eBay current: 0 new. The $28.98 / 31.44 EUR "JERSEY ..." template seller is back across Liga MX / Brazil / Argentina (Leon, Cruz Azul, Tigres, Racing, San Lorenzo, Cruzeiro, Botafogo, Vasco, Mineiro, Olympiacos) plus "Player Version" Cruz Azul/Tigres and a "3D" Chivas: 28 item ids blocklisted and 15 existing offers removed, which **left 5 fichas empty** (botafogo third/GK 2026, sanlorenzo home/away 2026, racingclub away 2026). Also removed a template Nike training *vest* from `atleticomineiro-training-2026` (adidas club). GB: Watford/Rotherham/Peterborough/Leicester "Large, XL, XXL" / "S-5XL" listings and a Millwall GK render dropped. LA Galaxy away "2025/26" (ES/IT) inserted on `lagalaxy-away-2025`.
- eBay kids: 2 new (`lagalaxy-away-kids`, `monterrey-third-kids`); Nike Club América kids (pre-2025 maker) and a watermarked kit set dropped; 25/26 Tigres offers removed from the 26/27 kids ficha.
- eBay retro: 35 dropped by title on existing fichas (Chicharito, Nani, Larin, Mueller, Defoe, Montero, Alvarado, an Orlando cap, a Benfica figure, youth sizes, a 1992 reissue, >250), 148 inserted / 98 replaced, 21 price-ups reverted; 15 new fichas after photo review (dropped: Chivas 20/21 home/away press renders, Club América third 22/23 render, Orlando away 2017 render, Rangers away 11/12 back-only "BUTCHER 6"). Bloemfontein Celtic shows up under `celtic`.
- `ebay_gb_retro.py`: 67 "inserted", 65 were the cached re-apply (removed), 2 kept on today's new fichas.
- Tickets 10 new / 23 dropped of 2283. GTIN 24516 of 37970. Colours 18 new, 0 errors. Price drops 1626 (the FR feeds returning moved many prices); Telegram posted 10.

## Reebok UK (2026-10-25)

Awin aid 121516. `AWIN_FEED_URL_REEBOK_UK` -> `/tmp/feeds/REEBOK_UK.csv`: the
same reebok.eu catalogue as Reebok DE (same `product_GTIN` and
`parent_product_id`), in English and GBP, links to reebok.eu/en-gb. Use
`store_name "Reebok UK"`, currency `GBP`. Its 26 jersey offers sit next to the
Reebok DE offer of the same ficha (matched by `parent_product_id`), and
`refresh_offers.py` refreshes them nightly. `delivery_cost` is always 5.99
and wrong: `FREE_FROM` in refresh_offers.py (also applied by refresh.py)
charges 5.99 under 50 and 0 from 50, for both Reebok stores. extract.py
learned "Goal Keeper" (two words) and "Boy's" (kids; only WITH the
apostrophe, so BSC Young Boys still matches). Kids sizes YXS/YS/YM/YL/YXL are
stored as 5-6/7-8/9-10/11-12/13-14, women's 36-44 as S-XXL, as for DE.

## Daily pass (2026-11-01)

eBay rotation ES, US, IT, then GB (day-of-year 305 mod 3 = 2), all four 20 teams, no 429s (ES 380/411 and IT 380/411 cycle 2, US 389/411 cycle 5, GB 20/50 cycle 7). Umbro MID 41001 still absent from the Rakuten FTP (38th pass); the 5 BR feeds passed `gzip -t`. Pro:Direct skipped (Oct 18 files). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated by `product_type` filter.

- CSV feeds: 0 new fichas (Netherlands prematch XS only, Panama / Real Sociedad third FJH-only, ShopTimao LS "Jogador" training; all conflicts are repeats). Swaps reverted by a per-(ficha, store) price/title diff against HEAD (123 adult + 16 women + 7 retro + 3 kids). Santos "Everton Nº 7" and an Inter Store Arsenal offer removed.
- eBay current: 0 new (Red Star third 25/26 white Macron = type unverifiable, Copenhagen 25/26 replica look, Millwall GK render, Charlton signed, Deportivo #7 print). Excluded: Leicester/Peterborough/Copenhagen/St. Pauli template listings, Millwall "COBURN 19" print. Kids: 0 new (Columbus third already on file), 4 refreshes.
- eBay retro: 4 new fichas (Seattle home 2017, NYCFC home 2021, Deportivo third 24/25, Red Star home 24/25); 2 NYRB twins and Columbus "2022" merged into existing ids. San Diego FC "2024-25" cannot exist (first season 2025).
- `ebay_gb_retro.py`: 1 single-store ficha left; its 58 "inserted" were all item ids already in HEAD -- restored.

## Daily pass (2026-11-04)

eBay rotation ES, US, IT, then GB (day-of-year 308 mod 3 = 2), all four 20 teams (US cycle 6, ES/IT cycle 3, GB cycle 8 start). Umbro MID 41001 still absent from the Rakuten FTP (39th pass); the 5 BR feeds passed `gzip -t`. Pro:Direct skipped (Oct 18 files). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (only the ProSoccer boots feed timed out in the morning download, old file kept). `FORUMSPORT_jerseys.csv` regenerated by `product_type`.

- CSV feeds: 0 new fichas (FJH-only Panama/Real Sociedad third, ShopTimao LS "Jogador" training, repeat conflicts). 83 price-up swaps reverted by a per-(ficha, store) diff against HEAD; Santos "Everton Nº 7" and an Inter Store Arsenal offer removed again.
- Women: 0 new, 10 price-up swaps reverted; an adidas MX Colombia away "women" offer with no women wording in the title removed.
- eBay current: 0 new. Millwall third 25/26 and GK 26/27 are renders, Almirante Brown "2026" home looks like a Flybondi-era shirt (season unverifiable), Norwich 26/27 at 310 USD, Watford/Leicester "Large, XL, XXL" template listings reverted.
- eBay retro: 29 dropped by title (player numbers/names), 115 offers inserted, 25 new fichas after photo review (dropped: a $28.98 "JERSEY Watford Home Retro" template, a Millwall 07/08 away with no crest, a back-only Birmingham 20/21 "Toral 23").
- `ebay_gb_retro.py`: 67 "inserted", 59 were item ids already on file (removed), 8 kept.

## Daily pass (2026-11-05)

eBay rotation US, IT, ES, then GB (day-of-year 309 mod 3 = 0), all four 20 teams, no 429s (US cycle 6 and ES/IT cycle 3 at 40/411, GB 40/50 cycle 8), ~35 min in total. Umbro MID 41001 still absent from the Rakuten FTP (40th pass); the 5 BR feeds were re-downloaded and checked with `TRL|`. Pro:Direct skipped (Oct 18 files). Soicos skipped (no claude-in-chrome). `refresh_boots.py` re-run because daily_refresh logged the FutbolEmotion timeout; this time the feed downloaded (1 new boot, 0 dropped). `FORUMSPORT_jerseys.csv` regenerated by `product_type`. Gear not re-run (no FAIL).

- CSV feeds (22 stores + Futbol Factory + Shop Real Betis): 0 new fichas, 1 offer inserted (AdidasPT Frankfurt home 25/26). Skipped as repeats: FJH-only Panama/Real Sociedad third and conflicts, ShopTimao LS "Jogador" training, Netherlands prematch. Every Replaced row was reverted with a per-(ficha, store) guard that restores HEAD's offer line for anything that already existed, so only inserts/new fichas survive (403 + 31 reverted). Removed again: Santos "Everton Nº 7", Inter Store Arsenal, AdidasMX Colombia away "women" without women wording.
- eBay current: 4 new (`heerenveen-away-202627` Macron burgundy US, `fcmagdeburg-home-202627` Hummel and `hertaberlin-home-202627` IT, `everton-goalkeeper-202627` and `newcastle-goalkeeper-202526` GB) + offers. Dropped/blocklisted: Hertha $28.98 template, Magdeburg/Regensburg "M - 5XL" third-party listings, Leeds "Wembley 26" back print.
- eBay retro: 40 US / 24 IT / 38 ES picks; 14 new fichas after photo review. The same eBay listing id is global across eBay/ES/IT/GB, so a "new" ficha can be a twin of one already on file under a single-year label (`fcingolstadt-retro-2015-home` = `-201516-`); `twin.py`-style merge handled 3, `dedupe_same_url.py` after the inserts removed 48 repeated rows. Photo-dropped: Wycombe third 18/19 (Utilita sponsor, season unverifiable), Hannover 96 "2021" (single-year label), Anderlecht 20/21 and 2024 (player names), Cheltenham signed.
- `ebay_gb_retro.py`: 9 single-store fichas left; 69 "inserted", 56 were item ids already in HEAD (removed), 9 genuinely new kept except a Millwall 5XL long sleeve.
- No PIL here: the photo contact sheet is made with node + sharp (`createRequire('/home/piojo/football-cult/package.json')('sharp')`).

## Daily pass (2026-11-12)

eBay rotation IT, ES, US, then GB (day-of-year 316 mod 3 = 1), all four 20 teams, no 429s (IT/ES cycle 3 at 120/411, US cycle 6 at 120/411, GB cycle 9 done 50/50), ~65 min (IT alone ~25, many search timeouts). Umbro MID 41001 still absent from the Rakuten FTP (41st pass); the 5 BR feeds re-downloaded and `TRL|`-checked. Pro:Direct skipped (Oct 18 files). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL; only FootStore FR / Futbol Emotion feeds were 23 h old). `FORUMSPORT_jerseys.csv` regenerated by `product_type`. Venue-city resolver took >2 min (Wikidata), 14 new ticket events.

- CSV feeds (22 stores + Rakuten BR + Futbol Factory + Shop Real Betis): 0 new fichas, 5 offers inserted (Palermo away / Dortmund training / Lazio third FootStore ES, Swiss home ForumSport, Real Madrid away AdidasCO). FansJerseyHub's 8 "new" 26/27 fichas (Brighton, Lecce x3, Bolivia x2, Blackburn) all use the SAME AI-generated model photo -> dropped; Futbol Factory Lazio "Mercury" training is a generic green shirt -> dropped. The Santos "Everton Nº 7" and Inter Store Arsenal inserts came back again -> removed. The `Replaced` swaps were reverted with a baseline diff (restore the baseline block, then append only offers of stores the block lacked).
- Women: 4 new FJH fichas, 3 were AI renders (Chivas third, Monterrey home/away) -> dropped, kept `monterrey-third-women` (flat-lay photo). 2 offers added (PSG GK, Real Madrid prematch).
- eBay current: US/IT/ES/GB 0 new fichas (San Jose away "2026-27" is the 2025 tie-dye shirt, season unverifiable; Orlando Pirates $28.98 / Curacao $35-37 / Pumas "personalizada" templates dropped); GB 2 new (`sunderland-goalkeeper-202627`, `celtic-training-202526`, brands set by hand). ~35 offers inserted.
- eBay retro: 128 raw keys, 23 dropped by title/price (player names, #N prints, $28.98 templates, defects); 94 offers merged into existing ids, 25 new retro fichas after photo review (1 placeholder image dropped). `ebay_gb_retro.py`: 56 genuinely new offers (sample of 21 by photo OK; two generic "Men's Football Shirt White ... Tee Top" Serbia/Chile titles looked like real shirts on photo).

## Daily pass (2026-11-13)

eBay rotation ES, US, IT, then GB (day-of-year 317 mod 3 = 2), all four 20 teams, no 429s (ES/IT cycle 3 and US cycle 6 at 140/411, GB 20/50 cycle 10). Umbro MID 41001 still absent from the Rakuten FTP (42nd pass); the 5 BR feeds re-downloaded and `gzip -t`-checked. Pro:Direct skipped (Oct 18 files). Soicos skipped (no claude-in-chrome). **`download_feeds.py` FootStore FR was failing for 2 days** (`could not convert string to float` on a row with a broken quote in the description, shifted columns): `to_google` now skips such a row; re-downloaded, `refresh_offers --only FootStoreFR`, boots and gear re-run (7 new boots, 0 new gear). Clean `/tmp/ebay_*` out dirs before mining: leftovers from the previous day were still there.

- CSV feeds: 1 new ficha (`alaves-third-202627`, ForumSport, Macron official photo; the ForumSport title "27" gives season 2027, fixed by hand to 2026/27) + 10 offers. FJH-only 26/27 fichas (Sporting CP 120th, Real Sociedad, Panama) skipped; Lazio "Mercury" and Corinthians LS Jogador skipped; Santos "Everton Nº 7" and Inter Arsenal removed again. Swaps reverted by keeping HEAD's block and appending only offers of stores the block lacked (`guard3` approach: the older guard dropped eBay lines whose store had been replaced).
- Women: Jamaica home (adidas) kept; Chivas third, Monterrey home/away and Napoli home/away dropped as AI renders.
- eBay current: 2 new (`lehavre-away-202627`, `minnesotaunited-training-2026`); 1860 Munich 244-319 outlier prices, $28.98 templates (Paris FC, Auxerre, Cagliari, Lecce, Sassuolo), GB size-range/print listings dropped.
- eBay retro: 13 new fichas after photo review; 51 `ebay_gb_retro.py` "inserted" rows were item ids already on file and were removed.

## Daily pass (2026-11-16)

eBay rotation ES, US, IT, then GB (day-of-year 320 mod 3 = 2), all four 20 teams, no 429s (ES/IT cycle 3 and US cycle 6 at 200/411, GB 20/50 cycle 11); IT slow (search/get_item timeouts), ~85 min in total. Umbro MID 41001 still absent from the Rakuten FTP (43rd pass); the 5 BR feeds re-downloaded and `gzip -t`-checked (note: `curl -f` on the FTP URL returns non-zero even on success here, drop `-f`). Pro:Direct skipped (Nov 15 files, >24 h). Soicos skipped (no claude-in-chrome). BSTN IT / FootStore ES / Reebok DE / Shop Real Betis / Adidas MX feeds had failed the 06:07 download (timeouts): re-downloaded, `refresh_offers --only`, boots and gear re-run.

- CSV feeds: 0 new fichas, 4 offers inserted (Norway / Netherlands goalkeeper 2026, FootStore ES+FR). Skipped: DeporteOutlet West Ham Umbro Pro training TM12537-143 (season unverifiable), FJH-only 26/27 fichas, Como third 26/27 PlanetFoot (same price/colour as the 25/26 on file), ShopTimao LS "Jogador". Swaps reverted by baseline diff (HEAD block + only offers of stores the block lacked); junk inserts (player names, kids, LS, $28.98 templates) dropped by the same step. NB: `junior` in a title regex must be `\bjunior\b` or "Boca Juniors" is dropped everywhere.
- Women: 1 new (`chelsea-away-women`, FJH, photo OK); 5 FJH AI renders (Chivas third, Monterrey home/away, Napoli home/away) dropped and blocklisted by slug.
- eBay current: 1 new (`brentford-away-202627` Joma, official photo). Boca/River training/prematch/GK, Independiente polo, GB Watford/Millwall/Rotherham/Charlton rejected (templates, prints, outlier prices, signed). 
- eBay retro: 13 new fichas after photo review (Brentford x3, Liverpool x3, Chelsea x2, Bayern, Bournemouth, Man Utd x2, PSG); 14 twins re-keyed onto existing ids. `ebay_gb_retro.py`: only 3 item ids not already on file were kept.

## Daily pass (2026-11-19)

eBay rotation ES, US, IT, then GB (day-of-year 323 mod 3 = 2), all four 20 teams, no 429s (ES/IT cycle 3, US cycle 6, GB cycle 11/12). Umbro MID 41001 still absent from the Rakuten FTP (44th pass); the 5 BR feeds `gzip -t`-checked. Pro:Direct skipped (Nov 15 files, >24 h). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated by `product_type`.

- **Gotcha: `ebay_mine_cycle.py` writes its `*_picks.json` incrementally**, so the out dir exists (with partial files) while the batch is still mining. Wait for the `[EBAY_xx] Done.` line before splitting; this pass processed US early (150 of 181 retro, 14 of 24 current) and had to redo it.
- CSV feeds (22 stores + Rakuten BR + Futbol Factory + Shop Real Betis): 1 new ficha (`colocolo-training-2026`, AdidasCL, season 2026 because Chilean clubs use calendar years), 1 offer inserted (AdidasMX South Africa away player version). Dropped: FJH Sevilla third (cheap replica photo) and Rayo home (AI render), Blackburn FJH home/third offers (same AI model), Santos "Everton Nº 7", Umbro UK England O2 LS (rugby), West Ham Umbro Pro training (season unverifiable), ShopTimao LS "Jogador". Swaps reverted with a per-(ficha, store) baseline diff (keep HEAD's block, append only offers of stores the block lacked; keep HEAD's offer order).
- Women: 0 new, 0 inserts (13 swaps / 33 FJH swaps reverted).
- eBay current: US 1 new ficha (`hoffenheim-away-202627`, Macron official photo) + 6 offers; ES 1 (Osasuna home); IT 7; GB 0. Dropped: $28.98/31.95 template listings, player prints (Modric, Dybala, Di Lorenzo, De Bruyne, Endrick, Durmonay), 289 EUR outliers, Roma away 2025/26 filed on 26/27 kids.
- eBay retro: 45 new fichas after photo review (41 ES+US, 4 IT); the Bundesliga seller with 399.95/299.95 prices and 32.22 "RETRO UOMO" templates dropped; back-printed player names, long sleeves and "7/10" used shirts dropped by title or photo (~35 offers). `dedupe_same_url.py` removed 184 repeated rows afterwards. `ebay_gb_retro.py`: 72 "inserted" -> 10 genuinely new kept after photo review.

## Daily pass (2026-11-21)

eBay rotation IT, ES, US, then GB (day-of-year 325 mod 3 = 1), all four 20 teams, no 429s (IT/ES cycle 3 at 279/260 of 412, US cycle 6 at 300/412, GB cycle 12 at 20/50). Umbro MID 41001 still absent from the Rakuten FTP (45th pass; 5 BR feeds `gzip -t` OK). Pro:Direct skipped (Nov 15 files). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (daily_refresh had no FAIL). `FORUMSPORT_jerseys.csv` regenerated by `product_type` (only the 4 oficiales/portero types: the broader `camiseta` match also pulls basketball and rugby).

- CSV feeds (22 stores + Rakuten BR + Futbol Factory + Shop Real Betis): 1 new ficha (`westham-training-202627`, Futbol Factory, New Balance, photo OK), 6 offers inserted (ForumSport Dortmund/Arsenal prematch/Valencia, FootStore FR Red Star, FootStore ES Marseille/Salzburg). Dropped: FJH-only 26/27 fichas (Brighton, Lecce, Bolivia, Sevilla, Rayo: AI model photo), Blackburn/Crystal Palace FJH offers, Umbro England LS O2 (rugby), Santos "Everton Nº 7", ShopTimao LS Jogador, DeporteOutlet West Ham Umbro Pro. `pick_no_size.py` needs a COMMA csv: Futbol Factory's feed is `;`-delimited, so it silently gives 0 picks until converted (do it with csv.DictReader(delimiter=';') -> comma).
- Swaps (`Replaced`) reverted with a baseline guard: per (ficha, store) keep HEAD's offer line, append only offers of stores the block lacked. NB `split_blocks` strips the indentation of the 2 blocks written as `  {` (fiorentina-third-202627, mallorca-training-azul-202526): re-add it after every rewrite or the diff shows spurious changes.
- Women: 0 new, 0 inserts.
- eBay current: IT 6 offers, ES 1, US 17 offers + 5 new fichas (saopaulo GK, gremio home, penarol home/away/third), GB 3 new fichas after photo (millwall home 26/27, westbrom third 26/27, hibernian away 25/26). Dropped: $28.98 JERSEY templates, Korea GK render, Watford "Large, XL, XXL" template, Leicester template, Norwich LS, signed Charlton, Ochoa/Hakimi/Son player prints, Shakhtar filed as Ukraine, Santos Laguna filed as Santos.
- eBay retro: 73 new fichas after a 4-sheet photo review (88 candidates; dropped mock "ANY NAME" photos, back-only prints, a pin badge, a long sleeve, model photos). 399.95/299.95/499.95 and 31.97 "JERSEY ..." seller prices are filtered by price. `ebay_gb_retro.py`: 15 genuinely new offers (3 dropped: Newport Corinthians AFC, Korea Ladies, USA "T-Shirt Top").

## Daily pass (2026-11-24)

eBay rotation IT, ES, US, then GB (day-of-year 328 mod 3 = 1), all four 20 teams (IT/ES cycle 3 at 339/320 of 412, US cycle 6 at 360/412, GB cycle 13 at 20/50). **The US batch crashed on its very first team with an unhandled `TimeoutError` (read timeout) in `ebay_mine_cycle.py`**, so the chain went straight on to GB; re-running US after GB (fresh out dir) worked. Wrap the chain so a crash is noticed. Umbro MID 41001 still absent from the Rakuten FTP; the 5 BR feeds re-downloaded and `gzip -t` OK. Pro:Direct skipped (Nov 15 files). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (daily_refresh had no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated by `product_type`. `NODE_OPTIONS=--max-old-space-size=6144` needed for tsc and build; `rm -rf /tmp/tsx-1000` first. NB: `dedupe_same_url.py` has no `--help`, any argument just runs it.

- CSV feeds (21 stores + PROSOCCER + Rakuten BR + Futbol Factory + Shop Real Betis): 0 new fichas (FJH-only Lecce/Bolivia/Rayo/Panama, Colo-Colo "Tercera Camiseta" with no season at 26,990 CLP is the older third, the 26/27 one is the 69,990 "Tercer Uniforme"; ShopTimao LS Jogador). 5 genuine offer inserts (Cote d'Ivoire CAN 2025 away FootStore ES/FR, Corinthians third 26/27 FootStore ES/FR, Malaga prematch Futbol Factory). ForumSport Germany "2026 tercera" dropped (landed on the 25/26 ficha). Swaps reverted with the baseline guard (HEAD block + only offers of stores the block lacked).
- Women: 1 new (`chile-away-women`, adidas CL), 1 insert (Marseille home FootStore ES).
- eBay current: IT 5 offers, ES 4, US 15 + `nuevazelanda-prematch-2026`, GB `hibernian-away-202526` + 7 offers. Dropped/blocklisted: $28.98/32.17/32.43 templates, personalised, player prints, Galatasaray 274-294 outliers, a Fluminense/Cruz Azul/Tigres GK template, PSG "Qatar" collisions (filed under qatar), UAE away + DR Congo third/away (photo shows an Italy-style crest / type unverifiable).
- eBay kids: US 3 new (`qatar-home-kids`, `nuevazelanda-home-kids`, `panama-away-kids`) + 3 offers, ES 2, IT 1.
- eBay retro: 48 new fichas IT/ES + 16 US after a 3-sheet photo review (dropped: back prints, long sleeves, signed, a 1998 Iran ad collage, a sleeveless NZ shirt, Cruzeiro/Strasbourg/England mis-filed); 133 offers merged into existing ids. `ebay_gb_retro.py`: 61 "inserted", 54 were item ids already in HEAD (removed), 6 kept (Jamaica 1998 "Earle #16" print dropped).
- Tickets 23 new / 5 dropped of 2164. GTIN 23039 of 36802. Colours 31 new, 0 errors. Price drops 989; Telegram posted 10.

## Daily pass (2026-11-25)

eBay rotation ES, US, IT, then GB (day-of-year 329 mod 3 = 2), all four 20 teams, no 429s (ES 340/412, IT 359/412, US 380/412 cycle 6, GB 40/50 cycle 13), run as one chained background script with a status file. Umbro MID 41001 not on the Rakuten FTP; the 5 BR feeds `gzip -t` OK. Pro:Direct skipped (Nov 15 files). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL).

- CSV feeds (all stores via the `mine_women.py` column table, plus Rakuten BR, Futbol Factory, Shop Real Betis): 3 new fichas verified by photo (`psg-third-202627` Jordan black, `flamengo-third-202627` red Betano, `estunis-home-202627` Kappa) + 8 offers. Dropped: FJH-only 26/27 fichas, Colo-Colo third (older one), Partizan 3XL-only, Korea prematch L-only, ForumSport Germany "2026 tercera" (lands on 25/26), ForumSport Barca home 46.61 (mixed-variant price). Swaps reverted with `/tmp/guard.py` logic (keep HEAD's block, append only offers of stores the block lacked).
- eBay current: 1 new (`besiktas-home-202526`), GB 2 new (`burnley-home-202526`, `brighton-home-202526`). Dropped: Fluminense $31.98 templates, Monterrey/Racing outliers, ASSE "2025-26" that is a 2023/24 Kelyps shirt, Brighton away "26/27" that is a 24/25 shirt, Leeds 19 GBP, Taremi/Ellborg prints.
- eBay retro: 21 new fichas after contact-sheet review (dropped mock collages, McBride name sets, Eto'o sleeveless, a Fenerbahce title on an Ajax-crest photo). `ebay_gb_retro.py`: 66 "inserted", 59 were item ids already on file, 2 kept.

## Daily pass (2026-11-26)

eBay rotation US, IT, ES, then GB (day-of-year 330 mod 3 = 0), all four 20 teams (GB 10: its cycle 13 closed at 50/50), no 429s (US 400/412 cycle 6, IT 379/412 and ES 360/412 cycle 3), ~2 h with IT/ES search timeouts. Rakuten BR 5 feeds `gzip -t` OK; Umbro from impact.com. Pro:Direct skipped (Nov 15 files). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (daily_refresh had no FAIL). `FORUMSPORT_jerseys.csv` regenerated by `product_type`.

- CSV feeds (22 stores + Rakuten BR + Futbol Factory + Shop Real Betis): 0 new fichas (FJH-only 26/27, Partizan 3XL-only, Korea prematch L-only, ShopTimao LS Jogador); the only 2 non-swap inserts (ForumSport Germany "2026 tercera", Barca home mixed-variant price) were dropped as in earlier passes. Women: 0 (the one new FJH Chelsea away women ficha was already retired 11-25).
- eBay current: 0 new fichas except `burnley-home-202526` (GB, Castore 96.com photo OK; the 11-25 ficha had been retired when its listing ended). Dropped: St. Pauli $28.98 template, Seattle "W Small", Costa Rica 32.25 template, NYRB "Donna", Iran Taremi print, Fluminense 31.98 templates, Monterrey/Racing outliers, Red Star third (type unverifiable), UAE away.
- eBay kids: 0 new (Seattle "away" photo is the Orca third, NYRB/LAFC seasons unverifiable).
- eBay retro: 6 new fichas after photo review (Deportivo third 24/25, Red Star home 24/25, Leganes away 24/25, Sampdoria away 24/25, Greece away 2014 and 2008; brands set by hand). Dropped: Fenerbahce 2020 (photo is an Ajax shirt), Algeria 21/22 (promo collage), Venezuela 2011 (local club). `ebay_gb_retro.py`: 61 "inserted", 59 were item ids already in HEAD (removed), 2 kept.
- NB: a blanket delete by eBay item id must be restricted to the offer's `store`: the item id is global across eBay/ES/IT/GB and a plain match deleted two existing eBay ES lines (restored). Don't `git add -N .` (marks untracked logs as intent-to-add).
- Tickets 4 new / 14 dropped of 2134. GTIN 23950 of 37708. Colours 2 new. Price drops 1701; Telegram posted 10.

## Daily pass (2026-11-27)

eBay rotation IT, ES, US, then GB (day-of-year 331 mod 3 = 1), all four 20 teams, no 429s (IT 399/412 and ES cycle 3, US 412/412 closing cycle 6, GB 20/50 cycle 14). Rakuten BR 5 feeds `gzip -t` OK (Loja PST needed a second try: the first download stalled at 256 KB); Umbro from impact.com. Pro:Direct skipped (Nov 15 files). Soicos skipped (no claude-in-chrome). **`SPORTISGOOD_ES` feed returns HTTP 404** (also on a re-download): the Nov 26 file is still used, so Sport is Good ES prices are a day stale until Awin serves it again. `FORUMSPORT_jerseys.csv` regenerated by `product_type` (4 oficiales/portero types).

- CSV feeds (22 stores + Rakuten BR + Futbol Factory + Shop Real Betis): 0 new fichas (FJH-only 26/27, Colo-Colo third older model, Partizan/Korea prematch single-size, ShopTimao LS Jogador). 15 offers inserted after the baseline guard; ForumSport Germany "2026 tercera" and Barca home mixed-variant price dropped as before. Women: 0 new (Chelsea away FJH re-created by the script and removed), 2 offers.
- eBay current: US `hearts-home-202627` (Hummel, official photo); IT 4 + ES 0 new offers (St. Pauli/Red Star/Copenhagen $31.97-34.19 "JERSEY/CAMISETA ... 26-27" templates dropped); GB 4 offers (Leicester away, Blackburn, Charlton, Birmingham). Dropped: Norwich LS, Peterborough/Leicester/Millwall templates, Hibernian "Multiple Sizes". Kids: IT 1, Wrexham home/third kids (Macron) new.
- eBay retro: 10 new fichas (Deportivo 03/04, Dynamo Kyiv 24/25 x2, Genoa 21/22, Hearts x4, Salzburg 07/08, Slavia 21/22; dropped Hull 14/15 "Meyler 7" and Hearts "Henderson 22" prints), ~60 offers merged. `ebay_gb_retro.py`: 67 "inserted", 59 were item ids already in HEAD (removed, no offers lost), 4 kept.
- Tickets 7 new / 25 dropped of 2116. GTIN 24909 of 38566. Colours 10 new. Price drops 1798; Telegram posted 10.

## Daily pass (2026-12-01)

eBay rotation ES, US, IT, then GB (day-of-year 335 mod 3 = 2), all four 20 teams, no 429s (ES 40/412 and IT 60/412 cycle 4, US 80/412 cycle 7, GB 40/51 cycle 15). Rakuten BR 5 feeds re-downloaded, `gzip -t` and `TRL|` OK (curl exits non-zero on FTP close even when the file is complete -- check the file, not the exit code). Umbro from impact.com. Futbol Factory / Shop Real Betis feeds were already in `/tmp/feeds` from download_feeds.py (converted `;` -> `,`). Pro:Direct skipped (Nov 15/29 files, >24 h). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (daily_refresh had no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated by `product_type` (4 oficiales/portero types, 1857 rows).

- **Sport is Good FR now ships 3 feed parts (80k football rows) and SIG ES has a new feed**: 92 fichas got first SIG ES/FR offers; every insert was cross-checked by the manufacturer code in the image URL against an offer already on the ficha (all FootStore mirrors matched). 0 new adult fichas (same FJH-only 26/27 / Partizan / ShopTimao LS / DeporteOutlet Castore set as 11-30). Dropped: Germany third "2026" (SIG ES, ForumSport -> lands on 25/26), ForumSport PSG GK third / PSG training / Barca home (variant unverifiable), FJH Brighton away. New SIG conflicts skipped: Red Star 25/26 home XXL-only, Metz third 25/26 S/M-only, Portugal 2025 home S-only, Liverpool "25" prematch (ForumSport photo is 2024), Fiorentina third "2026" (Kappa 382441W sits on the Joma 26/27 ficha -- pre-existing mismatch, not propagated).
- Women: 1 new (`tigresuanl-third-women`, adidas MX JJ2219, `Fashion:suitable_for` Female, official photo); FJH Chelsea away women dropped again; SIG FR Germany third "manches longues" dropped.
- eBay current: 0 new except GB `burnley-home-202526` (Castore 96.com; its old alias to the 23/24 retro removed from productAliases.ts). Dropped: $28.98 / 32 EUR "JERSEY/MAGLIA ... 26-27" templates, J.League/Liga Expansión listings at 150-300 USD/EUR, Tijuana "Custom Name", GB player prints / long sleeves / "(RED)" 248 GBP, Aberdeen 26/27 (replica photos), Villa GK 26/27 (season unverifiable).
- eBay retro: 11 new fichas after photo review (Preston 24/25 home, ADO Den Haag 17/18 x2, Hertha 01/02, VfR Aalen 19/20, JEF 2014 away, Dorados third 22/23, Leones Negros 19/20, Tampico 22/23, Rubin 21/22, Kaizer Chiefs 2021); 2 offers re-keyed onto existing ids (Dorados home 2022 -> 22/23, Bursaspor 2020; the Dorados 2019 and Tampico 2021 re-keys only replaced an existing eBay line and were reverted by the guard). Dropped: Anderlecht "Amir Murillo" print, Tampico "(Defective)" and the 2023 Keuka twin, Bari LS, Kaizer Chiefs "giovanile", ambiguous single-year Hannover/Dorados 2021, Bochum "1997/99". `ebay_gb_retro.py`: 66 inserted, **58 of the 61 left were the same eBay item id already on the ficha as an eBay ES/US line** (the item id is global; the dedupe must compare against EVERY eBay store, not only `eBay GB`, while deleting only the new eBay GB line) -> 3 genuinely new kept; Preston "Ladies UK 14" dropped. Also removed 3 stale `productAliases.ts` keys for retro ids re-created today (kaizerchiefs 2021 home, leonesnegros 19/20 home, preston 24/25 home): grep every new id as an alias key. SIG ES Liverpool women home (KB8260 vs the ficha's KB8256) dropped.
- Tickets 8 new / 12 dropped of 2029; 10 venue overrides added by hand (Gillette, Kybunpark, Ljudski vrt, ...). GTIN 30680 of 44376. Colours 6 new. Price drops 1577; Telegram posted 10.

## Daily pass (2026-12-02)

eBay rotation US, IT, ES, then FR, DE, GB (day-of-year 336 mod 3 = 0), all 20 teams, no 429s (US 100/412 cycle 7, IT 80/412 and ES 60/412 cycle 4, FR/DE 60/412 cycle 1, GB 51/51 closing cycle 15); a few DNS timeouts in US/ES. Rakuten BR 5 feeds re-downloaded (Cruzeiro needed a second try, first stalled at 315 KB). **Pro:Direct ES CSV was fresh (05:16 today) and was mined**; Pro:Direct UK skipped (Nov 29). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (daily_refresh had no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated (4 types, 1822 rows). Shop Real Betis has an empty `size` column, so pick.py gives 0 there; its in-stock 25/26-26/27 jerseys are all on file already (only the 26/27 women's home is missing).

- CSV feeds: 2 new fichas, photo-checked: `alaves-away-202627` (Macron black/pink; Alavés moved from Puma to Macron, the "2026" ficha on file is the Puma 25/26 white away) and `como-third-202627` (adidas KA6278 anthracite). Inserts went through a baseline guard (keep HEAD's block, add only offers for stores the block lacked) and a manufacturer-code check against the ficha; 44 kept. Dropped as in earlier passes: Germany third "2026", ForumSport Barça home / PSG GK third / PSG training, FJH Brighton away; plus training colourways whose code differs from the ficha (Germany kb4439, Marseille 786414, Bayern kf1041, Lens km1927, Dortmund 786610, Arsenal "calentamiento"), PlanetFoot training without codes, Pro:Direct PSG "Pre-Match Third" / "Strike Third". Gladbach home/away 25/26, Lyon third 25/26 and Nice home 26/27 photo-matched.
- Women: 1 new (`croacia-home-women`, adidas KF4672); Chelsea away FJH and Germany prematch (XL only) removed; Barça training (hj6998 vs hm3412), Germany third (ks5262 vs ks5251), Liverpool home SIG ES dropped by code.
- eBay current: DE 2 new (`ssvjahnregensburg-away-202627` Hummel, `nurnberg-home-202526`) + 2 kids (Jahn Regensburg home/away). Removed after review: Nürnberg GK "25/26" (photo shows the NÜRNBERGER sponsor, the 25/26 shirts carry toolcraft), Arminia "home" 25/26 (red shirt, type unverifiable), Nürnberg "Ausweich 2026/27" (hanger photo). GB current offers photo-checked against the store photo: Celtic away 26/27 dropped (no green/black stripes). The Spurs third 25/26 GB listing is also on `tottenham-retro-202425-third-mens` (already there before today). Removed the stale `nurnberg-home-202526` alias. Dropped: J.League / Expansión at 165-280 EUR, 32 EUR "JERSEY/MAGLIA ... 26-27" templates, Tijuana "personalizzata", Sporting KC away $135.99, GB Coventry "Championship winning", Spurs GK "Read Description", Wrexham "Welcome to Wrexham".
- eBay retro: 34 new fichas of 67 after photo review (Nürnberg x8, Hartlepool x3, Numancia x3, ASSE x4, Sporting KC x3, Schalke x2, ...). Dropped: player prints (Okotie, Wollscheid, Morávek, Baba, Embolo, Terodde, Falletti, Pirlo/Baggio), long sleeves (Bari, Perugia, Bochum, Schalke PI), signed/"Special", defective, templates, odd-format seasons (2018/20, 1997/99, 2013/15) and ids that are alias keys. 19 offers merged into existing retro fichas after removing prints/kids. `ebay_gb_retro.py`: 125 inserted, 80 were item ids already on the ficha (other eBay store) -> removed, 13 more dropped (ladies, kids, long sleeve, metal sign, special editions), 28 kept.
- Tickets 6 new / 21 dropped of 2014. GTIN 30514 of 44515. Colours 193 new. Price drops 1473; Telegram posted 10.
- Shop Real Betis via `pick_no_size.py` on rows with stock > 0: its 3 offers are already on file at the same price; the 26/27 women's home has only a blank white placeholder image in the feed, so it was not created. ProSoccer is footwear only.
- Pro:Direct ES: refresh_offers skipped it (live 429) and the guard reverts replaces, so its offers were refreshed separately from the fresh CSV, only where the URL is identical: 131 of 181 updated (18 price changes).
- NB: `npx tsc --noEmit` now needs `NODE_OPTIONS=--max-old-space-size=8192` (default heap OOMs).

## Daily pass (2026-12-03)

eBay rotation IT, ES, US, then FR, DE, GB (day-of-year 337 mod 3 = 1), all 20 teams, no 429s (IT 100/412, ES 80/412 cycle 4, US cycle 7, FR/DE 80/412 cycle 1, GB 20/51 cycle 16). Rakuten BR 5 feeds re-downloaded, `gzip -t` + `TRL|` OK. Pro:Direct skipped (ES CSV 26 h old, UK Nov 29). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated (4 types, 1945 rows).

- CSV feeds: 0 new fichas (same FJH-only / Partizan 3XL / Korea prematch / DeporteOutlet Castore / ShopTimao LS set). Yesterday's FJH nickname commit made FJH match new fichas: kept Uruguay home/away, Chelsea third, Dortmund away, Barça third 26/27 after photo check; **dropped the 3 FJH Las Palmas 26/27 (hanger photos with other sponsors, not the real kit)** and "Blaugrana Fourth" (filed as away). 6 FR inserts kept by manufacturer code (Arsenal/Bayern/Paris FC training, Germany Tiro, Metz home/away); training colourways with other codes, PlanetFoot trainings, ForumSport Barça/PSG, Germany third "2026" dropped as before. Ajax FR training (jp1754) sat on the jacket ficha (jm7356) -> dropped.
- Women: 0 new (FJH Chelsea away / Barça GK women dropped), Bayern women's-team third JZ3073 inserts kept, Liverpool KB8260 and Barça training hj6998 dropped by code. NB: apply_women was run twice by mistake; harmless because the HEAD guard reverts every replace.
- eBay current: 0 new fichas. Dropped: J.League / Expansión 190-280 EUR, 32 EUR templates, Tijuana personalizada, San Jose / Sporting KC 26/27 at 136-153, Orlando Pirates / AEK / Curacao templates, Ipswich LS + "Umbrian" spam, GB Watford/Leicester/Peterborough/Millwall templates, Norwich LS, Hibernian "Multiple Sizes".
- eBay retro: 12 new fichas after photo review (Atl. Nacional 2024, Cuba 2019 away, Grulla Morioka 2024 away, Hashtag United 22/23 away, Venezia 16/17, ADO 20/21 x2, Dinamo Zagreb 24/25 away, Kaizer Chiefs 13/14, Kashima 2022, Numancia 16/17 away, Reggina 02/03). Dropped: 3 ids that are alias keys (Pumas 17/18 away, SKC 2022, Venezia 21/22), Bari 24/25 renders, a "Numancia 20/21" photo that is a QPR shirt, Al Hilal **United** (UAE) filed as Al Hilal, Palermo "VAZQUEZ 12 Ans", odd-format seasons. 36 new eBay lines removed because the same /itm/ID was already on file. `ebay_gb_retro.py`: 103 inserted, 83 item ids already on file, 6 kept.

## Daily pass (2026-12-04)

eBay rotation ES, US, IT, then FR, DE, GB (day-of-year 338 mod 3 = 2), all 20 teams, no 429s (ES 100/412, IT 120/412 cycle 4, US 140/412 cycle 7, FR/DE 100/412 cycle 1, GB 40/51 cycle 16). Rakuten BR 5 feeds `gzip -t` + `TRL|` OK. Pro:Direct skipped (ES Dec 2, UK Nov 29). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL/WARNING for them); the morning `futbolemotion_feed` download FAILed, so FE jersey mining was skipped by daily_refresh. `FORUMSPORT_jerseys.csv` regenerated (4 types, 1941 rows).

- **Subside Sports, first nightly pass**: 9 new fichas photo-checked (Slovakia home/away 2026, Iraq away 2026, UAE away 2026, Brentford third 25/26, St. Pauli away 25/26, Sport Recife away 25/26 Umbro, Fluminense away 2025, Man Utd GK third 25/26). 67 of the 78 "conflicts" are national-team "2026-2027" titles already on file. Dropped: Parma "Third" whose image file says `4th`, Crystal Palace (Subside labels "Eagle Wings" as away; it is the third), Spain "2 Sterne", Tunisia Kombat Pro (season vs the 25/26 ficha unverifiable), Hoffenheim home 25/26 (navy, unverifiable). Subside picks have shipping 0 from the feed: set 10.0 before gen/refresh. The image host 301-redirects (`curl -L`).
- CSV feeds otherwise: 0 new fichas; 1 insert kept (AdidasCL Greece home KF3542). FJH Atalanta 26/27 dropped: Atalanta crest with Napoli's "Lete" sponsor (fake). Rest = the usual drop set.
- Women: 0 (FJH Chelsea away / Barça GK women, Barça training hj6998, Liverpool KB8260 dropped).
- eBay current: GB `burnley-home-202526` again (stale alias to the 23/24 retro removed). **eBay guard now keeps same-/itm/-id replacements (real price refreshes, incl. kids) and reverts only listing swaps** (`/tmp/fc4/ebguard.py` logic); 17 eBay prices refreshed. Dropped: Basel ES 170 EUR + 29.5 shipping XL-only, 1860 Munich 219-249 USD, J.League DE 217-228 EUR, $28.98 templates, LS / prints / "Donna" / "style Puma", Leeds GK "26-27" (season unverifiable).
- eBay retro: 6 new fichas, 9 offers merged. Most candidates were alias keys or bare-year twins. `ebay_gb_retro.py`: 101 "inserted", 83 item ids already on file, 5 kept; 3 more were bare-year-twin copies of lines already on the two-year ficha (Barça 2006, Newcastle 2023 third, Arsenal 2023 away), removed.
- Tickets 14 new / 7 dropped of 2015 (67 venues still unresolved). GTIN 29851 of 43962. Colours 13 new. Price drops 1120; Telegram posted 10.

## Daily pass (2026-12-05)

eBay rotation US, IT, ES, then FR, DE, GB (day-of-year 339 mod 3 = 0), all 20 teams, no 429s (US 160/412 cycle 7, IT 140/412 and ES 120/412 cycle 4, FR/DE 120/412 cycle 1, GB 51/51 closing cycle 16). Rakuten BR 5 feeds re-downloaded (Santos and Inter stalled once, retried with `--max-time 280`), `gzip -t` + `TRL|` OK. Pro:Direct skipped (ES Dec 2, UK Nov 29). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated (4 types, 1944 rows). Venue resolver hit a 400 s timeout with no change; checked afterwards: only 3 of 219 venues unresolved (TBA, "Olympia", Ashton Gate -> override Bristol added).

- CSV feeds: 3 new fichas photo-checked: `iraq-home-2026` (Subside, Jako), `lyon-prematch-202627` (PlanetFoot KG4531 blue/red; the 25/26 on file is black), `japon-prematch-2026` (AdidasCL JZ9706 "Prepartido Local", BLUE -- `japon-prematch-202627` is a different black/white Originals shirt). Subside "2026-2027" national rows Spain/Peru/Poland/Greece + LA Galaxy 25/26 added by hand as offers (title rewritten to 2026; Poland/Greece already had the Subside *authentic* line, so the guard would have dropped them). France away "2026-2027" (mint) skipped vs the ivory 2025 ficha. Crystal Palace Subside dropped (Eagle Wings row's image file says ASS). Kept inserts by code: AdidasCO Germany/Roma third/Saudi/Mexico/Jamaica/Ajax away, Subside Arsenal/Bayern/Roma/PSG third, PlanetFoot Lyon away/City third/Leipzig away. Dropped: AdidasCO Scotland KE4085 (ficha KE4084), SIG ES Juventus home-GK line on the away-GK ficha, Canterbury Ireland (rugby), Spezia third 26/27 S-only, U. de Chile third 23,990 CLP (older), plus the usual set.
- Women: 0 (FJH Chelsea away / Barça GK, Barça training hj6998, Liverpool KB8260).
- eBay current: US `elsalvador-prematch-2026` (Umbro) and `eslovenia-home-2026` (Nike IO4470; its stale alias to the 20/21 retro removed); kids `elsalvador-home-kids` (season set to 2025/26 like the adult ficha). Dropped: $28.98/32.39 JERSEY templates, Bolivia/Czech prematch on the same cardboard backdrop, brandless Honduras, Pumas away 212 EUR, San Jose 26/27, Celtic 24.83 GBP pair, Coventry winners/print, LS, "Read Description".
- eBay retro: 35 new fichas after photo review (`nashvillesc-retro-2021-home` merged into `-202021-home` afterwards: Nashville's first home kit was worn 2020-21). **Most new retro ids were keys in `productAliases.ts` from `seo_redirects.py` retirements** ("agotadas 14+ días"); `resolveProductId` applies the alias first, so a re-created ficha stays unreachable until its alias is removed -- removed 21 such aliases. Where the alias target is a bare-year twin of the same season (Guatemala away 21/22 -> 2021, Minnesota home 18/19 -> 2019, Pumas third 2024 -> 24/25); all 22 removed keys were verified to sit under `seo_redirects.py` retirement headers the offer was merged there instead. `retro_offer_merge` re-added 60 lines whose /itm/ id was already on the ficha under another eBay store -> removed. `retro_prep.py` misses "manica lunga" (singular) and "AliExpress".
- `ebay_gb_retro.py`: 107 inserted, 88 item ids already on the ficha, 10 dropped (ladies, LS, youth, metal sign, special edition, Basel 19/20 "Macron"), 9 kept.
- Tickets 6 new / 14 dropped of 2007. GTIN 29494 of 43628. Colours 19 new. Price drops 1133; Telegram posted 10.

## Daily pass (2026-12-06)

eBay rotation IT, ES, US, then FR, DE, GB (day-of-year 340 mod 3 = 1), all 20 teams, no 429s (IT 160/412, ES 140/412 cycle 4, US 180/412 cycle 7, FR/DE 140/412 cycle 1, GB 20/51 cycle 17). Rakuten BR 5 feeds re-downloaded, `gzip -t` + `TRL|` OK. Pro:Direct skipped (ES Dec 2, UK Nov 29; the live refresh also got 429). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated (4 types, 1832 rows). Venue resolver timed out on a second run; only 2 venues in tickets.ts lack a city (TBA, "Olympia").

- CSV feeds: 0 new fichas (same FJH-only 26/27 / Partizan 3XL / Korea prematch / DeporteOutlet Castore / ShopTimao LS / Canterbury Ireland set). 3 inserts kept by code: SIG ES Clermont third (322e81w), AdidasCO Japan home 26/27 (KD3345), ForumSport Milan away 26/27 (kept on title: ForumSport image names carry no code). Umbro UK "2025" Athletico away and Santos home added by hand to the 25/26 fichas (photo / SantosStore title match). **Subside's Crystal Palace "Authentic Home" row has image file `CrystalPalace3rdSS2627`** and the away row is Eagle Wings -> whole team dropped again. Dropped as before: AdidasCL/CO Scotland KE4085, OM training 786414, Ajax FR training on the jacket ficha, PlanetFoot trainings, ForumSport Barça/PSG, Germany third "2026", FJH Las Palmas/Brighton/Atalanta/Blaugrana Fourth, Jamaica "Marley 10", Sport Recife "Away 2026".
- Women: 0 (FJH Chelsea away / Barça GK women re-created and removed; AdidasPT Spain "WC26 Winner" tee LX5549, Barça training hj6998, Liverpool KB8260 dropped).
- eBay current: 0 new fichas (kids: `uruguay-home-kids` / `uruguay-away-kids` new, Nike official photos; Cape Verde kids kit set dropped). Brazil GK IB5267 green (ficha is the teal Jordan one) and England away kids (design differs) removed after photo check. Dropped: clubs filed under countries (Blooming/Bolivia, Comunicaciones/Guatemala, Olimpia/Paraguay, Buriram/Thailand, River/Argentina, Real Madrid/Spain, Flamengo/Brazil, Jordan-brand PSG/Jordan), Thailand polos, Vietnam press photo, Uzbekistan / Honduras (season unverifiable), $28.98 / 32.66 EUR templates, prints (Messi, Mbappe, Kane, Ronaldo, Valverde), LS, 1860 Munich 203-231 EUR, Curaçao away 209.99, GB Watford away (type unverifiable), Millwall GK render, Leicester away LS. A Kelme Curaçao 2024-26 line landed on the adidas 2026 ficha -> removed.
- eBay retro: 15 new fichas after photo review (France 15/16 away, Italy 19/20 third, England 18/19 away, Uruguay 2021 x2 / 2022, 1860 07/08, Heidenheim 20/21 away, Verona 22/23, Parma x3, Venezia 20/21, Northern Cyprus 2022, Zambia 18/19); alias-key ids skipped. Dropped: prints, adidas reissues / Score Draw, long sleeves (Cagliari, Parma 06/07 -- caught only on photo), prototypes, "NO ORIGINAL", odd-format seasons. `ebay_gb_retro.py`: 108 inserted, 90 item ids already on file, 9 dropped (ladies, youth, LS, metal sign, "Then Now Again", Basel "Macron"), 5 kept.
- Tickets 4 new / 44 dropped of 1967. GTIN 29724 of 43875. Colours 13 new. Price drops 895; Telegram posted 10.

## Daily pass (2026-12-07)

eBay rotation ES, US, IT, then FR, DE, GB (day-of-year 341 mod 3 = 2), all 20 teams, no 429s (ES 160/412 and IT 180/412 cycle 4, US 200/412 cycle 7, FR/DE 160/412 cycle 1, GB 40/51 cycle 17). Rakuten BR 5 feeds re-downloaded, `gzip -t` + `TRL|` OK. Pro:Direct skipped (ES Dec 2, UK Nov 29). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL/WARNING for them). **Sport is Good FR**: the morning download FAILed (1.53M lines vs 2.35M); a retry timed out at Awin, so yesterday's file stays and SIG FR offers were neither refreshed nor mined. `FORUMSPORT_jerseys.csv` regenerated (4 types, 1852 rows). Tickets: the first `refresh_tickets.py` run lost **all 1,607 Gigsberg offers** because the Gigsberg feed fetch timed out ("could not fetch ... skipped" writes tickets.ts without them); the re-run after `resolve_venue_cities.py` fetched it again (1,590). Always check the Gigsberg line before committing tickets.ts.

- CSV feeds: 0 new fichas (same FJH-only 26/27 / Partizan / Korea prematch / DeporteOutlet Castore / ShopTimao LS set). 14 offers added, all matched by manufacturer code to an offer already on the ficha: KB6339 Real Madrid training (AdidasCL, PlanetFoot), JV9013 Liverpool prematch (BSTN UK), KD5113 Germany away GK (BSTN UK), **KS5261 Germany third** (BSTN IT/UK, PlanetFoot -- `alemania-third-202526` already holds KS5261 from 6 stores, so the code match settles it despite the season label), JL7937 Benfica prematch, JN7456 Juve training, IO0596 Atlético prematch, 786639-22 Milan training, JP4049 Real Madrid training brown, and Subside "France Away 2026-2027" on `fra-away-2026` (Nike IB5367-394, mint -- that ficha now exists, so the class-(1) rewrite to 2026 applies). Dropped as before: AdidasCL/CO Scotland KE4085, Jamaica Marley 10, calentamiento / Tiro colourways with other codes, PlanetFoot trainings, ForumSport Barça/PSG, Subside Crystal Palace / Tunisia / Hoffenheim / Parma 4th.
- Women: 0 new. Arsenal third women 25/26 (AdidasCO JI9545, feed category `Camisetas de equipos/Mujer`) kept; FJH Chelsea away / Barça GK women, AdidasPT Spain tee, Barça training hj6998, Liverpool KB8260 dropped.
- eBay current: new `bolivia-away-2026` (ES, Marathon), `brentford-home-202627` / `brentford-away-202627` (US, Joma; stale alias keys to the 25/26 home / 22/23 retro removed), GB `everton-goalkeeper-202627`, `leeds-goalkeeper-202627`, `leeds-training-202627` (gen_new_teams labelled "Tiro 26" as season 2026; fixed to 2026/27). Kids: `elsalvador-home-kids`, `guatemala-home-kids` (season 2025/26). Ipswich 25/26 home/away/third from eBay DE at 29 EUR kept (real Umbro with tags, the fichas have no store offer to compare with). Dropped: Blooming / Buriram filed as countries, 32.39 EUR / $28.98 templates, Honduras replicas, Boca GK $185 / River prematch $149 (outliers), prints (Kane, Estêvão, Nico Paz, Modric, Murillo, Palmer kids sets), PSG GK player issue, Man City "Blue Pre-Match" (ficha is the black one), Minnesota third FR 132 EUR, Bournemouth GK LS. England away kids: the eBay IT red shirt differs from the store photos and the old eBay US line was the blue 2020 away -> both removed.
- eBay retro: 20 new fichas after photo review (Arsenal 10/11 away, Chelsea 15/16 third, Colombia 2024 away, Man Utd 13/14 away + 14/15 third, Germany 2006 away, Uruguay 14/15, 1860 99/00 away, Parma 14/15 home + 17/18 home/third, Angers 20/21 away, Burnley 24/25 away, Ipswich 24/25 away, Stoke 11/12 away); ~30 offers merged. Alias-key ids skipped. `chequia-retro-202324-home` was created and then removed (likely the Euro 2024 shirt of the existing `chequia-retro-202425-home`). `ebay_gb_retro.py`: 114 inserted, 7 kept after dropping item ids already on file, ladies, LS, youth, metal sign, "Then Now Again", a "CAZ" print and Basel "Macron".
- Second photo pass, each new eBay line next to the ficha's store photo: removed eBay IT Italy away (pattern/trim differ), GB Chelsea home 26/27 (big lion graphic), US Bayern home kids (looks like 23/24), US Real Madrid third kids (screenshot of a replica site), and the new `astonvilla-goalkeeper-202627` ("Visit Rwanda" front sponsor could not be checked against the other Villa 26/27 fichas). 2 of the first 2 lines checked against the ficha were wrong, so do this comparison for every kept eBay line, not only for new fichas.
- **Guard lesson**: `refresh.py` / `retro_offer_merge.py` / `ebay_gb_retro.py` replace an eBay line with ANOTHER marketplace's copy of the same /itm/ id (eBay ES -> eBay / eBay IT / eBay GB): 25 such swaps slipped into the first commit and 94 more came from `ebay_gb_retro.py`. A same-id replacement is only a price refresh when the store label is also the same; all 119 were restored to the original line.
- Tickets 9 new / 29 dropped of 1947. GTIN 29869 of 44051. Colours 16 new. Price drops 1454; Telegram posted 10.

## Daily pass (2026-12-09)

Second run of the day (the morning catch-up only committed price files). eBay rotation IT, ES, US, then FR, DE, GB (day-of-year 343 mod 3 = 1), all 20 teams, no 429s (IT 200/412 and ES 180/412 cycle 4, US 220/412 cycle 7, FR/DE 180/412 cycle 1, GB cycle 17 closed 51/51). Rakuten BR 5 feeds re-downloaded, `gzip -t` + `TRL|` OK. Pro:Direct skipped (ES Dec 2, UK Nov 29). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL/WARNING in daily_refresh). `FORUMSPORT_jerseys.csv` regenerated (4 types, 1930 rows). Tickets 9 new / 24 dropped of 1932, Gigsberg 1570 fetched on both runs.

- CSV feeds (16 Awin jersey stores + DeporteOutlet, Reebok DE/UK, Umbro UK, Subside, Rakuten BR, Futbol Factory, Shop Real Betis): 3 new fichas, photo-checked: `genoa-third-202627` (Kappa 33263SW hoops; the 26/27 home is the halves, so "Third" is right; FootStore FR + SIG FR), `speziacalcio-third-202627` (Kappa 37257GW red, FootStore ES, S only; the `-2026` ficha is the yellow 382258W), `monterrey-third-202627` (FJH flat-lay, same photo family as the `-women` ficha kept 11-12). Liverpool Tiro 26 KB5807 added from FootStore FR / SIG FR to `liverpool-training-202627` by code (refresh.py skips it: "Tiro 26" parses as 2026). Every other insert dropped as before (FJH Atalanta/Las Palmas/Brighton/Blaugrana Fourth, FJH Frankfurt third = AI model render, FJH Chelsea prematch = other design, Ajax jacket ficha, OM 786414, Germany third "2026", Scotland KE4085, Marley 10, PlanetFoot trainings, ForumSport Barça/PSG, Sport Recife "Away 2026", Subside Crystal Palace/Tunisia/Hoffenheim/Parma). **Insert-only wrapper**: refresh.py was run per store and every `Replaced` reverted (block restored, only offers of stores the block lacked kept) -- the daily_refresh already refreshed existing offers by URL.
- Women: 6 new fichas after photo check against the men's 26/27 photo: `bayern-away-women` (FootStore JZ3106 cropped cut + AdidasCO JZ3077 + FJH), `roma-away-women` (KB8709), `liverpool-away-women` (AdidasCO KB8298 + FJH), `clubamerica-home-women` / `-away-women` (AdidasMX KB9032/KB9025), `mancity-home-202627-women` (FJH; renamed from `mancity-home-women`, which `seo_redirects.py` retired TODAY as an alias key -- always check new ids against `productAliases.ts`). **adidas "Women Team" JZ3072 (Bayern) is the FC Bayern Frauen kit (Allianz sponsor, unisex)** = the documented women's-team class -> `_JZ3072_` excluded. FJH Chelsea away / Barça GK women excluded by URL slug (third removal). Spain "WC26 Winner" tee, Barça training hj6998, Liverpool KB8260 dropped again.
- eBay current: new `tailandia-training-2026` (ES, Warrix/Chang), `crystalpalace-third-202627` (US, "Eagle Wings" lightning stripes, matches the standing note), `celtavigo-third-202526` (US, pink Hummel), `everton-goalkeeper-202627` (US, yellow Castore away GK; the 12-07 one had been retired), GB `portsmouth-away-202627`; kids `newcastle-home-202526-kids`, `tottenham-away-202526-kids` (`tottenham-away-kids` is an alias key to the adult ficha). Offers: PSG away stadium II1924 on the 26/27 ficha, Brazil prematch 26/27, Canada NOCTA prematch, Palace "Eagle Black" away, Spurs/Newcastle/Betis 25/26, Juve/Chelsea/Liverpool/Man Utd GK (IT), Colombia/Chelsea kids. **Read the FULL eBay titles, not the 40-char sheet label**: 5 IT lines that passed the photo check were Vini Jr / Nico Paz prints, a "donna" and a "GIOVENTÙ" -- removed and excluded. Dropped: the $32.28 "JERSEY ... Hombre" template seller (Indonesia, Cabo Verde, France, Newcastle/Sunderland "Mens 26"), clubs under countries (Chonburi/Buriram/Thailand, River/Argentina, Real Madrid/Spain, Flamengo/Brazil, Jordan-brand Brazil, Maribor/Slovenia), Thailand polo, Vietnam press photo, prints (Lamine, Mac Allister, Evanilson, Grob, Mitoma, Thiago, Donnarumma, Gibbs-White, Ronaldo, Larin), Boca/River training-prematch $145-165 outliers, Spain "2 Estrellas", Portugal 2025 away kids (2026 design on the ficha), FR Canada 26.70 / GB Celtic away 24.83 / Wrexham third 20.43 (under half the store price), Coventry "Championship Win" edition, Rangers kids on the adult ficha.
- eBay retro: 30 new fichas (IT 4, ES 7, US 17, FR 1, DE 1; after a second pass removed PSG 06/07 away = seller ad collage, France 04-06 away = 322 EUR outlier, and merged three notation twins: Arsenal 2008-10 -> `-200809-home`, Bayern 1999-01 -> `-1999-home`, Guatemala 2021 -> `-202122-home` -- run the twin scan for EVERY marketplace, not only the one where you noticed it) + ~37 offers on existing retro fichas, all photo-checked. A title regex pre-filter (prints `#N`/player names, LS, youth/women, reissue/Score Draw, signed, metal sign...) removed ~240 picks before review. Twins remapped instead of creating near-duplicates (England 2010/2016/2020, Argentina 2022, Brazil 2012/13, England 2007 home). Dropped on photo: a 78.60 EUR "retro" seller with identical concrete backgrounds (Chelsea 95-97 / 97-99 / 99-01, likely reproductions), Liverpool 96-97 "retro", Man Utd 09/10 "AIG" (AIG started 10/11), type mismatches (Netherlands 18/19 "home" light blue, Juve 19/20, Real Madrid 22/23 light blue, Leeds 21/22, Forest 23/24, River 24/25, Schalke 18/19 third), Chicago Bulls / France basketball under `jordania`, 299.95 Finland/Croatia.
- `ebay_gb_retro.py`: reported "insertadas 128" for a tanda of 23 -- **96 of the 128 lines were /itm/ ids already on file** under another marketplace (incl. copies onto fichas created earlier in this same pass) -> removed; 17 more dropped (ladies, LS, youth, CAZ print, Then Now Again, metal sign, Score Draw, player issue, FA Cup edition, Basel Macron) and excluded; 11 kept.
- **eBay price refresh for picks already on file**: the /itm/-on-file filter also hides same-store picks, so their prices never refreshed; 276 such picks today, 140 lines patched in place (price/shipping only, same store label). Also removed a back-only "FIRMINO 11" eBay IT line on `liverpool-retro-201617-home` and a second eBay IT line forced onto `psg-away-202627` (it already had one).
- GTIN 28367 of 42527 (the drop vs 12-07 is only URLs no longer in the catalog). Colours 42 new. Price drops 1215; Telegram posted 10.

## Daily pass (2026-12-10)

eBay rotation ES, US, IT, then FR, DE, GB (day-of-year 344 mod 3 = 2). **The Browse API quota was already spent when the run started (08:07 CET)** -- yesterday's second run (~15:00-17:00 CET) had used it. ES got 8/20 teams before the 429s (188/412, cycle 4); US/IT/FR/DE/GB 0 (GB rolled over to cycle 18 with 0 done). What the `rate_limit/` endpoint said, in order: 08:16 CET `count 5130/5000, reset 2026-12-10T08:00Z`; 09:02 `count 5180/5000, reset 2026-12-11T08:00Z` (search still 429); 09:12 `count 1/5000, remaining 4999` -- **but a chain started right then still got 429 on every search (US 0/20, IT 0/20)**, so it was stopped by PID. The endpoint's `remaining` is not proof that search will work right after the reset; do not chase the reset within the run, and avoid a second same-day eBay run (it starves the next morning). `ebay_gb_retro.py` printed "sin revisar: 0" (no unreviewed single-store retro fichas left, not a quota cut) and still reported "insertadas 100": it replayed its cached pick list and rewrote 91 existing lines -- reverted entirely (same class as the 10-05 note). Rakuten BR 5 feeds re-downloaded, `gzip -t` + `TRL|` OK. Pro:Direct skipped (ES Dec 2, UK Nov 29). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL/WARNING in daily_refresh). `FORUMSPORT_jerseys.csv` regenerated (4 types, 1929 rows). Tickets 5 new / 14 dropped of 1923, Gigsberg 1559.

- CSV feeds (16 Awin jersey stores + DeporteOutlet, Reebok DE/UK, Umbro UK, Subside, Rakuten BR, Futbol Factory, Shop Real Betis): 0 new fichas, 0 offers. Insert-only wrapper again: the 31 inserts were all the known drop set (FJH Atalanta/Las Palmas x3/Brighton/Blaugrana Fourth/Frankfurt third/Chelsea prematch, Ajax jacket ficha, OM 786414, Germany third "2026", Scotland KE4085, Marley 10, PlanetFoot trainings, ForumSport Barça/PSG, DeporteOutlet Spain GK IP9335 (differs from the ficha's KB8371), Sport Recife "Away 2026", Subside Crystal Palace). Conflicts: every Subside national "2026-2027" row already sits on the 2026 ficha; Red Star 25/26 (Macron 400091510001, XXL/3XL only) has no 25/26 ficha -- the 26/27 ficha holds 600175620001, a different shirt; InterStore Inter home "26" photo URL returns an error page (not added). NB: comparing the first 80 chars of a `cread.php` URL only compares the merchant prefix -- not evidence of the same product.
- Women: 6 new fichas from the season conflicts that had been repeating every night, photo-checked against the men's ficha front store photo (England IB5290-100, OM 784263-02 included): `barcelona-home-202627-women` (Nike II2724-684, FootStore ES/FR + ForumSport + FJH), `arsenal-third-202627-women` (KB9959, FootStore ES/FR + SIG ES/FR), `intermiami-away-202627-women` (JL8484, 4 stores; AdidasMX "Messi" print left out), `marseille-away-202627-women` (Puma 784266-02, 4 stores), `inglaterra-home-2026-women` (Nike IB5242-100), `nigeria-home-2026-women` (IB4559-302). Not created: Chelsea prematch women 26/27 (IQ8417, blue/white "Constant Contact" = Chelsea Women design, the men's ficha is the grey BingX one), France 26/27 women (Erreà = not football), OL Lyonnes (XS only). The 3 plain inserts were the known drops (Spain WC26 tee, Barça hj6998, Liverpool KB8260).
- eBay ES current: 3 offers kept after photo check (Real Madrid home 25/26 JV5918, Bayern home 25/26, Man Utd third 25/26 KD4225); Man Utd away JN2813 (checkered, ficha is white) and Liverpool home 26/27 KG2890 (diamond pattern, no sponsor) removed. Dropped by title: $32 "JERSEY ... Hombre" Boca template x3, Boca prematch 165 EUR, Modric / Vini Jr / Lamine prints, long sleeves, Barça x Kobe player version. Kids: all 4 candidates already carry an eBay ES line. Retro: 126 fresh after /itm/ dedupe -> 88 dropped by the title pre-filter (65 prints), 31 merges all onto fichas already carrying eBay ES (insert-only kept none), the one new ficha (Netherlands 18/19 "home", 893881-483) is the light-blue away again -> blocklisted. 91 same-store eBay ES lines got today's price/shipping.
- GTIN 28373 of 42531. Colours 6 new. Price drops 1269; Telegram posted 10.

## Daily pass (2026-12-11)

eBay rotation US, IT, ES, then FR, DE, GB (day-of-year 345 mod 3 = 0): all six did 20 teams, no 429s (US 240/412 cycle 7, IT 220 and ES 208 cycle 4, FR/DE 200 cycle 1, GB 20/51 cycle 18). The quota read 2090 left at 07:54 UTC (reset 08:00) and the chain ran ~1 h 53 min, just under the 2 h background cap -- ES alone took 31 min. Rakuten BR 5 feeds `gzip -t` OK (identical sizes to 12-10). **Pro:Direct ES/UK CSVs became fresh mid-run (10:54/10:57, rebuilt by the concurrent football-kits fix `1430ca2`) and were mined**: 16 offers inserted on fichas that lacked the store, photo-checked (Real Madrid / Liverpool home, Lazio away, Porto/Benfica/Lens/Valencia/PSV/Czechia home, Monaco/Spurs/City/Palermo third, Barça Kobe away, PSV/Dortmund away); dropped PSG "Strike Third" x2, Lazio third (teal vs navy ficha), Valencia away (teal vs navy), Egypt home (other pattern), Man Utd Originals GK (other green), "Atalanta third" row with a Napoli/Lete photo. Conflicts: NY Red Bulls / LAFC "2026" already carry Pro:Direct Soccer on the 26/27 fichas; 25/26 older stock (Leverkusen third, Kallithea, Dynamo Kyiv) not created. Soicos skipped (no claude-in-chrome). **SPORTISGOOD_FR failed the 06:07 download and a first retry (connection reset); the second retry landed at 10:54** -> `refresh_offers --only SportIsGoodFR` (17 price, 6 sold out), SIG FR re-mined, `refresh_gear.py` + `check_gear_ids.py` re-run. Boots not re-run (no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated (4 oficiales/portero types, 1856 rows). Tickets 11 new / 37 dropped, 1894 events.

- CSV feeds: 0 new fichas, 5 offers by manufacturer code (FootStore ES Genoa third 33263SW, FootStore FR Dortmund training 786500-07, SIG ES Boca home authentic KB4376, DeporteOutlet Werder away 231017-9540, SIG FR Man Utd home KA6871). Everything else was the known drop set. Left out: SIG ES Juventus "Portero Local" KB8818 -- `juventus-goalkeeper-away-202627` already mixes the orange home GK (KB8818) with the green away GK (KB8827), and the separate `-home-` id is an alias to `juv-goalkeeper-third-202526`. That ficha needs splitting by hand; adding more offers would only spread the mix. PlanetFoot "Dortmund training" row carries a Jamaica Marley image (feed bug).
- **FootStore/SIG ES "Camiseta corta" = SHORTS.** Five offers were sitting on jersey fichas (Paris FC home 25/26 x2 JD7410 and 26/27 x2 KF6888, Juventus home 26/27 KC2288). Removed and blocklisted by code. "Camiseta corta local mujer España" is a real crop jersey, kept.
- Women: 4 new 26/27 fichas from the nightly conflicts, code-matched to the men's ficha photo (FootStore ES+FR): `barcelona-away-202627-women` (II1523-505), `liverpool-third-202627-women` (KB8287), `parisfc-home-202627-women` (KM1789), `intermiami-third-202627-women` (KE6330; FootStore says "Messi" for the plain shirt too, same as the men's KE6326). Plus SIG ES `bayern-away-women` (JZ3106). **14 new FansJerseyHub women's 26/27 listings are all the same AI model render** (PSG, Spurs x2, Real Madrid x3, Milan, Tigres, América, Sporting, City away, Germany third, Inter away, Liverpool third) -> blocklisted by slug (the FansJerseyHub women's pick count went from 49 to 35). Dropped as before: Chelsea prematch women (Women's-team design), OL Lyonnes (XS only), Germany Women's Euro 2025, Jamaica crop, AdidasPT WC26 Winner tee, AdidasMX Messi JL8491, Liverpool KB8260.
- eBay current: US Inter home 25/26, Mallorca home 25/26, Bologna away 26/27; IT Wolves home 25/26; ES Arsenal away 25/26 + kids `arsenal-away-202627-kids`; kids (second pass -- the first title prefilter had `youth|kids|junior|niñ|enfant|kinder` in it and silently emptied every kids file except ES "juvenil"; never reuse the adult prefilter on kids_picks): US Milan away 26/27, IT Newcastle third / Spurs away 25/26, FR England away 2026 (dropped Roma third grey vs black ficha, France home kids at 31.90 = under half, England "home" = 2020 shirt, Portugal socks, Puma Arsenal, old Puma Italy codes, KidSuper Dortmund); GB new `millwall-goalkeeper-202627` (Errea gold) and `hibernian-away-202526` (Joma yellow). Dropped: prints (Mateta, Grealish, Gibbs-White, Van de Ven, Evanilson, Thiago x2, Grande, Mitoma, Aznou), "JERSEY ... Hombre" $32 template, River training/prematch outliers, Roma third 26/27 (cream Originals, not the ficha), Betis home IT (other design), Sunderland orange GK at 32, Arsenal Tiro black/orange (other colourway), Villa home authentic at 56 vs 100, Getafe third 249.99, a Juventus shirt keyed as Torino, every eBay FR current pick (France/Brazil at 18-32 EUR, Jordan-brand under `jordania`), DE Paysandú under `uruguay`, VW-logo Germany fan shirt.
- eBay retro: 10 new fichas (US Levante 13/14 home, Roma 18/19 away; IT City 12/13 home; ES Arsenal 18/19 third, Villa 21/22 away; FR Italy 2002 home, Italy 2014 away; DE England 2012 away, Portugal 12/13 away) + 40 merges onto existing retro fichas, all photo-checked. Title prefilter + /itm/ dedupe across every eBay label first. **Picks whose generated id is a `productAliases.ts` key (a retired ficha) were skipped -- 43 of them across US/IT/ES/FR/DE.** Remapped notation twins (Alavés 2002/03 -> `-2002-`, Arsenal 2015/17 -> `-201516-`, Brentford 2022/24 -> `-202223-`, France 2005/06 -> `-2006-`, Germany 2017/18 -> `-2018-`, Portugal 2022 -> `-202223-`, ...). Dropped on photo: type/season mismatches (Everton 24/25 away, Leeds 21/22 away, Inter 17/18 third, Bologna 20/21 away, France 2024 home, Italy 2010 home, Spain 2014 away, England 2002 home red, Qatar crests under England 2016), bag-only Udinese, "Perfect" Italy 86-90, the DE 499.95 seller, clubs under countries (Djoliba, Nacional, Sheffield Wed, Middlesbrough, Hullbridge, Everton de Viña del Mar).
- `ebay_gb_retro.py` (runs only this night's picks since today's fix): 9 unreviewed, 4 inserted, 2 removed (City 12/13 leisure polo, Italy 2014 long sleeve) and blocklisted by item id. Its state file no longer stores `picks` (intended, -21k lines).
- Same-store eBay prices patched in place: US 20, IT 45, ES 167, GB 2 lines.
- GTIN 28704 of 42959. `hibernian-away-202526` / `millwall-goalkeeper-202627` existed before (retired sold-out by seo_redirects, not aliased) -- re-created with a live offer. Check `levante-retro-201314-home` (Nike + "East United") if anyone knows that season's sponsor. Colours 14 new. Price drops 1596; Telegram posted 10.

## Daily pass (2026-12-12)

eBay rotation IT, ES, US, then FR, DE, GB (day-of-year 346 mod 3 = 1). IT 240/412 and ES cycle 4, US cycle 7, all 20 teams; **FR hit 429s after 16 teams and DE/GB got 0** (quota spent within ~30 min of the 08:05 CET start). `ebay_gb_retro.py` 429 on its first search, inserted 0. Rakuten BR 5 feeds re-downloaded, `gzip -t` + `TRL|` OK. Pro:Direct ES/UK mined (05:00/05:30 files). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated (4 types, 1903 rows). Tickets 26 new / 12 dropped of 1908, Gigsberg 1551.

- CSV feeds: 0 new fichas (NEW/conflicts were the known drop set). 13 offers inserted (insert-only): Palermo home 25/26 (Puma 782849-01, FootStore ES/FR + SIG FR), Egypt home 2026 (Puma 783552-01, FootStore ES/FR + SIG FR + Pro:Direct Soccer -- matches the FJH photo; the ficha's ForumSport photo is the odd one, not the new offers), Ghana home 2026 (783419-01, x3), Paris FC home 26/27 (KM2085, FootStore ES + SIG ES), Kallithea away 26/27 (36281ZW, SIG ES). Left out: OM training 781531-26 black (the ficha already mixes three colourways), Valencia away / Atalanta third Pro:Direct (same as 12-11).
- Women: new `psg-third-202627-women` (Jordan II6682-011, same design as the men's II6654-011; FootStore FR/ES -- built by hand because gen_kids_teams skips when a women's block of another season exists). SIG FR KB8287 added to `liverpool-third-202627-women`. FJH Barça x Kobe women render skipped.
- eBay current: IT Milan home 25/26; ES Spurs away 25/26, Betis home 26/27, new `mallorca-home-202627` (Nike red/black halves; the 25/26 ficha is red with a centre stripe); US Stuttgart home 26/27 CL; FR Juventus away 25/26. Kids: US Leipzig away. Dropped: Juventus filed as Torino, OM "25/26" (24/25 design), Monaco away 299.99, Werder third 215 (orange), Getafe third 282, Napoli 32 EUR seller, every FR current pick under 60 EUR (Mbappé/Eto'o prints, the x+2.78 shipping seller -> 73 item ids blocklisted), Augsburg 25/26 (id is an alias key).
- eBay retro: 17 new fichas (IT Roma 16/17 home; ES Villarreal 24/25 home; US Gladbach 2016 third, Stuttgart 98/99 home; FR Man Utd 17/18 home + 11/12 away, Liverpool 89-91/92-93/93-95 home, Bayern 89-91 home, 11-13 away, 02-04 away, Juve 09/10 home + away, 16/17 away, Chelsea 99-01 home, Arsenal 90-92 home) + ~50 merges onto fichas lacking that marketplace. Remapped twins (Spurs "2024/2045" -> 24/25, Netherlands 08/09 -> 2008, Liverpool 2010/12 -> 11/12, Bayern 99/00 -> 1999, Juve 2017 away -> 17/18). `retro_offer_merge.py` REPLACES an existing same-store eBay line when the ficha already has one (Spurs 24/25 ES) -- reverted; only merge onto fichas without that store label.
- Same-store eBay prices patched in place: IT 20, ES 90, US 11.
- GTIN 29081 of 43329. Colours 66 new. Price drops 1451; Telegram posted 10.

## Daily pass (2026-12-14)

eBay rotation US, IT, ES, then FR, DE, GB (day-of-year 348 mod 3 = 0): all six did 20 teams, no 429s (US 300/412 cycle 7, IT 280 and ES 268 cycle 4, FR 256 and DE 240 cycle 1, GB 51/51 closing cycle 18); the whole chain ran in 1 h 42. Rakuten BR 5 feeds re-downloaded, `gzip -t` + `TRL|` OK (same sizes as 12-13). Pro:Direct ES/UK mined (05:00/05:32 files). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (32/32 feeds OK, no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated (4 types, 1845 rows). Tickets 25 new / 57 dropped, 1840 events, Gigsberg 1499.

- CSV feeds: 2 new fichas, photo-checked: `coreadelsur-prematch-2026` (Nike IH1682-010 black, FootStore ES/FR; until now it was L-only) and `marruecos-prematch-2025` (Puma 777726-06 CAN 2025, FootStore ES/FR + SIG FR; a different shirt from the 2026 784540-11. Its retirement alias was removed). Every insert was in the known reject set and reverted by the insert-only guard.
- Women: new `clubamerica-training-women` (adidas MX JL4504, navy). Jamaica crop dropped as on 12-11; the 4 inserts were known rejects.
- eBay current: new `penarol-home-2026` / `penarol-away-2026` (US; the `penarol-home-2026` alias was removed) and ES `unionberlin-away-202627` (black adidas; same template as the 26/27 home). Offers were checked against the ficha photo and ~20 were kept. Dropped: Senegal away / Japan prematch (other design), a Mexico "Away" pre-match landing on the home ficha, DE City away green (ficha is black) and GK green (ficha is pink), FR Atalanta with Napoli's Lete sponsor, $28.98 "JERSEY" templates, prints, outliers (Korea GK, Tottenham GK 157 GBP, Japan/Newcastle "Japan" 140-157). Kids: new `japon-home-kids`; Korea home/away kids were created and then removed as outliers (~$145 delivered). All IT/FR kids were dropped (110-125 EUR delivered, or old models / sponsor patches).
- **eBay FR shipping +2.78 = fake/print seller class**: it covers every current and retro pick with that exact shipping (Milan/Napoli/Roma 18-38 EUR, prints). They were filtered by shipping before review.
- eBay retro: 37 new fichas (US 10, IT 4, ES 1, FR 11, DE 10, plus Hoffenheim 24/25 home) and ~95 merges onto fichas lacking that marketplace, all checked by photo. Dropped prints (Son, Guerrero, Eriksen, Isak, Cataldi, Lukaku...), Alianza Lima filed under `peru`, Werder pins, sponsor patches, 399.95 DE seller, LS. `ebay_gb_retro.py`: 9 inserted, 7 kept (youth City 03/04 and a grey Spurs 23/24 "3rd" on the navy away dropped).
- Pre-existing fix: `marruecos-retro-2022-home` had an eBay GB line showing the maroon 2021 shirt. Removed.
- GTIN 30129 of 44635. Colours 35 new. Price drops 1218; Telegram posted 10.

## Daily pass (2026-12-15)

eBay rotation IT, ES, US, then FR, DE, GB (day-of-year 349 mod 3 = 1). **The scan started at 07:03 UTC, before the 08:00 UTC quota reset, and `ebay_mine_cycle.py` correctly skipped all six marketplaces ("ya minado en la ventana de cuota 2026-12-14").** The chain was re-run at 08:02 UTC in two background jobs (IT/ES/US, then FR/DE/GB), because one six-marketplace job plus a sleep would pass the 2 h background cap. All six did 20 teams with no 429s (IT 300/412 and ES 288 cycle 4, US 320 cycle 7, FR 276 and DE 260 cycle 1, GB 20/51 starting cycle 19). Rakuten BR 5 feeds re-downloaded, `gzip -t` + `TRL|` OK. Pro:Direct ES/UK mined (05:01/05:32 files). Soicos skipped (no claude-in-chrome). Boots / gear not re-run (32/32 feeds OK, no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated (4 types, 1760 rows). Tickets 11 new / 13 dropped, 1838 events, Gigsberg 1500.

- **First night with the `fourth` type (commit 99cb5b8).** Every store's cuarta/fourth rows came out as NEW. 9 fichas created after a photo check: `barcelona-fourth-202526` (Nike Spotify-yellow, FootStore ES/FR + ForumSport), `versailles78-fourth-202526` (Kappa gold, FootStore ES/FR + SIG FR), `frankfurt-fourth-202526` (black special edition, PlanetFoot), `lille-fourth-202627`, `benfica-fourth-202526` (+ FJH), `leverkusen-fourth-202526` (Pro:Direct ES/UK), `como-fourth-202526` (Rhude, ComoFC). Plus `costamarfil-away-2025` (Puma 777210-02 CAN 2025, a different shirt from the WC26 783188-02) and `brighton-away-202627` (white pinstripe, Subside). **Both had retirement aliases, which were removed.** 26 offers went onto existing fichas (City/Inter/Porto fourth from FootStore/SIG/ForumSport/Pro:Direct/FJH; Subside Brighton home/third and Birmingham home 26/27), plus `barcelona-fourth-women`.
- Not created: Boca "Cuarta" 26/27 (AdidasCL/MX; the photo is the 26/27 home KB4376), Atalanta 25/26 "SS Fourth" Pro:Direct (Napoli Lete sponsor photo, same feed bug as 12-11), FJH-only fourths (PSG, OM, Venezia, Milan, Real Madrid Y-3, Blaugrana). Also Umbro UK Rangers 26/27 fourth: the description ("sky blue and black quarters") says it is a new shirt, but umbro.co.uk returns HTML to every non-browser fetch, so the photo could not be checked. It is worth adding by hand. Others: São Paulo 26/27 Subside (indistinguishable from the 25/26 photo), DeporteOutlet Rangers Castore training (old supplier). **Pre-existing:** `unionberlin-away-202526`'s only offer is the FJH "Fourth Away" (red) shirt, so that ficha is mislabelled.
- Women: the 4 inserts were the known reject set; the Jamaica crop ficha was dropped again.
- eBay current: new `penarol-home-2026` (eBay IT; the 12-14 SEO job had retired it to an alias when the US listing sold out, alias removed again), `porto-third-202526` (white, vs the light-blue 26/27), `chivas-away-202526` (Puma, vs the Nike 26/27; alias removed), `leon-away-202526` (alias removed), `intermiami-prematch-2026` (Americana), `portlandtimbers-away-2026`, `vancouverwhitecaps-home-202526`. Kids: `lagalaxy-away-kids`, `portlandtimbers-third-kids`; `cruzazul-home-kids` is an alias key and was skipped. Dropped: New Era **hats** keyed as "Third Jersey" (Vancouver/Orlando, adult and youth), the $28.98+7 "JERSEY ... Mens 27" template, $28-30 Liga MX no-tag listings, the €32.64+5.63 "Camiseta ... Hombre 27" template (Wales, Norway), €32.91 "MAGLIA ... UOMO" free-shipping template (IT), clubs under countries (Shakhtar->ucrania, Porto Kiwior->polonia, Barcelona SC->ecuador), Japan prematch black/cream (the ficha is blue), Milan away 25/26 DE (black sleeves vs the ficha's red panels -- but `acmilan-away-202526-kids` shows the black-sleeve design, so one of the two fichas may hold the wrong photo).
- eBay retro: 34 new fichas (IT 2, ES 5, US 12, FR 5, DE 10) and ~60 merges onto fichas lacking that marketplace, all checked by photo. The 2 h background cap and "one trial at a time" (`trial.py` reuses `trial_before/after.ts`; a second trial overwrites an uncommitted first) are the two traps of the helper scripts.
- `ebay_gb_retro.py`: 9 inserted, 2 removed and blocklisted (Sweden "Custom Ibrahimovic" print, **Bloemfontein Celtic** under `celtic`).
- Late additions: Subside Bosnia home "2026-2027" (`BosniaHSS2627`, H) went on `bosnia-home-2026` (title rewritten to 2026). New `napoli-home-202627` (EA7 centenary, eBay DE): the first image fetch failed and local `curl` got it, so **retry failed sheet images with curl before dropping a pick**.
- GTIN 29045 of 43660. Colours 56 new. Price drops 1355. Telegram: api.telegram.org timed out (ETIMEDOUT / ENETUNREACH) around 10:10 UTC and answered ~40 min later. The retry posted 10.

## Daily pass (2026-12-16)

eBay rotation ES, US, IT, then FR, DE, GB (day-of-year 350 mod 3 = 2). The scan started at 07:04 UTC, so CSV/Rakuten/women/tickets were mined first and the eBay chain waited for the 08:00 UTC quota reset (two background jobs, ES/US/IT then FR/DE/GB). All six did 20 teams with no 429s and finished by 08:54 UTC (ES 308/412 and IT 320 cycle 4, US 340 cycle 7, FR 296 and DE 280 cycle 1, GB 40/51 cycle 19). Rakuten BR 5 feeds re-downloaded (curl rc=18 at close as usual; `gzip -t` + `TRL|` OK, same sizes as 12-15). Pro:Direct ES/UK mined (05:01/05:32 files). Soicos skipped (no claude-in-chrome; last refresh 12-15). Boots / gear not re-run (32/32 feeds OK, no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated (4 types, 1879 rows). Tickets 9 new / 9 dropped, 1838 events, Gigsberg 1498.

- **Diff the CSV NEW/CONFLICT/guard output against the previous night's files** (`/tmp/fc15/picks/*`, `guard_csv.txt`, `guard_w.txt`): only 3 keys and 14 offer inserts were new tonight, everything else was the known reject set.
- CSV feeds: 0 new fichas. 8 offers kept after photo check: Hungary home (AdidasMX player version), Flamengo away 26/27 (SIG ES), Ajax home 25/26 (AdidasMX), PSV away 26/27 (PlanetFoot), Leipzig third 26/27 (SIG FR), Porto third 25/26 and Napoli home 26/27 (FJH), Italy home "2026-2027" (Subside `ItalyHSS2627`, retitled 2026, on `ita-home-2026`). Dropped: FootStore ES Barça away **Manga Larga**, PlanetFoot Lens training (its ficha `lens-training-202627` was retired as sold out on 12-15, and PlanetFoot trainings are in the reject set). Umbro UK Rangers 26/27 fourth (sky blue/black quarters, a different shirt from the orange 25/26 fourth on file) is still not added: umbro.co.uk images sit behind a Cloudflare challenge even with browser headers.
- Women: 2 offers (SIG FR `realmadrid-away-women`, `alemania-third-women`). The Jamaica crop block and 3 known inserts were dropped.
- eBay ES: Benfica home/third 26/27, Celtic 20/21 retro. Inter Miami "MESSI" was dropped, and a back-only "BUTCHER 6" Rangers 11/12 was blocklisted.
- eBay US: new `sanlorenzo-home-2026` (its alias to `sanlorenzo-retro-2008-home` was removed), `austria-training-2026` (Puma x Salehe Bembury), `estudiantes-away-2026`; retro Algeria 10/11 home, Austria 2018 home, Cruzeiro 24/25 home, Ireland 17/18 home (New Balance). The CIV away "2026/27" was added to `costamarfil-away-2026`. Dropped: $28.98 "JERSEY ... Mens" (Fluminense), Monterrey GK 260, Racing training 195, Vélez away 198, a Northern Ireland shirt under `irlanda`, a Vasco away Nike sash (the ficha is the Kappa one), a blue "Cruzeiro I Away", an Iceland "2008" that shows a modern Erreà shirt, an Atlético Mineiro orange "Nike" third (the 26/27 fichas are not Nike), a yellow Cameroon 08/09 "home", and the "Retro Botafogo/Vasco" 64.56 no-shipping seller.
- eBay IT: 23 Liga MX/MLS offers, new `lagalaxy-retro-2021-away`. Dropped: a long-sleeve Chivas 96/97, Chivas 21/22 away / 2023 third (wrong colour), a Cruz Azul seller collage, Club América 21/22 and kids 25/26 (design differs from the ficha photo; the kids ficha shows the Nike shirt while the 25/26 listing is adidas, so check that ficha), a León "home" in black, prints (Messi, Zendejas, Beckham), a "Guinea" that is Guinea-Bissau, and the $32.86 "Retro" templates.
- eBay FR: only the Japan Y-3 2024 away. Dropped: Wales **RU** (rugby), an Ohtani WBC (baseball) shirt, a Senegal at 16 EUR, clubs under countries (Western Sydney, Aberdeen, Rosenborg, Melgar, Grasshoppers), the +2.78 shipping seller, and a Senegal 22/23 with a front "10".
- eBay DE: new `escocia-prematch-2026` (red adidas Originals) plus 7 retro fichas (Ecuador 2014, Scotland 24/25 home, Wales 10/11 home, Lens 24/25 away and 00/01 home, Nantes 03/04 away, Turkey 2016 away) and 13 offers. Dropped: **Macron "Wales WRU" = rugby** (training and a Commonwealth Games away), Ottestad IL under `noruega`, a Chile 1994 "JN3716" (2025 adidas code = reissue), and Chile 2024 / Norway 2016 home (photo differs).
- eBay GB: new `everton-goalkeeper-202627` (yellow Castore), `everton-prematch-202526`, `fulham-home-202627` (ClickHouse), `ipswichtown-away-202627` (cream Umbro, HALO), `leeds-goalkeeper-202627` (pink Originals, Red Bull); Chelsea third 26/27 offer. Dropped: Newcastle third at 40 GBP (under half the store price), a £26 Chelsea home shown only as a crop, Man Utd "3rd GK" (other green), Aberdeen 26/27 home at £31.90 (design unverifiable), Senesi / Murillo prints. `ebay_gb_retro.py`: 12 unreviewed, 2 inserted, both kept. **It writes products.ts while running: do not commit a trial made during its run** (the GB trial had to be redone).
- `npx tsc --noEmit` ran out of heap at the default size; use `NODE_OPTIONS=--max-old-space-size=12288`.
- GTIN 30012 of 45112. Colours 17 new (4 image errors). Price drops 1318. Telegram: node fetch hit ETIMEDOUT / ENETUNREACH (IPv6 unreachable, IPv4 flaky); `NODE_OPTIONS="--dns-result-order=ipv4first --no-network-family-autoselection"` posted 10 on the next try.

## Daily pass (2026-12-17)

eBay rotation US, IT, ES, then FR, DE, GB (day-of-year 351 mod 3 = 0). The scan started at 07:04 UTC, so CSV/Rakuten/women/tickets went first and the eBay chain waited for the 08:01 UTC quota reset (two background jobs: US/IT/ES, then FR/DE/GB). All six ran with no 429s and finished by 08:37 UTC (US cycle 7 360/412, GB closed cycle 19). Rakuten BR 5 feeds re-downloaded (curl rc=18 as usual; `gzip -t` + `TRL|` OK). Pro:Direct ES/UK mined (05:01/05:32 files). Soicos skipped (no claude-in-chrome; 2 days since the last refresh, not expired). Boots / gear not re-run (32/32 feeds OK, no FAIL/WARNING). `PRODIRECT_ES_BOOTS.json` dated 12-14 is expected: that crontab runs on Sundays only. `FORUMSPORT_jerseys.csv` regenerated (1891 rows). Tickets 74 new / 30 dropped, 1882 events, Gigsberg 1496.

- CSV feeds: only 1 key was new against 12-16 (ForumSport "arsenal 25 prematch", a 2024 image, dropped). The insert-only guard listed one new offer: ForumSport PSG **third GK** 26/27 on `psg-goalkeeper-202627`, which is the teal long-sleeve GK. The red Jordan third GK is a different shirt, so a new `psg-goalkeeper-third-202627` ficha was built by hand (ForumSport + Subside `PSG3rdLSGK2627`). Everything else was the known reject set.
- Women: 0 new. Same reject set as 12-16 (Jamaica crop, Kobe render, Messi print, Liverpool SIG ES).
- eBay US: new `costarica-third-2026` (adidas KB7479 floral), `rdcongo-third-2026` (Umbro red), `panama-home-2026` / `panama-away-2026` (Reebok WC26; the white away is not the light-blue 2025 one, and the `panama-away-2026` alias was removed), kids `grecia-home-kids` / `nuevazelanda-home-kids`, retro `sudafrica-retro-202324-third`. Haiti away "2026-27" was added to `haiti-away-2026` (DR Congo home "2026-2027" matched `rdcongo-home-2026`, which already had an eBay line). Dropped: Iran away (hanger stock photo, 37 USD), Taremi / Ronaldo prints, a Galatasaray GK at 274, Fenerbahçe training 159, the "JERSEY ... Retro" 28.98 template, a Rashford England under `iran`, Haiti home (other blue), NZ home white vs the black ficha, Givova Venezuela on the adidas ficha. **`haiti-away-2026` has no usable store photo (FootStore ES "No image available")**.
- eBay IT: Monterrey 25/26 home, Austria 2022 away, Cameroon 2018, new `costamarfil-retro-202021-home`. Dropped: Tunisia 2026 white "home" (the ficha is red), Liga MX GK / Racing training / Egypt outliers, Nike Vasco.
- eBay ES: Tigres home 26/27, Club América 10/11 third, new `chivas-retro-199899-home` (Atlética) and `leon-retro-2022-third` (newspaper). Dropped: Guinea-Bissau under `guinea`, the "Retro ... tallas disponibles" reproductions, prints (Zendejas, Gignac), a Nike Chivas third youth (the kids ficha shows the Puma red), Club América 2024 Nike on the adidas ficha.
- eBay FR: **new false-positive class: "... motif/style ... (GTnnnnn)"** = "inspired by" shirts (PSV, Rangers, Palmeiras, Benfica kids; 112-140 EUR). All were dropped along with the +2.78 seller. 8 new retro fichas (Ajax 96/97 home and away, 06/07 away, Braga 16/17 third, Colo-Colo 2008, Palmeiras 2007, Porto 16/17, Rangers 14/15) plus Ajax 25/26 home. Dropped: an Ajax 00/01 shown as a footyheadlines press photo, and listings whose photo is identical to the ficha's (the same seller cross-listing).
- eBay DE: 8 new retro fichas (Flamengo 14/15, Grêmio 2018 away, Nigeria 2010 away, Santos 13/14 pink away, Senegal 2006/2015 home and 16/17 away, Ukraine 18/19 home) and 6 offers. A second look removed `ucrania-retro-2024-home` (a yellow adidas shirt with another crest: Ukraine wears Joma) and the DE line on `flamengo-retro-2020-home` (the 19/20 thin-hoop design). Dropped: Liverpool/Arsenal "Japan Gr." under `japon`, Juárez/América under `mexico`, prints (Lozano, Nakamura, Nakata, Endo, Mané, Ighalo, Suárez), JN-code reissues, Japan 2012 box set, colour/design mismatches (Mexico 2010/2014 away, Japan 2021 home, Morocco 2022).
- eBay GB: 0 new (the 7 surviving picks were on fichas that already had eBay GB). The +2.94 sellers at 19-31 GBP were dropped. `ebay_gb_retro.py`: 9 matched, 2 inserted (Ajax 96/97, Palmeiras 2007), both kept.
- GTIN 29139 of 45120. Colours 25 new. Price drops 1068; Telegram posted 10 (with the ipv4first NODE_OPTIONS).

## Daily pass (2026-12-18)

eBay rotation IT, ES, US, then FR, DE, GB (day-of-year 352 mod 3 = 1). The scan started at 06:31 UTC, so CSV/Rakuten/women/tickets went first. The six-marketplace chain was started detached (`setsid nohup`) with a wait until 08:01 UTC and polled in the foreground. All six did 20 teams with no 429s and finished by 08:35 UTC (IT 360/412 cycle 4, ES 348 cycle 4, US 380 cycle 7, FR 336 and DE 320 cycle 1, GB 20/51 cycle 20). Rakuten BR 5 feeds re-downloaded (curl rc=18 as usual; `gzip -t` + `TRL|` OK). Pro:Direct ES/UK mined (05:01/05:32 files). Soicos skipped (no claude-in-chrome; 3 days since the last refresh, not expired). Boots / gear not re-run (32/32 feeds OK, no FAIL/WARNING). `FORUMSPORT_jerseys.csv` regenerated (1879 rows). Tickets: 26 new / 31 dropped, 1877 events, Gigsberg 1478.

- CSV feeds: only 1 key was new against 12-17 (Subside Sweden away "2026-2027" Authentic, whose image was already on `suecia-away-2026`). 4 new offer inserts; 3 were kept (FootStore FR Barça away 26/27 Authentique, FootStore ES Juventus home 26/27, ForumSport PSV away 26/27). The FootStore FR OM training 26/27 was dropped because it is slate/lavender while the ficha is blue.
- Women: 0 changes. The only new insert (SIG ES "Primera Mujer Juventus 26/27") shows the pink shirt. The Jamaica crop ficha came up again and was dropped again.
- eBay IT: 10 offers (Qatar/UAE home+away/Hungary away 2026, retro Serbia 22/23 away and 24/25 home, Jamaica 2024, China 22/23, Costa Rica 19/20, Qatar 2022 away), DR Congo "2026-2027" home on `rdcongo-home-2026`, new retro `fenerbahce-retro-202223-third` and `sudafrica-retro-202324-third` (the 12-17 SEO job had removed it). Dropped: prints (Taremi, Rondón, Aktürkoğlu), the €32.97 "MAGLIA/JERSEY ... Retro" template, a Barcelona "Qatar 2012", Galatasaray 08/09 third (other design), a pink Serbia "home", a navy Fenerbahçe "away", Panama home with a front "9", two cross-listings with the same photo as the ficha, and a Jamaica kids shirt with another design.
- eBay ES: Ghana away 26/27 on `ghana-away-2026`. Dropped: Vasco Nike 205 EUR away/third, Taremi, the €32.71 template, Zhejiang (club) under `china`, Iceland "2008" again, and Ghana 22/23 / CIV 2018 merges and a yellow Cameroon "2008/09 home" whose designs differ.
- eBay US: new `seattlesounders-third-202526` (alias to a 2019/20 retro removed), `nyredbulls-home-kids`, retro `kallithea-retro-202223-away` and `speziacalcio-retro-202324-home`, plus 4 retro merges. Dropped: $28.98 "JERSEY" templates (Copenhagen, St. Pauli, Red Star), Columbus Crew 1997 **name sets** (not a shirt), Valladolid "26/27 REPLICA" (season unverifiable), old Seattle kids home, and a Seattle "away" kids that is the third.
- eBay FR: new `clubamerica-retro-201617-home` (Centenario cream; `retro_proc.py` had merged it onto the 17/18 ficha, which is another shirt). Dropped: LA Galaxy "motif/style (GT...)", the +2.78 seller (Tigres, Inter Miami Messi, América 17/18), and Racing at 297.
- eBay DE: 9 new retro fichas (Braga 22/23 away, Celtic 23/24 away, América 03/04, Feyenoord 2023 away, LA Galaxy 10/11 and 2020 away, Olympiacos 05/06, Rangers 12/13 and 19/20 home) and 17 offers. Dropped 10 by photo: wrong colour/design (Feyenoord 24/25 away, PSV 21/22, Benfica/Celtic training, LA Galaxy 25/26 home, Vancouver 2020, Rangers 24/25 navy), **a long-sleeve Rangers third**, a Celtic cross-listing, Rangers kids 26/27 (cream vs the ficha photo). By title: Ronaldo Sporting, Messi Miami, **Equatorial Guinea under `guinea`**, a "(GT...)" Benfica kids, Rangers 16/17 with "32".
- eBay GB: 0 new (the 3 surviving picks were on fichas that already had eBay GB; Watford "see comments re authenticity" dropped). `ebay_gb_retro.py`: 14 unreviewed, 3 inserted (Porto 23/24 away, Celtic 23/24 away, Rangers 19/20 home), all kept after a photo check.
- GTIN 28915 of 45954. Colours 14 new. Price drops 1550; Telegram posted 10 (ipv4first NODE_OPTIONS).

## Daily pass (2026-12-19)

eBay rotation ES, US, IT, then FR, DE, GB (day-of-year 353 mod 3 = 2). The scan started at 07:13 UTC, so CSV/Rakuten/women/tickets went first. The six-marketplace chain was started detached with a wait until 08:01 UTC and polled in the foreground. All six did 20 teams with no 429s (ES 368/412 and IT 380 cycle 4, US 400 cycle 7, FR 356 and DE 340 cycle 1, GB 40/51 cycle 20). Rakuten BR 5 feeds re-downloaded (curl rc=18 as usual; `gzip -t` + `TRL|` OK). Pro:Direct ES/UK mined (05:01/05:32 files). The ForumSport feed is from 12-18 (today's download FAILed on the line-count guard), so `FORUMSPORT_jerseys.csv` (1879 rows) was rebuilt from yesterday's file. Soicos skipped (no claude-in-chrome; 4 days since the last refresh, not expired). Boots / gear not re-run (no WARNING for them; the only FAIL was ForumSport). Tickets: 1 new / 17 dropped, 1861 events. The five "MISS" stadiums are already in `venue_city_overrides.json`; the resolver prints MISS for any Wikidata miss, even when an override covers it.

- CSV feeds: 3 keys were new against 12-18. New `colocolo-home-2026` (FJH "2026/27" retitled 2026; same design as the AdidasCL long-sleeve JW5162, which was dropped as Manga Larga). Its retirement alias, which pointed to `colocolo-retro-2008-home`, was removed. New `redstarbelgrade-home-202526` (FootStore FR Macron 400091510001, Gazprom stripes; a different shirt from the 26/27 600175620001). 8 of 11 new offer inserts were kept. Dropped: the FootStore FR Ajax training shirt on the training-*jacket* ficha, the black OM training on the yellow ficha, and Pro:Direct ES "adidas Croatia 2026 Home" on the Nike `cro-home-2026` (it is already on `croacia-home-202627`, same Pro:Direct product 4005161).
- Women: new `lyon-away-women` (OL Lyonnes women's cut, same design as the men's 26/27 away). Dropped `intermilan-training-women` ("manches longues"), the Jamaica crop block and the 4 known offer rejects.
- eBay ES: Spezia home/away/third 26/27 (Kappa Kombat 2027), Galatasaray 03/04, new `asse-home-202526` (green Hummel Kelyps; the alias to 26/27 was removed) and `sudafrica-retro-201112-away`. Dropped: the "JERSEY ..." 32-35 EUR templates (Panama, Copenhagen), the Ronaldo Al-Nassr print, Metz "ML", Valladolid "26/27 RÉPLICA", "Rondon 23", the 32.88 / "TAGLIE DALLA S ALLA 2XL" retro reproductions, Galatasaray 08/09 "third" (yellow-red vs the purple ficha), a navy Fenerbahçe 24/25 "away" (the ficha is cream), and Panama home with a front 9.
- eBay US: San Diego home 25/26, new `redstarbelgrade-third-202526` (white Gazprom), `cesena-home-202526` (Errea, vs the Macron 26/27), `cadiz-retro-202425-home`. Dropped: the $28.98 templates, a Zaragoza "86/87" that is the modern adidas Originals reissue, and LAFC youth home/away/third (old FLEX-era designs; there is no LAFC kids ficha to compare with).
- eBay IT: St. Pauli 26/27 home and 17/18, NYRB 2019, Seattle third kids, NYCFC "2026-27" away on `nycfc-away-2026` (same shirt). Dropped: the €33 "MAGLIA ... 2025-26" template, Hull "MEYLER", an old Climalite NYRB kids, NYCFC "2015" home (later gradient design), a Seattle "21/22 away" in purple vs the blue ficha, and NYRB "25/26 home" (season unverifiable).
- eBay FR: Iceland 18/19, Serbia 22/23 away, new `fluminense-retro-202021-home`, `vascodagama-retro-2010-third` (Penalty x Cavalera). Dropped: the +2.78 seller again, every Algeria under 30 EUR (multi-size "Neuf"), an Algeria away "2026-2027" at 16 EUR, **Bibiani Goldstars under `ghana`**, **Wacker Innsbruck under `austria`**, "Ecuador ... Qatar 2022" under `qatar`, and a pink Serbia "home".
- eBay DE: 6 offers (Cameroon 2022 away, Ghana 2024 home / 22/23 away / 2022 home / 2026 away, Fluminense 2021) plus 5 new retro fichas (Algeria 20/21 home, Egypt 19/20 away, Ghana 2008 away, Monterrey 15/16 home, Tunisia 2006 home). Dropped: San Lorenzo third at 202.5 (an identical render), Northern Ireland 24/25 and 22/23 (the two designs can't be told apart by season), a white Algeria "2024 away" on the dark-green ficha, a Botafogo 7UP "Retro ... Vintage" (reproduction look), a Tigres "93/94 Retro", Monterrey "mit Mängeln", and prints (Salah "Musterteil", Boateng, Kessié).
- eBay GB: every pick under £32 was dropped (the +2.94 class), plus the Madueke / Mitchell prints. Kept Brentford 25/26 home and Bournemouth 26/27 away, re-created `everton-goalkeeper-202627` (yellow Castore, retired again on 12-17 when its only listing sold out) and new `bournemouth-third-202526` (pink Umbro bj88). Dropped Man Utd "3rd GK" (other green, again). `ebay_gb_retro.py`: 1 inserted (Algeria 20/21, same shirt as the DE line), kept.
- **Correction (same pass, follow-up commit): `apply_women.py --apply` rewrites ~70 existing women's offers** (its refresh.py step "Replaced: N"). These are not plain refreshes. It swaps in another variant (`bayern-home-women` 70->100 on three stores, `chelsea-home-women` 138->96 with another `pclick` id) and contradicts the prices `refresh_offers.py` set that morning. Previous nights discarded them (0 women lines in their commits), and the first commit today kept them. They were restored from the pre-pass copy, keeping only the new ficha. **Run apply_women on the live file, then keep only the blocks/offers you approve and restore every other women's line from the pre-pass copy.** Price files were restored to the morning commit and `track_price_drops.mts` re-run once, so the archive has a single entry per offer for today. No women's offer was in priceDrops or Telegram.
- Second look removed 4 eBay lines: Fluminense 2021 DE (sponsor and collar differ from the 20/21 ficha), San Diego $25 (under half the lowest store price, 65 EUR), and two eBay IT retro lines that duplicated a line on the same ficha (St. Pauli 17/18 same title as the eBay US line, NYRB 2019 same photo). 69 rejected eBay item ids blocklisted in `manual_exclusions.py`. A second ForumSport download also FAILed (101303 lines vs 134376), so ForumSport has not been refreshed since 12-18.
- GTIN 29249 of 46282. Colours 16 new. Price drops 1361; Telegram posted (ipv4first NODE_OPTIONS).

## Daily pass (2026-12-20)

eBay rotation US, IT, ES, then FR, DE, GB (day-of-year 354 mod 3 = 0). The scan started at 07:13 UTC with 700 Browse calls left (reset 08:00 UTC), so CSV/Rakuten/women/tickets went first and the six-marketplace chain waited for 08:01 UTC (one detached job, polled in the foreground). All six ran with no 429s and finished by 08:27 UTC: US closed cycle 7 (12 teams, 412/412), IT 400 and ES 388 cycle 4, FR 376 and DE 360 cycle 1, GB closed cycle 20 (51/51). Rakuten BR 5 feeds re-downloaded (rc=18 as usual; `gzip -t` + `TRL|` OK, byte-identical to 12-19). Pro:Direct ES/UK mined (05:01/05:32 files). ForumSport is still the 12-18 file and DeporteOutlet the 12-19 file (today's download FAILed on the line-count guard); `FORUMSPORT_jerseys.csv` rebuilt (1879 rows). Soicos skipped (no claude-in-chrome; 5 days since the last refresh, not expired). Boots / gear not re-run: DeporteOutlet (gear) and ForumSport (boots `forum_kept`) did FAIL, but a retry at ~08:45 UTC FAILed again with the same counts (DeporteOutlet 3254 vs 8726 lines, ForumSport 103525 vs 134376 -- the third day in a row at ~101-103k), so a re-run would have read the same old files. **Both look like real feed shrinks the line-count guard will never accept: needs a human decision.** Tickets 3 new / 39 dropped, 1825 events; the 8 "MISS" stadiums are all in `venue_city_overrides.json`. `tsc` OOMs on the default heap now: use `NODE_OPTIONS=--max-old-space-size=8192` (what `daily_refresh.sh` and `npm run build` already do).

- CSV feeds: only 2 keys were new against 12-19. Kept Beşiktaş home 25/26 (adidas ES/PT) and Red Star home 25/26 (SIG FR). **FootStore ES/FR + SIG FR started selling the Puma "CAN 2025" homes**, so following the 12-15/12-16 precedent for the CAN away/pre-match there are 4 new fichas: `egipto-home-2025`, `costamarfil-home-2025`, `ghana-home-2025`, `marruecos-home-2025`, a different design from the WC26 homes (3 offers each). Retirement aliases for `egipto-home-2025` / `costamarfil-home-2025` (-> 2026) removed. The design matches the existing `*-retro-202425-home` eBay fichas (CIV/Morocco clearly, Ghana from a back-only photo). Everything else in the insert list was the known 12-19 reject set (Ajax/OM training on the wrong fichas, LS Barça away, Colo-Colo LS).
- Women: same 2 blocks + 4 offers as 12-19 (all rejects); pre-pass copy restored, nothing kept.
- eBay US: new `dynamokyiv-prematch-202627` (navy NB render), retro `slaviaprague-retro-202122-away` (Puma 764699_02) and `wrexham-retro-202425-away`, Wrexham third 25/26 offer, 5 same-listing refreshes. Dropped a navy Dynamo "26/27 away" (the ficha is blue), a $36.75 sponsorless Wrexham home (under half the store price), and Coventry 12/13, Hearts 24/25 ×2 and Bastia 06/07 (same photo as the line already on the ficha).
- eBay IT: new `rbsalzburg-retro-202122-home`, Red Star 24/25 away merge, 4 refreshes. San Diego youth away = second listing of the seller already on the kids ficha.
- eBay ES: new `genoa-away-202526` (white, red cross; the 26/27 is another shirt), `genoa-goalkeeper-202526`, `salernitana-retro-202425-home`, and `seattlesounders-third-202526` **again**: it was retired on 12-19 (one day after creation, its only listing sold out) with an alias to the 2019/20 retro. Alias removed, re-created with a new listing (same loop as Everton GK). Offers: Versailles "HOME 26/27 ... AWAY" (the white one, so it went on `versailles78-away-202627`), Versailles third, Genoa home 25/26 / third 26/27, Columbus third kids. 50 same-listing refreshes. Dropped the white NYRB youth (the kids ficha is the black one) and a Seattle 2014 third whose photo is already on the ficha.
- eBay FR: new `galatasaray-retro-201920-home`, Galatasaray 19/20 away merge. Dropped the 27.64 EUR multi-size Galatasaray 24/25 away, an AKTÜRKOĞLU print, a Valladolid with 60 EUR shipping, and St. Pauli 13/14 and 17/18 (same photo as the ficha).
- eBay DE: 5 new retro (China 2014 adidas, Fenerbahçe 14/15, Galatasaray 24/25 third, Iran 2006, `jamaica-retro-202324-home` = the 2023 Wales Bonner home, which `retro_proc.py` wanted to MERGE~ onto the different 2024 design) + 9 merges (Iceland ×3, Serbia 2022, Qatar 2022, Fenerbahçe 24/25 away, Galatasaray 19/20 home / 24/25 home / 21/22 away). Dropped **Guangdong South China Tiger under `china`**, **NZ Warriors NRL (rugby league) under `nuevazelanda`**, a 162 EUR Fenerbahçe training tee, an adidas "Qatar" pre-match (crest unverifiable under a country key), and a Galatasaray "24/25 away" that doesn't match the ficha.
- eBay GB: every pick under £32 dropped (template class). Kept Tottenham away 25/26 and new `sunderland-goalkeeper-202627` (yellow Hummel). The other ≥£32 picks were on fichas that already have an eBay GB line. Coventry "Championship Win" away = commemorative edition, dropped. `ebay_gb_retro.py`: 3 inserted, kept 1 (Galatasaray 24/25 third player version). Removed Fluminense 20/21 (same photo as the line already on the ficha) and a Wrexham 24/25 **L/S** away, which is a different (black GK-style) shirt.
- Follow-up: removed the eBay US Wrexham third 25/26 line (61.98 USD) -- the ficha already had a cheaper eBay US line. 36 rejected eBay item ids blocklisted in `manual_exclusions.py`. Not blocklisted on purpose: picks skipped only because the store already had a line on the ficha, and alias-key retro picks.
- GTIN 30363 of 47379. Colours 13 new. Price drops 1178; Telegram posted (ipv4first NODE_OPTIONS).

## Daily pass (2026-12-21)

eBay rotation IT, ES, US, then FR, DE, GB (day-of-year 355 mod 3 = 1). The scan started at 11:48 UTC, after the 08:00 reset, so the six-marketplace chain ran first (one detached job, polled in the foreground) while the CSV feeds were mined. All six ran with no 429s and finished by 12:16 UTC: IT closed cycle 4 (12 teams), ES 408/412 cycle 4, US closed cycle 7 and started cycle 8 (20/412), FR 396 and DE 380 cycle 1, GB 20/51 cycle 21. Rakuten BR 5 feeds re-downloaded (rc=18 as usual; `gzip -t` + `TRL|` OK). **Pro:Direct ES/UK skipped**: the morning `products.json` fetch got HTTP 429 and the files on disk are from 12-20 05:01/05:32, more than 24 h old. ForumSport (12-18) and DeporteOutlet (12-19) are still stale (the line-count guard FAILed again). `FORUMSPORT_jerseys.csv` rebuilt from the 12-18 file (1879 rows). Soicos skipped (no claude-in-chrome); **6 days without a refresh, so the Nike CL/AR and Puma AR offers go dark tomorrow**. Boots and gear were not re-run (their only FAILs are the same two stale feeds). Tickets: 29 new / 57 dropped, 1797 events.

- **`refresh.py --insert-only`** (new flag): skips the `Replaced` branch and prints an `INSERT <id> <- store price | title | image` line per insert. It replaces the hand-made insert-only wrapper that earlier passes rebuilt in /tmp each night (/tmp was wiped this time). Use it for every store in the scan, because `refresh_offers.py` already refreshed existing offers by URL that morning.
- CSV feeds: 0 new fichas. 2 offers: Subside Portugal away and Argentina home "2026-2027" (codes `PortugalASS2627` / `ArgentinaHSS2627`, photos match the store photos already on the fichas) were retitled 2026 and added to `por-away-2026` / `arg-home-2026`. The rest of the inserts were the known reject set (Colo-Colo LS, Scotland KE4085, Marley 10, FJH-only 26/27, Barça LS away, Ajax jacket ficha, black OM training, Germany third "2026", ForumSport Barça/PSG, Sport Recife "Away 2026", PlanetFoot trainings — the Dortmund one carries a Jamaica image — and the Crystal Palace 3rd image on the home). New in the reject set: FootStore ES/FR adidas Croatia KF4683/KF4691 landing on the Nike `cro-*-2026` fichas (already on `croacia-*-202627`). Cádiz "Kombat Extra" home (no sponsor, no season) was not added. Partizan home is still 3XL only.
- Women: only the known reject set (Jamaica crop block, Inter LS training, Kobe, Messi, Liverpool/Juventus SIG ES) plus a FootStore FR Barça long-sleeve "third Strike" training on the purple `barcelona-training-women`. The pre-pass copy was restored and nothing was kept.
- eBay current: Wrexham home 26/27 (eBay ES; the same item is on IT too, so it was added once), Red Star third 25/26 (eBay FR), NYRB away 25/26 (eBay DE, processed in the follow-up commit: the DE current file was first read while DE was still mining). New ficha `almirantebrown-away-2026` (grey Retiel, same seller and sponsors as the home); its retirement alias was removed. Dropped: five items already on file under another marketplace (Blackburn, Watford, Coventry, Wrexham away, Cesena), the Hibernian $28.98 template, NYRB "motif/style (GT…)", a Dynamo "GUSEV #30" match issue, a Norwich 26/27 at 249.99, a Wrexham third "27'". GB: everything was a duplicate item or a drop class (sub-£32 Millwall/Peterborough/Watford, Norwich L/S, Watford "see comments re authenticity").
- eBay retro: 120 of 175 picks were item ids already on file. 7 new fichas (Arminia 19/20 away, U. de Chile 2015 home, Leicester 1994 home, Norwich 18/19 away, Birmingham 24/25 away Undefeated white, Valladolid 20/21 home, Metz 03/04 away). 11 retired alias-key fichas were re-created with genuine listings and their aliases removed: Coventry 10/12 away, Portsmouth 13/14 home, Dynamo Kyiv 24/25 home/away, Swansea 24/25 home, MK Dons 2017 home / 19/20 third, Birmingham 12/13 away, Red Star 24/25 home, Valladolid 24/25 home, NYCFC 23/24 home. 11 merges. The LAFC "20/21" away was merged and then removed and blocklisted in the follow-up, because its photo is the same as the line already on `lafc-retro-2020-away`. Dropped: same photo as the ficha (Hearts 24/25, NYRB 10/11, Seattle 24/25), sponsorless Huddersfield ×2 and Hull 24/25, a Seattle "etwa 2018" with Xbox vs the Zulily ficha, a Sampdoria ERG sponsor patch, signed or printed shirts (Hull, Dempsey, Mahrez, Chilwell, Vardy, Yebda), long sleeves.
- `ebay_gb_retro.py`: 3 inserted, 1 kept (Birmingham 24/25 away). Removed: a Leicester "1994 … Retro Shirt" that is a modern reproduction (different collar, "LCFC" print) and the Valladolid 24/25 GB line, whose photo is the same as the eBay DE line. 39 rejected item ids blocklisted. Totals: 19 new fichas (6665 -> 6684), 17 offers. Reebok DE gave 0 picks because its feed only has kids/women's shirt rows now. The stadium resolver's only real miss, Superbet Arena-Giulești, went into `venue_city_overrides.json` (Bucharest).
- GTIN 29946 of 46944. Colours 7 new. Price drops 1124; Telegram posted 10 (ipv4first NODE_OPTIONS).

## Daily pass (2026-12-22)

eBay rotation ES, US, IT, then FR, DE, GB (day-of-year 356 mod 3 = 2). The scan started at 06:33 UTC, so CSV/Rakuten/women/tickets went first and the six-marketplace chain was gated on 08:01 UTC (one detached job, polled in the foreground). All six ran with no 429s and finished by 08:26 UTC: ES closed cycle 4 (4 teams), US 40/412 cycle 8, IT started cycle 5 (20/412), FR closed cycle 1 (16 teams), DE 400/412 cycle 1, GB 40/51 cycle 21. `ebay_gb_retro.py`: 0 single-store retro fichas left to review, nothing inserted. Rakuten BR 5 feeds re-downloaded (rc=18 as usual; `gzip -t` + `TRL|` OK). **Pro:Direct ES/UK skipped** (files from 12-20, the morning fetch got 429 again). ForumSport and DeporteOutlet downloaded OK today; `FORUMSPORT_jerseys.csv` rebuilt (4 types, 1507 rows). Soicos skipped (no claude-in-chrome tool): **7 days without a refresh, so the Nike CL/AR and Puma AR offers go dark now.** Boots / gear not re-run (no FAIL/WARNING). Tickets: 8 new / 5 dropped, 1800 events, Gigsberg 1491; new override `RAMS Esenler Erokspor Stadyumu` -> Istanbul.

- **Bug in the nightly helper (`/tmp/fcNN/mine_csv.sh`, fixed in `/tmp/fc22/mine_csv.sh`), present since at least 12-21: Reebok DE, Reebok UK and Umbro UK were never mined.** The helper passed `$P/$2.json` unquoted, so a store name with a space split into two arguments, every pick.py column shifted by one and the run silently wrote `picks/Reebok` / `picks/Umbro` with 0 picks (the "27 files instead of 28" and the missing `== Reebok` section were the only symptoms). Quote the output path. Re-mined: Reebok DE 0 picks (kids/women only), Reebok UK 2 offers already on file, Umbro UK 14 on file + 4 conflicts.
- CSV feeds: new `rangers-fourth-202627` (Umbro UK, MPN PSM01135RFC; the feed description says "Official Rangers FC 2026/27 Fourth Shirt", sky blue/black quarters — umbro.co.uk still answers every non-browser fetch with a Cloudflare challenge, curl gets a Cloudflare challenge, but the same image through `images.weserv.nl` (the colour extractor's route) shows the sky-blue/black quartered Unibet shirt; the 12-15 note already said to add it). New `boca-fourth-202627` (AdidasCL + AdidasMX): **the 12-15 rejection no longer holds** — today's image is KC1574, crew neck, centred crest, no shoulder stripes, clearly not the 26/27 home KB4380 nor the authentic home KB4376 (both V-neck, three yellow shoulder stripes). Offers: AdidasMX Algeria home (JN4457) and Jamaica pre-match (KA1905), SIG ES Benfica away 26/27 (KM2275), all matching codes already on the fichas. The rest of the insert list was the known reject set, unchanged from 12-21. Umbro Athletico Paranaense / Santos "2025" conflicts are lines already on the 25/26 fichas.
- Women: kept Atlético away 26/27 (FootStore ES/FR, II1553-010, black like the FE line) and AdidasCO Real Madrid third 25/26 (JN8908, `Fashion:suitable_for` Female). Known rejects again (Jamaica crop block, Inter LS training, Kobe, Messi, Liverpool/Juventus SIG ES); every other women's line was restored from the pre-pass copy.
- eBay current: new `leeds-third-202627` (GB, adidas KF1996, black with Red Bull, hanger photo; retirement alias to 25/26 removed) and `bournemouth-goalkeeper-202627` (GB, light-blue Hummel; Bournemouth 26/27 is Hummel). Dropped: Hannover / Blackburn (item ids already on file), Forest "Murillo" print, a grey Sampdoria training on the blue ficha, the $28.98 Hertha template, sub-£32 Aston Villa training.
- eBay retro: 112 of 146 picks were item ids already on file. 7 new fichas: Magdeburg 24/25 away, Jahn Regensburg 23/24 home, Beerschot 22/23 home (alias to 2008/09 removed), Monza 23/24 third and 24/25 away, Hearts 13/14 home and 19/20 away. `sampdoria-retro-2010-home` was created and then removed in the follow-up (sponsorless Kappa 301GNK0, single-year label: 09/10 vs 10/11 unverifiable) and blocklisted. Merges: Hertha 19/20 away (US), LAFC 23/24 away (DE). Dropped: same photo as the ficha (Holstein Kiel 18/19, Leicester 18/19, Cesena 18/19 third, Salzburg 24/25), Hertha $28.98 templates, Sampdoria ERG sponsor patches (FR and DE), +2.78 Portsmouth seller, multi-size Reading 12/13, Bochum third at $160+40, prints/signed/player-issue titles. The DE copy of the Sampdoria 2010 listing (same seller) was not added. 23 item ids blocklisted. NB: `ebay_gb_retro.py` ran before these fichas existed; tomorrow's run looks them up.
- GTIN 29271 of 46233. Colours 13 new. Price drops 1088; Telegram posted 10 (ipv4first NODE_OPTIONS).

## Daily pass (2026-12-23)

eBay rotation US, IT, ES, then FR, DE, GB (day-of-year 357 mod 3 = 0). The scan started at 06:33 UTC with 1190 Browse calls left (reset 08:00 UTC), so CSV/Rakuten/women/tickets went first and the six-marketplace chain was gated on 08:01 UTC (one detached job, polled in the foreground). All six ran with no 429s and finished by 08:28 UTC: US 60/412 cycle 8, IT 40/412 cycle 5, ES closed cycle 4 and started cycle 5 (20/412), FR closed cycle 1 and started cycle 2 (20/412), DE closed cycle 1 (12 teams), GB closed cycle 21 (11 teams). Rakuten BR 5 feeds re-downloaded (rc=18 as usual; `gzip -t` + `TRL|` OK). **Pro:Direct ES/UK skipped** (files from 12-20, the morning fetch got 429 again). `FORUMSPORT_jerseys.csv` rebuilt (4 types, 1521 rows). Soicos skipped (no claude-in-chrome); `SOICOS_VERIFIED` is 2026-12-22, so nothing is expired. Boots / gear not re-run (32/32 feeds OK, no FAIL/WARNING). Tickets: 24 new / 24 dropped, 1800 events, Gigsberg 1485; the only real venue miss, Arena Pernambuco, went into `venue_city_overrides.json` (Recife).

- **ForumSport gives every Barça 26/27 row the same `product_name`** ("Nike barcelona 26/27 primera equipacion camiseta de fútbol oficiales"): the men's Stadium II1872, the women's II2724, the Strike drill top II3253, the travel polo, the pre-match top. `pick.py` groups by title, so the pick took II1872's price with another row's link and image (yesterday the women's, today the drill top), which is why "ForumSport Barça" sat in the reject set for days. The II1872 offer was built by hand from its own rows (`mpn` filter) and added to `barcelona-home-202627`. The same check on the other ForumSport inserts: Germany third is KS5261 (same code as BSTN/PlanetFoot on `alemania-third-202526`), added. PSG training II2279 stays out, because `psg-training-202627` already mixes three different shirts (pink Energy IO3451, purple, black). **Open:** the FootStore ES/FR and SIG FR lines on `alemania-third-202526` are the KR0946 *fan T-shirt*, not the jersey.
- CSV feeds: the only new key was the FJH "Newcastle x Alan Shearer 26/27 Pre-Match" (FJH-only special edition, dropped). Kept Crystal Palace third 26/27 from FootStore FR + SIG FR (Macron 600153300001, the "Eagle Wings" lightning stripes, same as the eBay photo on the ficha). Dropped the SIG ES OM training 786414 (slate/lavender vs the blue ficha, as on 12-18) and the SIG ES Nice third "Manga Larga". The rest was the known reject set.
- Women: only the known reject set (Jamaica crop block, Inter LS training block, Juventus/Liverpool SIG ES, Messi, Kobe) plus ~200 `Replaced` swaps. The post-CSV copy was restored and nothing was kept.
- eBay current: new `piacenza-home-202627` (DE, EYE Sport). `sunderland-goalkeeper-202627` was re-created (GB, yellow Hummel; retired on 12-22). Offers: Kaizer Chiefs home 26/27 (US) and Wrexham home 25/26 (DE). Dropped: the $28.98 "JERSEY" templates (Yokohama home, Dinamo Zagreb), a sponsorless Palermo away, an Al Hilal youth listing with the same photo as the kids ficha, and **every eBay FR current pick** (the +2.78 seller ×7; PSG at 16-20 EUR; OM multi-size lots; a Zabarnyi player issue; a "JEFE x Paris FC ... Flocage et taille en DM" made-to-order listing). GB: everything under £32, Cwmbran Celtic under `celtic`, the West Ham LS away and Coventry "Championship Win" were dropped; the ≥£32 picks were on fichas that already have eBay GB.
- eBay retro: 22 new fichas, 10 of them re-created from retired aliases (Perugia 22/23 away, Dinamo Zagreb 24/25 home, Numancia 06/07 home, Kaizer Chiefs 2021 home, Ingolstadt 24/25 home, Blackburn 24/25 third, MK Dons 19/20 and 17/18 third, Coventry 23/24 third, Dynamo Kyiv 24/25 away). The other 12: Palermo 24/25 third, Numancia 24/25 away, Al Hilal 22/23 third, OM 01/02 home, Nantes 00/01 away, Coventry 00/01, 09/10 and 21/22 home and 22/23 third, Wrexham 23/24 home, Hearts 10/11 home and 11/12 away. 4 merges (PSG 19/20 home, OM 11/12 home, Lens 09/10 home, Coventry 19/20 away). Dropped: the "JERSEY ... Retro" reproductions, long sleeves (Perugia 03/04, MK Dons 14/15, OM 92/93, Hearts 18/19), prints/signed, the +2.78 FR seller, PSG 03/04 and 04/05 homes (the same Thomson shirt under two labels), a Yokohama 2023 third whose photo is a phone screenshot, a €30 Leicester 23/24 third (generic title, render), and same-photo cross-listings (Brugge third, Dynamo 24/25 home).
- `ebay_gb_retro.py`: 6 inserted, 2 kept (Coventry 22/23 third, Wrexham 23/24 home). The other 4 (Hearts 19/20 away and 10/11 home, Monza 23/24 third, Jahn Regensburg 23/24) used the same photo as the line already on the ficha. 71 rejected item ids blocklisted (item ids already on file were left out, because the blocklist applies retroactively). Totals: 6680 -> 6704 fichas.
- GTIN 29161 of 46253. Colours 28 new. Price drops 1191; Telegram posted 10 (ipv4first NODE_OPTIONS).
- **Follow-up (same pass): price outliers removed.** Following the 10-2x precedent (J-League "2026/27" homes from a Japan-import seller at 160-196 EUR skipped as outliers), these were removed after being applied: `urawareds-home-2026` ($268.99), `yokohamafmarinos-away-2026` ($291.99) and `kashimaantlers-home-202627` ($225, render photo, "Multiple Sizes"), whose retirement aliases were restored. Also removed: `kashimaantlers-retro-2021-third` ($298+30), `coventry-retro-199798-home` (€272.59 sealed) and the €280 eBay DE line on `wrexham-retro-202324-home` (the £63 GB line stays). 6 item ids blocklisted. `track_price_drops.mts` was re-run once. The hand-built ForumSport II1872 line is safe from tomorrow's refresh: `refresh_offers.py` keys each offer by its own `aw_product_id`/link and groups by `merchant_deep_link`, which is unique per product code.

## Daily pass (2026-12-24)

eBay rotation IT, ES, US, then FR, DE, GB (day-of-year 358 mod 3 = 1). /tmp had been wiped by a reboot, so the nightly helpers were rebuilt in `/tmp/fc24` (`mine_csv.sh`, `ins.sh` = `refresh.py --insert-only` per store, `ebay_proc.py` = item-id dedupe + split of current/kids/retro into new vs existing + alias flags, `sheet.cjs` = sharp contact sheet, because Python has no PIL here). `ebay_mine_cycle.py` refuses to run before the 08:00 UTC quota window flips (`quota_window`), so CSV/Rakuten/women/tickets went first and the chain ran 08:01-08:34 UTC, all six with 20 teams and no 429s: IT 60/412 and ES 40/412 cycle 5, US 80/412 cycle 8, FR 40/412 cycle 2, **DE closed cycle 1 and started cycle 2 on the Bundesliga clubs (186 retro picks in one batch)**, GB closed cycle 21. Rakuten BR 5 feeds re-downloaded (rc=18, `gzip -t` + `TRL|` OK). **Pro:Direct ES/UK skipped** (files from 12-20; the morning fetch got 429 again). `FORUMSPORT_jerseys.csv` rebuilt (4 types, 1430 rows). Soicos skipped (no claude-in-chrome; `SOICOS_VERIFIED` 2026-12-22). Boots / gear not re-run (no FAIL/WARNING). Tickets: 15 new / 16 dropped, 1799 events; every venue miss is already in the overrides.

- CSV feeds: new `lens-training-202627` (PlanetFoot, adidas KM1927 carbon/yellow; Lens is adidas in 26/27). Offers: Lille home 25/26 (FootStore ES/FR, NB MT230454), Flamengo away 2026 (PlanetFoot JM5653), Valladolid away 25/26 (SIG FR, 372847W-S02 = same shirt as the P02 on file), Frankfurt third 26/27 (FJH, photo matches KB2000). **New reject class: adidas ES/PT women's shirts in the men's picks** (`Fashion:suitable_for` = Mujer/Mulher, woman model photo): Scotland away JZ9202, Northern Ireland away JY5758, Roma away KB8709 -- `pick.py` does not read that column. Also dropped: adidas "calentamiento" (KA1906 Spain, KC1877 Ajax) landing on the *training* fichas (they are already on the prematch fichas), FJH "Atalanta" with a Napoli Lete sponsor, FJH Las Palmas x3 and Chelsea pre-match (invented designs), Inter Miami Subside "2026" on the 25/26 ficha (ficha already mixes two kits), Parma "Third" with a `Parma4th` image. The rest was the known reject set.
- Women: only the known reject set again (Jamaica crop, Inter LS training, Juve/Liverpool SIG ES, Messi, Kobe); post-CSV copy restored.
- eBay current: DE new fichas Leipzig/Werder/St. Pauli training 26/27, Stuttgart away 25/26 and third 26/27, Werder third 25/26, Köln prematch 25/26, Magdeburg away 26/27, Dortmund GK 26/27, HSV away 25/26 (gen_new_teams wrote "2026" for "2026 27"/"2026" titles; fixed to 2026/27). 7 DE offers. Kids: 6 new (`*-kids`, seasons set by hand) + BVB home/away 26/27 kids added by hand to the `-202627-kids` fichas (the `dortmund-home-kids` alias made the miner think they were new). Dropped: every J-League pick ($28.98 templates and $265-303 imports), Tijuana custom/cheap, Liga Expansión at 150-240, prints (Scherhant, Undav, Modeste, Breum), Werder "100 Jahre" special GK, Gladbach mini kit, "Herren Kinder" listings (Mainz, Stuttgart home/away), old HSV Fly Emirates kids, pink Bayern GK on the GK ficha, sponsorless Palermo.
- eBay retro: 24 new fichas (one more, Tijuana 21/22 away, collided with an existing id and was merged), 24 merges. Dropped: the **399.95/499.95 EUR + 6.99 DE seller** (dozens of Frankfurt/Leverkusen/Stuttgart/Werder/Mainz/HSV listings), prints, signed shirts, long sleeves, Werder **pins**, a BSTN Bayern *basketball* shirt, Bayern "Icon", a Werder "2009/10 Nike" (Werder wore Kappa until 2012), single-year Gladbach labels, outliers >=250, a phone-screenshot photo (Mainz), a shirt sold bundled with a T-shirt (Köln 21/22 third), a modern "LCFC" Leicester 1992 reproduction, a watermarked Freiburg photo.
- `ebay_gb_retro.py`: 10 inserted, 5 kept (Milan 23/24, USA 22/23 Vapor, Rangers 23/24, Millwall 94/95, St. Pauli 24/25 away); the Italy "(Ladies)", Rangers 22/23 LS x2, Germany 2014 "Reissue" and Norwich LS lines were removed and blocklisted.
- **Open:** 90 entries in `productAliases.ts` have a key that is ALSO a live product id (e.g. `rangers-third-202627`, `newcastle-home-202627`, `realmadrid-prematch-202627`, `gremio-home-2026`). `resolveProductId` returns the alias first, so those fichas redirect away. Only today's 14 were removed; the other 90 need a deliberate review.
- **Follow-up (same pass):** new `partizanbelgrade-home-202627` / `-away-202627` (FootStore ES, + FootStore FR / SIG FR on the away): Kappa "Kombat 2027" = 26/27 (same naming as Spezia 26/27), MaxBet sponsor, and FootStore ES now has S-XXL, so the old "3XL only" reason no longer applies. The FootStore FR/SIG FR home row is still the 25/26 3XL-only shirt. Monaco GK "Kombat Pro 2025" stays out (authentic only, season unclear). **Removed: the "MN…" eBay ES/FR seller's sponsorless Errea shirts** (ADO Den Haag 17/18 home/away fichas, Norwich 17/18 away ficha with its alias restored, Norwich 17/18 home merge line reverted); the real Norwich 17/18 kit carried LeoVegas. 4 item ids blocklisted. `lens-training-202627` was retired by the 12-15 SEO cleanup (stock was gone then), not rejected. SPORTSAFE_UK (gear-only) FAILed the line-count guard today (2351 vs 3504 lines), so gear used yesterday's file. Pre-existing: the eBay US line on `rangers-retro-202324-home` is a teal 32Red shirt, not the Unibet 23/24 home.
- GTIN 28902 of 46057. Colours 16+2 new. Price drops 1255; Telegram posted 10 (ipv4first).

## Daily pass (2026-12-25)

eBay rotation ES, US, IT, then FR, DE, GB (day-of-year 359 mod 3 = 2). The scan started at 06:35 UTC with 550 Browse calls left (reset 08:00 UTC), so CSV/Rakuten/women/tickets went first and the six-marketplace chain was gated on 08:01 UTC (one detached job, polled in the foreground). All six ran 20 teams with no 429s and finished by 08:32 UTC: ES 60/412 and IT 80/412 cycle 5, US 100/412 cycle 8, FR 60/412 and DE 40/412 cycle 2, GB 40/51 cycle 22. Rakuten BR 5 feeds re-downloaded (rc=18, `gzip -t` + `TRL|` OK). **Pro:Direct ES/UK skipped** (files from 12-20; HTTP 429 again, 5 days now). **SPORTSAFE_UK (gear) FAILed the line-count guard twice** (2351 vs 3504 lines, the same count as 12-24: looks like a real shrink, needs a human decision). `FORUMSPORT_jerseys.csv` rebuilt (4 types, 1832 rows). Soicos skipped (no claude-in-chrome; 3 days since the last refresh). Boots / gear not re-run. Tickets: 13 new / 13 dropped, 1799 events, Gigsberg 1486; no new venue without a city.

- CSV feeds: 0 new fichas, every NEW/CONFLICT was the known set. 2 ForumSport offers placed by hand because `refresh.py` skipped them as ambiguous: Senegal pre-match 777171 on `senegal-prematch-2025` and Portugal pre-match 784788-37 (red/green) on `portugal-prematch-202526`, which had no offers. **ForumSport "Manchester United 26/27 primera equipacion" at 68.99 is KC4794, the WOMEN's shirt** (FootStore FR titles the same code "Femme"); the men's row under the same product name is KA6868 (authentic, XXL only). Not added. It is the same shared-title problem as the Barça rows on 12-23: check the `mpn`. adidas PT Roma third C2074 is women's too (`Fashion:suitable_for`).
- Women: only the known reject set again (Jamaica crop, Inter LS training, Juve/Liverpool SIG ES, Messi, Kobe, FootStore FR Barça Strike); post-CSV copy restored.
- eBay current: new `burnley-home-202526` (GB), `nurnberg-home-202526`, `nurnberg-third-202627`, `ssvjahnregensburg-away-202627` (DE), `sportingkc-away-202627` (US). Offer: Schalke away 25/26 (DE). Kids: `ssvjahnregensburg-home-kids` / `-away-kids` (season set to 2026/27 by hand). Dropped: J-League templates and imports, Tijuana custom, Dorados at 273, sponsorless Palermo away and Watford 25/26 home, a Nürnberg "25/26" GK with the older Nürnberger sponsor, an old Gazprom Schalke kids shirt, Forest long sleeves.
- eBay retro: 9 new (Kaizer Chiefs 2021 home, Sporting KC 2022 home, Myanmar 18/19 home, Swansea 14/15 away, Hibernian 18/19 home, Cheltenham 22/23 home, U. de Chile 20/21 home, Almirante Brown 19/20 home, Watford 18/19 home) and 12 offers on existing fichas (Al Hilal, Sporting KC, Tijuana x4, Swansea x3, Hannover, Hertha, Norwich). Dropped: the DE seller of numbered shirts (+5.0 shipping, "+ Nr."), GARMAN Baggio/Pirlo prints, the sponsorless "MN…"/"B218" Errea seller again (new item ids), long sleeves, same-photo cross-listings, a Palermo "24/25" home that is the striped shirt and a Tijuana "19/20" away in a women's cut. 6 retirement aliases removed for re-created ids.
- `ebay_gb_retro.py`: 1 inserted (Cheltenham 22/23), removed: same photo as the eBay FR line. 94 rejected item ids blocklisted.
- GTIN 28537 of 45755. Colours 7 new. Price drops 1237. Totals: 6648 -> 6664 fichas.

## Daily pass (2026-12-26)

eBay rotation US, IT, ES, then FR, DE, GB (day-of-year 360 mod 3 = 0). CSV/Rakuten/women/tickets went first; the six marketplaces ran from 08:01 to 08:29 UTC in the foreground, one call each (the US call outran its 600 s limit because it included the wait for 08:01, was moved to the background by the harness and was polled to the end), 20 teams each and no 429s: US 120/412 cycle 8, IT 100/412 and ES 80/412 cycle 5, FR 80/412 and DE 60/412 cycle 2, GB closed cycle 22 (11 teams). **Pro:Direct ES/UK skipped** (files from 12-20, 429/403). ADIDAS_CO failed in the morning and was recovered; SPORTSAFE_UK failed again (2351 vs 3504 lines, gear only).

- **Gap found: `pick.py` keeps one title per (team, kit) and store**, so a store that still sells 25/26 hides its 26/27 (and the other way round), and offers of kits already on file are lost too. Two new scripts cover it, both run by hand (not wired into any job):
  - `attach_by_code.py`: replaced on 2026-12-29 by `attach_feeds.py` (nightly, see the end of this file).
  - `missing_seasons.py`: only lists feed shirts whose team + kit + season has no ficha. Review by photo. Known noise: Subside titles national teams "2026-2027" (ours are "2026"), the Nice/Partizan 3XL rows, Fiorentina/Spezia third "2026" (= 26/27, on file), Umbro UK "2025" (= 25/26, on file).
- CSV feeds, 18 new fichas: Hoffenheim, Guingamp and Internacional home 25/26, Liverpool GK third 25/26, Internacional and Metz third 25/26, Spain away 2025, São Paulo, Clermont, Ipswich and Santos home 26/27, Clermont, Ipswich and Tigres third 26/27, ES Tunis and Internacional away 26/27, Club América GK 25/26 (JN8623), Jamaica home women (KB3390; today's photo is full length). Plus 19 Subside offers and one InterStore offer.
- Women: only Jamaica kept, the rest was the known reject set.
- eBay current: new Orlando Pirates away 26/27 (US), Huddersfield home 25/26 (DE), Sunderland GK 26/27 (GB). Offers: Curaçao home, Ipswich home 26/27 (US), Hibernian away 25/26 (DE). Dropped: $28.98 templates, J-League imports at 250+, Tijuana at 33, the back-print Millwall, Coventry away under £32, Peterborough (same photos as the GB lines), a Montserrat adidas template with a crest.
- eBay retro: 8 new (St. Louis City 2023 away, Pumas 17/18 away and 23/24 third, San Jose 14/15 home, Ipswich 10/11 away, Grulla Morioka 2024 away, Swansea 19/20 home, Wycombe 23/24 away), 2 offers (Pumas 22/23 away, Orlando Pirates 23/24 away). Dropped: the numbered Errea/Macron seller (+16.9 shipping), long sleeves, signed and printed shirts, AEK 90s remakes, 5XL-only shirts (the site has no 5XL), the Italian seller's Cuba/Gambia shirts (unverifiable), a Rotherham "2018-20" with another sponsor than the 18/19 on file. **When eBay exposes no size the miner writes M,L**: read the size in the title (3XL and XL fixed by hand today).
- `ebay_gb_retro.py`: 0 inserted. 48 rejected item ids blocklisted. `wycombe` added to `teamMeta.ts` (efl).
- GTIN 28772 of 45962. Colours 20 new. Price drops 1340; Telegram posted 10 price drops and 0 "new shirt" posts (they are only announced from the day after they first appear). Totals: 6633 -> 6662 fichas.

## Daily pass (2026-12-27)

eBay rotation IT, ES, US, then FR, DE, GB (day-of-year 361 mod 3 = 1). CSV/Rakuten/women/tickets went first; the six marketplaces ran 08:01-08:26 UTC in the foreground, no 429s: IT 120/412 and ES 100/412 cycle 5, US 140/412 cycle 8, FR 100/412 and DE 80/412 cycle 2, GB closed cycle 22 (1 team). **Pro:Direct ES/UK skipped** (files from 12-20, 429; their offers are hidden since today). SPORTSAFE_UK failed the line-count guard again (2351 vs 3504 lines, gear only). Soicos skipped (no claude-in-chrome, 5 days since the last refresh). Boots / gear not re-run. Tickets: 0 new / 20 dropped, 1784 events.

- **Women's `season_conflict` list was never reviewed and hides real shirts**: `apply_women.py` skips a pick when the women's ficha on file is another season. New: Arsenal and Man Utd home 25/26, Germany/Spain/Italy away 2025 (Women's Euro), Chelsea pre-match 26/27 (all `*-women`). Drop from the same list: FootStore/SIG "Women's Euro 2025" (JF2605 / JF0604, `gender` = male), Bayern "Equipo femenino" (KPC49, Hombre), "France 2026/27 femme" on SIG FR (**volleyball**, Errea + MAIF), Croatia KF4672 (already on the 26/27 ficha).
- CSV feeds: new `chequia-home-202627` / `-away-202627` (adidas KN4064 / KN4061: adidas replaced Puma in September 2026, so Subside's "2026-2027" is real here, unlike the WC26 kits) and `paisesbajos-prematch-2026`. Offers: Brazil away and Germany third (Subside), Flamengo away and Spain 2-star home (PlanetFoot), Barça away 25/26 authentic (FootStore ES), Salzburg home 26/27 (SIG FR, `attach_by_code.py`).
- **Fixed: Clermont 25/26 rows had ended up on the 26/27 fichas** (12-26 `dedupe_same_url`: one listing on two fichas). Kappa 322D8YW / 322E81W are 25/26 whatever the title says ("2026"); 322B3SW / 322B3UW are 26/27. Home 25/26 is now `clermontfoot-home-202526`.
- Shop Real Betis has an empty `size` column: mine it with `pick_no_size.py` on the in-stock rows (`pick.py` gives 0 picks). Nothing new.
- eBay: 9 new fichas (Ipswich 23/24 third, 1860 21/22 home, Minnesota 15/16 home, Cagliari 24/25 home and 23/24 away, Dinamo Zagreb third 25/26, Kaizer Chiefs home 25/26, Heerenveen 13/14 away, Wycombe GK 25/26) and 10 offers. Dropped: $28.98 templates, the +16.9 Errea seller (including UAE's **Al Hilal United** under `alhilal`), Garman/Baggio prints, long sleeves, 1860 and Basel at 170-250, a Pumas home at 45 EUR photographed at a market stall. 64 item ids blocklisted.
- `ebay_gb_retro.py`: 2 inserted, both kept (Ipswich 23/24 third, 1860 21/22 home).
- GTIN 28524 of 44935. Colours 16 new. Price drops 1301 (adidas winter sale).

## Daily pass (2026-12-28)

eBay rotation ES, US, IT, then FR, DE, GB (day-of-year 362 mod 3 = 2). CSV/Rakuten/women/kids/tickets went first; the six marketplaces ran 08:01-08:32 UTC in the foreground, 20 teams each and no 429s: ES 120/412 and IT 140/412 cycle 5, US 160/412 cycle 8, FR 120/412 and DE 100/412 cycle 2, GB 20/52 cycle 23. **Pro:Direct ES/UK skipped** (files from 12-20, 429/403; offers hidden). SPORTSAFE_UK failed the line-count guard again, also on a retry (2351 vs 3504 lines, gear only). Soicos skipped (no claude-in-chrome, 6 days since the last refresh: its offers go dark on 12-29). Boots / gear not re-run. Tickets: 4 new / 7 dropped, 1781 events.

- **The kids pass over the CSV feeds had not been run since 12-11** (it was in no nightly step). New `kids_triage.py <out_dir>` runs `mine_kids_awin.py` on the 10 stores and lists only what is missing: HIT (same manufacturer code, store missing: safe), MIRAR (another colour or season: compare photos), NEW. Run it **twice, plain and with `--season=2025`**, after `FORUMSPORT_jerseys.csv` is rebuilt; it writes nothing to products.ts. Today: 56 new kids fichas and about 105 offers. Dropped: half-zip training tops, "Camiseta corta" rows that are shorts (Ajax KC1671, Roma LC7644), **"France 2026/27 enfant" by adidas with Caisse d'Epargne = handball** (KG7513 / KG7528 / JY1227), ForumSport "Mexico primera" kids (photo is the white away). FootStore/SIG title South Africa KY2221 (yellow) "away"; it is the home (adidas PT), KY2224 green is the away.
- CSV feeds, adults: 0 new fichas. 31 offers: 7 home/away (Celta and Betis home 26/27, Bayern/Liverpool/Man Utd 25/26 via `attach_by_code.py`) and 24 training/pre-match by exact manufacturer code, which `attach_by_code.py` leaves out: adidas ES/PT call the pre-match shirt "calentamiento" / "Aquecimento", so the title type never matches the ficha. Fichas that mix shirts (Arsenal and Milan training 26/27, Bayern pre-match 26/27) were left alone.
- Women: only the known reject set (plus FootStore/SIG "Women's Euro 2025" Germany/Italy, which are men's cuts); nothing kept.
- eBay: 38 new fichas (8 current: Bolivia home, Honduras away/third, Guatemala and Czechia pre-match 2026, Bulgaria home 25/26, Minnesota home 2026, Millwall GK 26/27; 3 kids: Canada home/third, El Salvador home; 27 retro, 10 of them Honduras) and 7 offers. Dropped: $28.98 templates, J-League and 1860 imports at 215-285, Schalke 26/27 at 150+32, prints (Lincoln, Broja, Kvaratskhelia, Dzeko, Hagi), Cerro Porteno under `paraguay`, a Portugal Ronaldo shirt under `eslovenia`, El Salvador long sleeves, the +16.9 Errea/Macron seller. 63 item ids blocklisted.
- `ebay_gb_retro.py`: 5 fichas looked up, 0 inserted.
- **Correction to the 12-24 note**: the 87 live ids that are also alias keys do NOT redirect away (the ones tried on the live site answer 200; the page looks up the live ficha first). Only `resolveProductId` in `FavoritesContext` follows the alias, so a favourite could move to another ficha. Not touched.
- GTIN 28982 of 45391. Colours 56 new. Price drops 1406; Telegram posted 10. Totals: 6648 -> 6742 fichas.

## Argentine stores and no-commission gear (2026-12-28)

- `vtex_ar_feed.py` lists each store instead of asking code by code: Newsport and Open Sports (VTEX), Dexter and Stock Center (listing pages, product page only for our codes; `/on/demandware.store` is disallowed and never used), River and Boca. Always send `O=OrderByNameASC`: without a fixed order the pages overlap and products get lost.
- Boot sizes there are Argentine, not EU, and each brand has its own table (`AR_TO_EU`, measured by EAN against FutbolEmotion, adidas ES and Forum Sport). A brand without a table gets no sizes and no offer.
- `attach_nocommission.py --gear` also covers balls, apparel and training. Their codes live in `scripts/gear-mining/gear_mpns.json` (written by update_gtins.py), outside `src/` so the site never bundles them.
- `futbolmania_feed.py` stops at 190 min (the cron kills it at 210), writes what it read and keeps the rest with its own date (`seen`); the next run starts with the oldest.

## Daily pass (2026-12-29)

eBay rotation US, IT, ES, then FR, DE, GB (day-of-year 363 mod 3 = 0). CSV/Rakuten/women/kids/tickets went first; the six marketplaces ran 08:17-09:52 UTC, 20 teams each and no 429s: US 180/412 cycle 8, IT 160/412 and ES 140/412 cycle 5, FR 140/412 and DE 120/412 cycle 2, GB 40/52 cycle 23. eBay answered slowly today (read timeouts, US took 26 min). **A `timeout 580` wrapper killed the first US run after ~9 min: `ebay_mine_cycle.py` only saves its state at the end, so those calls were wasted.** Run the chain detached without a timeout and poll it in the same turn. **Pro:Direct ES/UK skipped** (files from 12-20, 429; offers hidden). Soicos skipped (no claude-in-chrome): Nike CL and Nike AR are at 7 days without a refresh and go dark now; Puma AR is at 1 day. Tickets: 1791 events, Gigsberg 1475.

- `refresh_boots.py` was re-run because of the morning FutbolEmotion warning, and its own download failed again (IncompleteRead). **The warning is harmless when `download_feeds.py` says `OK futbolemotion_feed`**: the "snapshot anterior" is that same file, downloaded minutes earlier. Re-run result: 5 new, 2 dropped, 3 price changes; `attach_nocommission.py --gear --apply` has to follow it, because the rebuild drops the Futbolmania/Unisport boots.
- CSV feeds: new `juventus-goalkeeper-home-202627` (orange KB8818; its two lines were sitting on the green away GK ficha, plus SIG ES). Offers: Las Palmas home (SIG ES/FR), Betis home (SIG ES), Chelsea GK II1908 (FootStore FR), Juventus training JN7454 (FootStore ES, SIG ES). Women: new `chile-home-women` (AdidasCL KH1019), the rest was the known reject set. Kids: 14 HIT offers from `kids_triage.py`, stores missing from yesterday's new fichas; every MIRAR/NEW row was a known reject or a half-zip top.
- eBay: 18 new fichas (Thailand training, Uruguay away kids, Portugal away 2025 kids, Honduras home and Finland away 2026, Aberdeen third, Burnley home and Fulham GK 25/26, Aston Villa GK 26/27, 9 retro) and 23 offers. The eBay IT line for the Portugal 2025 youth shirt (779212-04) moved off `portugal-away-kids` (the 2026 one). Removed from `eslovenia-away-2026`: a $28.98 template showing a white shirt (the away is blue). Dropped: the $54.99 "Name #N ... Retro" reproduction seller, $28.98 templates, clubs under countries (PSG, Vasco, River, Real Madrid, Djoliba), signed and long-sleeve shirts, the +16.9 Errea/Macron seller, the +2.78 FR seller. 119 item ids blocklisted.
- **Open:** `finlandia-home-2026` has one eBay ES line (white with a blue centre stripe), but eBay IT sells Nike IO4561-100 as the 2026 home with a plain front and blue sleeve bands. One of the two is not the 2026 home; the IT line was not added.
- `ebay_gb_retro.py`: 2 inserted, both kept (Spain 2016 home, Malta 22/23 home).
- GTIN 29010 of 45431. Colours 10 new. Price drops 1419; Telegram posted 10. The price archive grew by 25830 lines: one or more stores moved everything +3 % today, undoing the -3 % of 12-27. Totals: 6726 -> 6746 fichas.
- **Same-listing eBay prices**: `ebay_proc.py` discards picks whose item id is already on file, so their new price was being lost (no entry since 12-12 mentions patching them). 68 lines patched in place today by item id + store label (ES 37, GB 11, IT 10, US 9, DE 1). Do it every night, before `track_price_drops.mts`.
- **Follow-up:** `inglaterra-retro-201012-away` was a twin of `inglaterra-retro-2010-away` and was merged into it: a neighbour check by end year (2012) misses the ficha keyed by start year (2010). Check both ends of a range.

## Daily pass (2026-12-30)

eBay rotation IT, ES, US, then FR, DE, GB (day-of-year 364 mod 3 = 1). No 429s: IT 180/412 and ES 160/412 cycle 5, US 200/412 cycle 8, FR 160/412 and DE 140/412 cycle 2, GB 52/52 (closes cycle 23). Pro:Direct skipped (files from 12-20, store answers 429/403) and Soicos too (no Chrome in the headless run; Nike CL/AR 1 day old, Puma AR 2 days).

- CSV feeds, 11 new fichas: `tunez-home-2026` and `tunez-away-2026` (Kombat 34255VW/34255SW, the World Cup kits, were sitting on the 25/26 fichas, which keep 322237W/322238W), `nice-away-202526`, `estunis-training-202526`, `udechile-home-2026`, `udechile-home-kids`, `brentford-home-202627` and four women's (`frankfurt-third-women`, `colocolo-home-women`, `tigresuanl-away-202526-women`, `bayern-away-202526-women`). Two Clermont 322E81W lines moved off `third-202627` to `clermontfoot-third-2026`.
- **A two-year season is not a typo**: Subside sells the Brentford home as "2026-2028" (Joma T810601D0101) and it had been skipped for that. File it under the first season.
- **Closes the open Finland point of 12-29**: Nike IO4561-100 (white, blue shoulder/sleeve blocks) is the 2026 home (footyheadlines, nike.com). The centre-stripe shirt and the mythological blue one are the **2025** kits -> `finlandia-home-2025`, `finlandia-away-2025`; `finlandia-away-2026` is now an alias.
- eBay: 41 new fichas and 52 offers (IT 6+18, ES 8+6, US 19+25, FR 2+1, DE 3+2, GB 3+0). 192 rejected item ids went to `manual_exclusions.py`. Prices patched in place on 90 lines.
- `ebay_gb_retro.py`: 2 inserted, both removed and blocklisted (a Villa shirt from another season; a Barcelona "ETO'O" that was a **trading card**: open the photo of every insert).
- The eBay US line of the 23/24 Barcelona third (Yamal 27, item 800784007567) moved off `barcelona-retro-202223-third`, where it sat while its own ficha did not exist.
- 3704 aliases point to an id that no longer exists (same number before today). Not an outage: checked on the live site, those URLs answer 308 to the team page instead of the closest ficha.
- Tickets 1790 (14 new, 15 dropped). GTIN 32034 of 48897. Colours 29 new. Price drops 1514; Telegram posted 10. Totals: 6716 -> 6769 fichas.

## 2026-12-29 -- offers by exact code from the feeds we already have

- **`attach_feeds.py`** (nightly in `daily_refresh.sh`, before `refresh_offers.py`): hangs every in-stock jersey of 14 approved feeds on the ficha that already has the same EAN or manufacturer code (adult, women, kids, training, goalkeeper). ~850 offers on day one. Skips: codes in several fichas, another season/kit/team in the title, titles that do not name the team (plain Tiro/Academy shirts share the code), kids sizes on adult fichas and prices over 1.7x the median.
- **Futbol Factory** (TradeTracker 32066, 3.5 %): its feed has no sizes or stock. `futbolfactory_feed.py` reads both from the store's public assistant endpoint (`/.well-known/ai-catalog.json` -> `api.futbolfactory.es/api/es/mcp`, no account, read-only, 60 requests/min; we use 50) into `~/fc-data/feeds/FUTBOLFACTORY_STOCK.json`. The website itself answers 403 to bots: do not fetch it. Snapshot older than 4 days = offers are not refreshed (gear keeps yesterday's, boots drop them, never read as sold out). Kids products also use XS-XL: `ages()` turns "EDAD 6-7A" into "6-7". Shipping: 4.50 EUR mainland Spain, free from 60.
- **adidas ES clothing** in `gear-mining/mine_gear.py` (adult, sport "Fútbol"). Its `mpn` column is internal; the real code is `merchant_product_id` before the dash.
- **Same EAN only** (`attach_by_ean` in `mine_gear.py`): ForumSport team wear filed under "ropa deportiva" and PlanetFoot club clothing add an offer to an existing ficha, never a new one.
- **Sporting** and **Sportotal** (Argentina, no commission, `vtex_ar_feed.py`): Sporting's robots.txt forbids `/api/`, so it is read from its sitemap plus the product pages whose URL carries one of our codes (~200/night). Sportotal allows the VTEX search but not `O=`. Both use the same Argentine boot sizes as Newsport (Sporting checked by barcode, Sportotal by its size range). Free shipping from $159,999; the cost below that is not published. Checked and useless (no code matches): Megasports, Ferreira Sport, Moov. Shopify stores (Kelme, Hummel, Castore, Betis) answer 429 to bots: leave them.
- **Gear guard**: `refresh_gear.py` no longer compares line counts (download_feeds.py already rejects cut files). That second guard froze DeporteOutlet's gear prices from 12-21 to 12-29.
- **Sportsafe UK** renamed the category "Football Accessories" to "Football".

## Camisetas de entrenamiento y prepartido: una ficha por código (2026-12-30)

Cada club saca varias por temporada y los títulos no dicen cuál ("Camiseta de entrenamiento X 26/27"), así que
la minería por equipo + tipo juntaba colores y prendas distintas en una ficha. Se separaron a mano, con código y
foto, en 94 fichas nuevas (`{equipo}-{tipo}-{color|away|third|halfzip|manga-larga}-{temporada}`); la ficha vieja
conserva su URL. Para que no se vuelvan a mezclar:

- `refresh.py` no toca training/prematch de las tiendas con código: las cuelga `attach_feeds.py`, por código.
- `mine_futbolemotion_jerseys.py` (`other_code`) crea ficha si la que hay tiene otro código.
- `tradetracker_convert.py` agrega "Niño" al título cuando solo lo dice la URL (Futbol Factory: 30 ofertas de
  niño estaban en fichas de adulto).
- `scripts/gear-mining/check_mixed.py` cuenta cada noche las que queden (hoy 3: la tienda publica el código de otra).
- El color de la cola del id sale traducido en el título (`TAIL_WORDS`, `src/lib/seoMeta.ts`).

### Fichas nuevas por código (2026-12-30)

`attach_feeds.py` (`newcomers()`) crea la ficha cuando el código de una camiseta de entrenamiento o prepartido no
está en ninguna: 92 el primer día. Entran todas las tiendas que venden ese código. Condiciones: camiseta (no
pantalón, sudadera ni colección con licencia), código que diga el color, temporada escrita, un solo equipo y la
marca que ese equipo ya tiene esa temporada (así caen el rugby de Francia y los All Blacks). Lo dudoso se cuenta
en la línea "attach_feeds fichas nuevas" y no se crea; `-v` las lista.

- El código se apunta en `offerMpns.json` al crear (por eso está en `FILES` de `daily_refresh.sh`): sin eso, la
  noche siguiente se crearía otra vez. Comprobado: la segunda pasada crea 0.
- PlanetFoot y BSTN pegan la talla al código ("KB5772S"): `SIZE_IN_CODE` se la quita.
- "Haut" en Foot-Store FR es manga larga solo en adidas; en Nike también lo usan para la corta.
- "hay una ficha sin código que puede ser la misma": se miran por foto. Si es otra, `--sure "CÓDIGO,CÓDIGO"` la crea;
  si es la misma, se pasan sus ofertas a la ficha que ya está. Las 31 del primer día: 16 nuevas, 10 que ya estaban y 5
  que no son camiseta (`NOT_SHIRT_CODES`).
- Las ofertas de Futbol Factory no tenían código (update_gtins.py no lee ese feed): ahora se apunta aquí (297).
- "código sin color o marca desconocida" (36 el primer día): 30 fichas nuevas, 2 que ya estaban, 1 repetida y 3 camisetas
  de hincha con licencia (PlanetFoot "FC BARCELONE"/"PSG"), que no son las de entrenamiento del club y se dejan fuera.
  ForumSport manda el código de Nike/Puma sin color: solo se crean con `--sure`, tras mirar la foto.
- Nike y Castore de niño vienen en S/M/L: valen para una ficha de niño si el título lo dice (+36 ofertas de ForumSport).

## Daily pass (2026-12-31)

eBay rotation ES, US, IT, then FR, DE, GB (day-of-year 365 mod 3 = 2). No 429s, 20 teams each: ES 180/412 and IT 200/412 cycle 5, US 220/412 cycle 8, FR 180/412 and DE 160/412 cycle 2, GB 20/52 cycle 24. eBay answered slowly (08:01-09:47 UTC). Pro:Direct skipped (files from 12-20) and Soicos too (no Chrome). **Sport is Good FR: the morning download failed and Awin served the retry at ~10 KB/s, so it was stopped; that store was mined from the 12-30 file and its offers were not refreshed.** Boots / gear not re-run.

- CSV feeds: new `como-fourth-202526` (adidas x Rhude, the club's official fourth kit, 275 EUR). Offers: Boca away (AdidasCO KD1518), Tottenham home (Subside II1897), Italy women's away 2025 (AdidasCO JF0600). Not added: FootStoreES "Túnez Pro 2026/27" (34255UW, presumably the authentic version; that store is already on the ficha). Women and kids: otherwise the known reject set.
- **Crystal Palace home 26/27 had no buyable offer**: its FootStoreFR and SIG FR lines were the third shirt (600153300001), sold out, and they blocked the real home (600153340001 "Eagle S", in stock) because the store "was already there". Replaced by hand. If a ficha has only sold-out lines, check that their code is the right kit.
- eBay: 23 new fichas (Thailand home/away/third 26/27, checked against the Footy Headlines release photo; Burnley away 25/26, Millwall GK 26/27, kids France 2025 / Barcelona away / Wolves third, 15 retro) and about 60 offers. `tailandia-home-2026` / `-away-2026` aliases now point to the 26/27 fichas. Dropped after creating them: Sunderland away 25/26 at $125+20, a sponsorless Crystal Palace 24/25 render, a "25/26" Betis kids shirt that is another season, and two twins (Wolves 1998/00, Tottenham 1999/01).
- `ebay_gb_retro.py`: 3 inserted, 2 kept (the Newcastle 97/99 was Score Draw). 272 rejected item ids blocklisted. 133 same-listing prices patched.
- **`grep` in this shell is ugrep and `grep -oP '^    id: ...'` over products.ts skips a few lines**: count and dupe-check ids in Python.
- `mine_women.py` was killed for lack of memory when run next to `miss.py` (both read the 2.9 GB SIG FR file): run them one after the other.
- Telegram dropped the connection after 3 of 10. A plain re-run would start the quota again; the remaining 6 (boots and gear) were sent with `--max 6` and the shirts quota at 0. The 4th message is marked as sent but may not have gone out.
- Tickets 1781 (10 new, 19 dropped). GTIN 32680 of 49720. Colours 10 new. Price drops 1648. Totals: 6986 -> 7010 fichas.

## Daily pass (2027-01-01)

eBay rotation IT, ES, US, then FR, DE, GB (day-of-year 1 mod 3 = 1). No 429s, 20 teams each: IT 220/412 and ES 200/412 cycle 5, US 240/412 cycle 8, FR 200/412 and DE 180/412 cycle 2, GB 40/52 cycle 24. Pro:Direct skipped (files from 12-20) and Soicos too (no Chrome). Boots / gear not re-run (32/32 feeds OK). Women: only the known reject set.

- **A Bash call over 600 s goes to the background and is killed 10 minutes later.** IT, ES and US were cut that way (eBay was slow again), and `ebay_mine_cycle.py` only saved its state at the end. It now saves `done_teams` after every team (`quota_window` still only at the end, so a cut batch can be resumed: pass the number of teams left). Launch the chain with `run_in_background` and a long timeout and poll it in the same turn; a `setsid`/`nohup` launch is refused in auto mode.
- CSV feeds: new `guingamp-away-202526` (Kappa 35275BW "Neo 2026" = 25/26, like its home), `barcelona-away-202627-kids` (II1852-505) and `barcelona-goalkeeper-away-202627-kids` (IO8337-013, grey with the Kobe logo). Offer: Egypt home (Subside 783552-01). Dropped: AdidasES Roma third KB8715 (women's), FJH Las Palmas third (same set as 12-04), blank Tiro/Academy shirts that `codes.py` matches to Gimnàstic and Mallorca.
- eBay: 18 new fichas (Burnley home, Man City GK and Milan third GK 25/26, River pre-match 2026, 14 retro) and 47 offers. Removed from `acmilan-third-202526-kids`: a 24/25 third (Puma grey/mint). Dropped: FR +2.78 seller, an "England" GK that is the USA's, a Newcastle third that is Everton's, prints, long sleeves, same-photo cross-listings.
- `ebay_gb_retro.py`: 6 inserted, 4 kept (a **used** Man City "6/10" and an Inter 08/09 remake with a yellow Pirelli went out). 177 rejected item ids blocklisted. 257 same-listing prices patched.
- Tickets 1780 (4 new, 5 dropped). GTIN 32542 of 49671. Colours 13 new. Price drops 1924. Totals: 6989 -> 7010 fichas.

## Daily pass (2027-01-02)

eBay rotation ES, US, IT, then FR, DE, GB (day-of-year 2 mod 3 = 2). No 429s: ES 220/412 and IT 240/412 cycle 5, US 260/412 cycle 8, FR 220/412 and DE 200/412 cycle 2, GB 52/52 (cycle 24 finished). Pro:Direct skipped (files from 12-20) and Soicos too (no Chrome). Boots / gear not re-run (morning log OK).

- **ForumSport ES was not refreshed**: the feed came with 28,886 and then 28,987 lines against 112,321, so the line guard kept the file of 01-01 on all three tries.
- **Gap closed: Umbro UK kids' shirts had never been mined.** `kids_triage.py` now has Umbro UK, `refresh_offers.size_of` reads JS/JM/JL..., and `mine_kids_awin.py` no longer throws away "Short Sleeve Shirt" because of "short". 16 new kids' fichas (Ipswich, Rangers, West Ham, Bournemouth) and an offer on `rangers-home-kids`.
- **Open: Umbro UK women's shirts (~15, UK 8-18)** are not in: no official number-to-letter size table could be verified (umbro.co.uk answers 403 to bots). Sheffield Wednesday 26/27 has no team key.
- Other feeds: new `ipswichtown-away-202627`, `tigresuanl-third-202627-women` (KF9399), `boca-away-kids` (KB6250), `inglaterra-goalkeeper-kids`. Offers: Subside on Fiorentina and St. Pauli home 26/27, FootStore/Sport is Good ES and FR on `manutd-training-negro-kc4873-202627`.
- eBay: 22 new fichas (Gladbach third and Wrexham third 26/27, Augsburg home 25/26, 19 retro), one of them (Villa 1990/92 away) then merged into its twin `astonvilla-retro-1990-away`. Titles like "2026 27" (US seller, "Non-Marking") are parsed as 2025/26: target the 26/27 ficha by hand.
- `ebay_gb_retro.py`: 7 inserted, 5 kept (a Brazil 1998 remake and a long-sleeved custom Portugal 2010 went out). 232 rejected item ids blocklisted. 199 same-listing prices patched.
- **/tmp is a tmpfs with a per-user quota and it filled up** ("Disk quota exceeded") right when Telegram was about to start; nothing had been sent (checked on the public channel page) and the re-run posted 10. `mine_kids_awin.py` was leaking ~140 MB of CSV a night and now deletes its temp file. Still there: old `tmp*.csv`, `/tmp/tsx-cache-1000` (1.9 GB) and another session's scratchpad (2.4 GB). Workaround: `TMPDIR=~/.cache/fc-tmp TSX_DISABLE_CACHE=1`.
- The price archive grew by 33069 lines: ~16900 Awin offers moved exactly -3 % today (same swing as 12-27 / 12-28).
- Tickets 1765 (4 new, 19 dropped). GTIN 32700 of 49998. Colours 35 new. Price drops 1624. Totals: 6977 -> 7018 fichas.
