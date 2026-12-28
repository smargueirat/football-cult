# Boots mining scripts

Keeps `src/data/boots.ts` prices/tallas/fotos actualizados contra los
feeds Awin/Google-Shopping ya aprobados que tienen botas reales: adidas
ES, Sport is Good ES/FR, Foot-Store ES/FR, Decathlon Irlanda, Deporte
Outlet, Pro Soccer (USD), Gigasport DE/CH/FR, Clovis Calçados BR (BRL),
Reebok DE/UK (GBP), adidas CL (CLP),
más FutbolEmotion (TradeTracker). Reusa el
mismo cache de feeds (`/tmp/feeds/*.csv`) que el scan diario de
camisetas ya descarga -- no hace su propia descarga.

Desde el 2026-12-28 no quedan fichas aparte: FutbolEmotion emite EAN
(`GTIN`) y código de fabricante (`MPN`), y Nike CL/AR y Puma AR llevan el
código en su URL (`soicos_style`), así que todas entran en la fusión por
código. Antes 563 de las 818 botas de FutbolEmotion estaban duplicadas en
otra ficha y en Argentina no había ninguna comparación. Los 71 "legacy"
cruzados a mano y `legacy_stock.py` se eliminaron.
Las tiendas sin comisión se cuelgan después (`attach_nocommission.py --gear`);
las argentinas usan otra escala de tallas (`AR_TO_EU`, medida por EAN).

## Forum Sport (2026-10-09)

`mine_forumsport()`: hasta esta fecha solo estaban las 49 botas cruzadas a mano
en los legacy. Lee `product_type` ("fútbol > botas de futbol [niño] <terreno>",
"fútbol > botas fútbol sala [niño]"), un colorway por `parent_product_id`. El
terreno sale del código del nombre (la categoría de Forum Sport no es fiable) y
la categoría solo si el nombre no trae ninguno. Funde con las otras tiendas por
EAN (`product_GTIN`); el `mpn` solo cuenta si es estilo-color de adidas
("JQ0399") o Puma ("109121-03"): el de Nike es el estilo sin color. Primera corrida: 5.540 -> 6.068 fichas.

## Botas de niño y de fútbol sala (2026-10-09)

Hasta esta fecha se excluían; ahora entran marcadas (`classify()` / `tag()` en
`mine_boots.py`): `ageGroup: "kids"` (categoría Junior/Baby de Foot-Store y
Sport is Good, `custom_1 == "Kids"` de adidas ES, "Children's" de Decathlon,
"Ninos" de Deporte Outlet, "Infantil - Menino" de Clovis, o Jr/junior/niño en
el título) y `groundType: "IC"` (sala/futsal/indoor/salle, los códigos de suela
"IC"/"IN"/"I.C" en mayúscula estricta, "Football > Chaussures indoor", "Futsal
Shoes" de Decathlon, "Zapatillas fútbol sala" de FutbolEmotion, ground
"indoor" de Pro:Direct). Siguen fuera: rugby/americano, los patucos "Crib", la
sala de Gigasport (su categoría mezcla balonmano y voley) y el niño de
ProSoccer/Reebok/adidas CL. El id de una bota de niño lleva "-ninos" para no
quitarle el id a la adulta del mismo nombre, y `merge_by_code` nunca funde
niño con adulto. `refresh_boots.py` declara `ageGroup` en el header de
boots.ts si falta. En la web: filtro Edad (adulto por defecto) y chip IC, hubs
`/botas/ninos` y `/botas/futbol-sala`. Prueba: `python3 check_kids_futsal.py`.
Primera corrida: 3.485 -> 5.536 fichas (1.689 de niño, 690 de sala).

## Pro:Direct España y la fusión por EAN (2026-09-30)

Pro:Direct no tiene feed de afiliados: es un Shopify abierto y el enlace
directo lo monetiza Skimlinks. `prodirect_es_boots_feed.py` arma
`/tmp/feeds/PRODIRECT_ES_BOOTS.json` desde
`/collections/football-boots/products.json` (250 productos por pedido, ~45
pedidos, ~6 min; precio, talle y stock por talle). Hasta oct-2026 se pedía un
`/products/<handle>.js` por bota, pero Pro:Direct empezó a cortar con 429 y no
se refrescaba nunca. products.json no trae el EAN: se guarda por (handle,
talle) en `~/.local/state/fc-feeds/prodirect_es_boot_eans.json` y solo se pide
el `.js` de las botas con algún talle sin EAN conocido (60 por noche, 600 el
sábado con `--all`, que es la única diferencia entre los dos modos). Las
demás salen sin EAN hasta que una corrida lo llene. Todo va por curl: el
Cloudflare de la tienda da 429 a urllib de Python desde el primer pedido.
`mine_prodirect()` lo lee; envío 3,62 EUR a la UE. Prueba sin red:
`python3 check_prodirect_bulk.py`.

Cada talle de Pro:Direct, Foot-Store, Sport is Good y adidas trae su **EAN**,
y cada colorway su **código de fabricante** (Nike "FJ2586-002", adidas
"IH7161"). `merge_by_code()` (refresh_boots.py) funde en una sola ficha los
grupos que comparten cualquiera de los dos: es la misma bota exacta en otra
tienda, que es la comparación que le da sentido al sitio. Hace falta el
código además del EAN porque cada tienda solo lista los talles que tiene, y
dos tiendas con la misma bota a menudo no comparten ningún talle. Primer
caso real: FJ2586-002 a 269 EUR en Foot-Store y 90 EUR en Pro:Direct. La foto (`_image_key`) solo sirve
entre tiendas espejo; el EAN sirve entre cualquiera. Nunca junta dos
ofertas de la misma tienda. Prueba: `python3 check_merge_by_code.py`.

## Reebok DE (2026-10-05)

Awin aid 121508, feed mixto en alemán (camisetas, ropa, zapatillas) que el
scan ya baja a `/tmp/feeds/REEBOK_DE.csv`. `mine_reebok_de()` toma las filas
con "Fußballschuh" en el título (6 colorways: Sidewinder 26 Elite/Pro/League
FG, Touch TF/MG), una oferta por `parent_product_id` (= color). El
`delivery_cost` del feed es falso (siempre 0): envío medido en reebok.eu,
gratis desde 50 EUR, si no 5,99. Lo que Reebok llama Elite/League,
Pro:Direct lo llama Premier/Club: el EAN las funde igual. Se mina después de
Pro:Direct para que esas fichas conserven su id.

Reebok UK (Awin 121516, 2026-10-25): el mismo catálogo en inglés y GBP
(`REEBOK_UK.csv`, "Football Boots" en el título). `mine_reebok()` mina las dos
tiendas con la misma regla (`REEBOK_FEEDS`); UK va después de DE, así que se
funde por EAN en la ficha de DE y la ficha conserva su id. Envío igual: 5,99
GBP por debajo de 50, gratis desde 50 (el feed dice siempre 5.99).

## adidas Chile (2026-10-07)

Awin aid 79922, feed en español de Chile (`/tmp/feeds/ADIDAS_CL.csv`, una fila
por talla, precios en CLP, que el scan ya baja por la enumeración de
`AWIN_FEED_URL_*`). `mine_adidas_cl()` toma `merchant_category` "Zapatos de
Fútbol/..." con `custom_1 == "Adult"` (las de niño son "Kids") y agrupa por
estilo (= color, código de fabricante como el de adidas ES, ej. "IH7154"): por
eso se funde con adidas ES/PT por `style` en `merge_by_code()`. Trampas: el
`product_name` viene duplicado y con un bug de reemplazo de color en la segunda
mitad ("PRojoator"), se usa solo la primera mitad; las tallas son "US 8.5" /
"US H 8.5 / M 9.5" (hombre) o "US 5" (Mujer = hombre + 1.5) y se pasan a EU con
la tabla UK->EU de adidas (formato "42 2/3" como adidas ES). Envío: el feed no
trae costo y adidas.cl bloquea el fetch (WAF 403), no se pudo medir -> 0 =
"no publicado", mismo criterio que Decathlon IE/Clovis.

## Monedas reales por tienda

Todas las tiendas ES/IE/FR/DE/CH cobran en EUR. Pro Soccer cobra en USD
(su storefront real, no un EUR fabricado). Nike CL y adidas CL cobran en CLP, Nike AR
y Puma AR en ARS. Clovis Calçados BR cobra en BRL (único store de botas
en reales, mismo motivo que Pro Soccer en USD). `BootCurrency`/
`BOOT_CURRENCY_TO_EUR` en `boots.ts`/`src/lib/offerMoney.ts` siguen el
mismo patrón que `products.ts` ya usa para camisetas: el precio real de
cada oferta se muestra tal cual en su moneda nativa (nunca convertido),
la tasa a EUR es solo un número interno para poder comparar/ordenar
"más barata" entre monedas distintas.

## Clovis Calçados BR: única categoría confiable es `product_type`

Awin aid 107702 (aprobado 2026-09-23), 60 años, calzado general
brasileño -- de los 8.198 productos del feed, `category_id`/
`category_name` vienen SIEMPRE vacíos (mismo caso que Deporte Outlet/
Pro Soccer), pero `product_type` sí trae una categoría dedicada real:
`"Masculino - Chuteira"` (84 filas de las 8.198 -- el resto es
tênis/sandálias/tamancos/sapatos/bolsas/mochilas/chinelos, nada de eso
pasa el filtro). `"Infantil - Menino - Chuteira"` (71 filas, botas de
niño) se descarta a propósito, mismo criterio adulto-only del resto del
catálogo.

Dentro de esa categoría, el propio título distingue el terreno en
portugués: "Futsal"/"Indoor" (cancha techada) ya caen en
`EXCLUDE_KEYWORDS` (que ya excluía esas palabras en otros idiomas, sin
tocar la lista compartida), "Society" (césped sintético de 7, ~AG) y
"Campo" (césped natural, ~FG) son terreno real de fútbol al aire libre
-- confirmado por foto en una muestra de 8 productos distintos (Penalty,
Umbro, Topper, Dalponte, Nike): todas botas de tacos reales. 46 de las
84 filas sobreviven el filtro Futsal/Indoor. El feed no repite el mismo
modelo+color en varias filas de talla (una fila = un color ya con su
única talla en stock), así que `mine_clovis()` no agrupa por estilo como
`mine_blaz_awin` -- cada fila es directamente un producto propio.

## FutbolEmotion: feed descargado en cada corrida (desde 2026-09-21)

El feed TradeTracker es una URL pública sin login (`fid=2066871`, ~35MB,
~1 min; ver `FUTBOLEMOTION_FEED_URL` en `refresh_boots.py`).
`refresh_boots.py` lo baja solo a `/tmp/feeds/futbolemotion_feed.csv`
antes de minar; si la descarga falla o viene truncada conserva el
archivo anterior y avisa con `WARNING`. Antes era un snapshot manual del
09-12 y en 9 días se habían vendido 569 variantes de talla que seguían
publicadas. Sólo cuentan filas con `availability = in stock` y
`stock > 0` (aparecen `preorder`); una oferta sin ninguna talla adulta
con equivalencia EU se descarta.

## Stock y tallas: qué se refresca y qué no

- Feeds Awin (adidas ES, Foot-Store, Sport is Good, Decathlon, Forum
  Sport...): sólo traen filas EN STOCK, una por talla. Reconstruir cada
  noche = lo agotado sale y las tallas son las que quedan hoy.
- ProSoccer: una fila por talla ("Men Size 9.5", US) -> se agrupa por
  estilo (id sin la talla), talla US->EU con `US_TO_EU`. Sólo "Men Size":
  las "Youth/Kids" eran botas de niño.
- ProSoccer: 0 ofertas desde 2026-09-21. Su feed quedó congelado en el
  catálogo viejo (Magento): las fotos daban 404 ("No image available") y
  las fichas redirigen a Shopify con "Out of stock". `mine_prosoccer`
  sólo publica lo que coincide con `/products.json` de la tienda (foto
  real + señal de stock), así que vuelve solo si arreglan el feed.
- Fotos muertas: `drop_dead_images()` (refresh_boots.py) descarta ofertas
  cuya foto de images2.productserve.com es el placeholder de 959 bytes
  (el proxy responde 200 aunque el original dé 404/410). Cachea las
  buenas en `image_ok.json` (gitignored) -> sólo chequea URLs nuevas.
- NikeCL/NikeAR/PumaAR: sin tallas ni forma de refrescar (ver abajo);
  al filtrar por talla no aparecen.

## Nike CL / Nike AR / Puma AR: minadas a mano, sin auto-refresh

Estas 3 tiendas (aprobadas vía Soicos) están detrás de Cloudflare, que
bloquea el fetch headless que usa el resto del pipeline -- pero no a un
visitante real, así que los links funcionan igual en el sitio. Se
minaron a mano vía una sesión real de Chrome (`claude-in-chrome`),
navegando cada página de catálogo y transcribiendo nombre/precio/
terreno/imagen reales. `refresh_boots.py` las lee del `boots.ts` anterior
(`soicos_offers`) y las vuelve a fundir cada noche sin cambiarles precio
ni tallas; `soicosFresh` oculta las ofertas vencidas, no la ficha.

**Cobertura completa a la fecha de mining (2026-09-15)**: 125 productos
(41 Nike CL, 39 Nike AR, 45 Puma AR tras deduplicar variantes del mismo
modelo al precio más barato) -- se recorrió el catálogo entero de cada
tienda con paginación real (botón "Mostrar más"/"Página siguiente"
hasta que dejó de traer productos nuevos, verificado con un cursor
explícito por índice para no perder/duplicar filas), no una muestra
parcial. Raw: 113 fichas Nike CL, 86 Nike AR, 99 "resultados" Puma AR
(de los cuales 5 al final de la paginación eran zapatillas de otro
rubro -- "Zapatillas PUMA-180 Pro", "Speedcat OG" -- coladas en la
categoría de botines; descartadas por no empezar con "Botines de
fútbol/futsal/rugby" como el resto). Puma AR también tenía 2 modelos de
rugby reales bajo la misma categoría ("Avant Pro", "Avant ADP") --
excluidos igual que en el resto del pipeline.

No se auto-refrescan a diario (sin feed CSV/XML que un script pueda
leer) -- para actualizar precios o volver a ampliar cobertura si el
catálogo real de estas 3 tiendas crece, hay que repetir el mismo
proceso manual (sesión real de Chrome, recorrer la paginación completa,
extraer con `window.__nextBatch()`-estilo cursor para evitar el límite
de ~900 caracteres por respuesta de `javascript_tool`).

## Uso diario (automatizado)

```bash
python3 scripts/boots-mining/refresh_boots.py
```

Hace todo de una: mina los feeds, reconstruye `boots.ts`, reclasifica
Tier/Horma, y extrae color dominante real de fotos nuevas. Pensado para
correr todas las noches junto al scan de camisetas (ver
`scripts/daily_scan.sh`) -- sin esto, los precios de botas quedaban
congelados en lo último que se minó a mano.

Cómo funciona (por qué es seguro correrlo todas las noches sin romper
nada):

- **Ids deterministas**: cada oferta minada tiene un id
  `slugify(tienda-marca-modelo-terreno)`. Mientras la tienda siga
  vendiendo el mismo producto, el id no cambia de un día al otro -- así
  que "reconstruir todo de cero" es, en la práctica, un update in-place
  (mismo id → precio/talles/foto de hoy). Confirmado con una corrida
  real: sin cambios reales en el feed, el archivo sale byte-idéntico.
- **Nunca pisa lo de arriba del marcador**: `boots.ts` tiene una línea
  literal `// ===AUTO-GENERATED-BOOTS-BELOW===` -- todo lo de ARRIBA
  (tipos, comentario de historia) se lee del
  archivo TAL COMO ESTÁ hoy y se deja intacto; todo lo de ABAJO se
  reconstruye entero. (Antes, durante el desarrollo de este pipeline a
  mano, hubo un bug real por usar una copia estática vieja del header en
  vez de releerlo del archivo actual -- este marcador existe
  justamente para que un script automatizado no pueda repetir ese
  error.)
- **Extracción de color incremental**: `extract_boot_colors.mjs` sólo
  descarga/analiza la foto real de un id si no está ya en
  `bootDominantColors.json` de una corrida anterior -- una corrida
  nocturna sin productos nuevos no vuelve a pegarle a la red por 1600+
  fotos.
- **Tier/Horma se recalcula entero** cada vez (barato: solo texto, sin
  red) usando las reglas reales transcriptas de la planilla de
  referencia del usuario (`Comparativa_Gamas_Botines_Futbol`, pestaña
  "Matriz de Concordancia") -- ver `refresh_boots.py` para la tabla
  completa por marca.

Al final imprime un resumen: productos nuevos, productos que
desaparecieron del feed de hoy, y cuántos precios existentes cambiaron
de verdad.

## Limitación conocida: sin `inStock`

`BootOffer` no tiene un campo de stock (a diferencia de `Offer`,
camisetas). Si una tienda saca un producto del feed (agotado,
discontinuado, error puntual), sale del catálogo ese mismo día en vez
de marcarse "agotado" -- si vuelve a aparecer al día siguiente, vuelve
solo (mismo id determinista). Aceptado a propósito en vez de sumar un
campo y UI nuevos sólo para esto; si se vuelve un problema real, ahí sí
vale la pena.

## Archivos

- `mine_boots.py` — extrae del feed cache, aplica las reglas de
  exclusión reales (rugby, fútbol americano, sala/futsal/indoor
  incluyendo el código de suela "IC"/"IN", ver comentarios en el propio
  archivo para la historia de las pasadas que hizo falta). Una función
  por tienda/esquema: `mine_adidas_es`, `mine_sportisgood_awin`,
  `mine_footstore_awin`, `mine_decathlon_ie` (esquema Awin clásico),
  `mine_google_shopping_fr` (Foot-Store FR/Sport is Good FR, esquema
  Google Shopping), `mine_deporte_outlet`, `mine_prosoccer` (USD),
  `mine_gigasport` (DE/CH/FR), `mine_adidas_cl` (CL, CLP, ver sección dedicada arriba), `mine_clovis` (BR, BRL, ver sección
  dedicada arriba), `mine_futbolemotion` (TradeTracker, ver snapshot
  manual arriba).
- `refresh_boots.py` — orquesta todo el pipeline de arriba, es el único
  comando que hay que correr.
- `extract_boot_colors.mjs` — mismo pipeline de análisis de píxel real
  que `scripts/catalog-mining/extract_dominant_colors.mjs`, adaptado
  para leer `{id, imageUrl}` en vez de reparsear TypeScript.
