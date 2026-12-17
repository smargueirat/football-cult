# Ideas que nadie tiene: propuestas para aplicar (17-12-2026)

Todas salen de datos que **ya están en el repo**. Ninguna inventa datos.
Están ordenadas por relación entre impacto y esfuerzo.

| # | Idea | Datos que usa (ya existen) | Esfuerzo | Por qué nadie más lo tiene |
|---|---|---|---|---|
| 1 | ¿Compro ahora o espero? | `priceHistory.json` (32.443 ofertas con precio diario) | 1 día | Los comparadores de moda muestran "precio más bajo", pero no lo que pasó con ESA camiseta en los últimos 90 días |
| 2 | Mi talla en todo el sitio | `fc:jerseySize` (ya se guarda en la ficha desde hoy), `offer.sizes` | 1-2 días | Las tiendas filtran por talla; nadie compara precios entre tiendas solo con las que tienen tu talla |
| 3 | Avísame cuando vuelva mi talla / cuando baje de X € | alertas actuales (9 suscriptores), `offer.sizes`, escaneo nocturno | 2 días | Las tiendas avisan solo de su propio stock |
| 4 | Ya salió la nueva de tu club | `productFirstSeen.json` (659 altas en diciembre), Telegram por equipo | 1 día | Nadie avisa del lanzamiento comparando todas las tiendas a la vez |
| 5 | ¿Qué bota necesito? (4 preguntas) | `bootTierData.json` (gama/horma), `groundType` (desde hoy por código del nombre), precio | 2 días | Las tiendas recomiendan solo su catálogo |
| 6 | Equipación completa | camiseta + pantalón/medias (`apparel.ts`) del mismo club y temporada | 2-3 días | Nadie suma el kit entero comparando tiendas |
| 7 | Ficha técnica con fuente | Wikidata (proveedor, patrocinador), `offerMpns.json` | 3 días | Es la alternativa honesta a la "crónica" diferida: cada dato con su enlace a la fuente |
| 8 | Precio puesto en casa | `SHIPPING_RATES` (desde hoy), tiendas fuera de la UE (FansJerseyHub, Pro:Direct UK) | 1-2 días | El total con envío ya existe; falta el aviso de aduana/IVA de importación |
| 9 | Cupón ya restado | feeds de vales de Awin (misma API de feeds) | 2 días | Los agregadores de cupones no comparan precio, y los comparadores no aplican cupones |

## Cómo se aplicaría cada una

### 1. ¿Compro ahora o espero?
- En la ficha, junto a la mejor oferta, un indicador de una línea con tres estados:
  - **"Buen momento"**: precio actual ≤ mínimo de 90 días + 3 %.
  - **"Precio normal"**: hasta la mediana.
  - **"Suele bajar"**: el precio actual está por encima de la mediana y hubo al menos 2 bajadas de más del 10 % en 90 días.
- Debajo, el dato que lo respalda: "mínimo 90 días: 59,99 € (12-11)".
- Se calcula en el servidor con `priceArchive` (`archiveStatsFor` ya trae `min`, `distinct` y `coverageDays`). No suma peso al cliente.
- Regla de honestidad: con menos de 30 días de historia, no se muestra.

### 2. Mi talla en todo el sitio
- La talla elegida en la ficha ya se guarda (`localStorage fc:jerseySize`, en este cambio).
- Usarla en `ProductCard` / `ProductCard3D`: precio y "N tiendas" calculados solo con ofertas que tienen esa talla (`offersWithSize`, que ya existe para el filtro de talla).
- Un chip "Tu talla: M ✕" arriba del listado para quitarla.
- Nada de esto se manda al servidor.

### 3. Avísame cuando vuelva mi talla / precio objetivo
- Extender `/api/price-alerts` con `{ size, targetPrice, country }`. Hoy guarda solo el id.
- `check_price_alerts.mts` compara después del escaneo nocturno. **Requiere tu OK**: pasar su cron de semanal (lunes 11:00) a diario después del escaneo.
- Mismo mail que hoy, con una línea nueva: "volvió la M en Foot-Store a 79,99 €".

### 4. Ya salió la nueva de tu club
- Página `/novedades/[equipo]` y un mensaje al canal de Telegram del equipo cuando aparece por primera vez una camiseta 2026/27 en `productFirstSeen.json`.
- El bot (`@FootballCultBot`) y el webhook ya existen; solo falta el disparador nocturno.
- **Requiere tu OK** porque publica mensajes.

### 5. ¿Qué bota necesito?
- 4 preguntas en `/botas/asistente`:
  - terreno (FG / AG / TF / IC);
  - nivel (Elite / Pro / Academy / Club);
  - pie ancho o normal (horma, en `bootTierData`);
  - presupuesto.
- Devuelve el listado de `/botas` ya filtrado (los filtros ya existen; solo se arma la URL).
- Sin datos nuevos: es una puerta de entrada más simple a filtros que hoy casi nadie toca.

### 6. Equipación completa
- En la ficha de una camiseta de temporada:
  - buscar en `apparel.ts` pantalón y medias del mismo club, temporada y equipación;
  - mostrar "Kit completo desde X € en N tiendas";
  - y la tienda que tiene las tres piezas, con el total.
- Si falta alguna pieza, no se muestra el bloque. Nunca medio kit presentado como completo.

### 7. Ficha técnica con fuentes
- Un script nocturno pide a Wikidata (ya hay un cliente con caché en `resolve_venue_cities.py`) el proveedor de equipación y el patrocinador por club y temporada.
- Se guarda en `teamKitFacts.json`.
- En la ficha: tabla "Proveedor: adidas (fuente: Wikidata Q…)", más el código de fabricante, que ya se muestra.
- Cumple la condición que puso `heritage-storytelling`: una fuente externa verificable, no texto generado.

### 8. Precio puesto en casa
- Para ofertas de tiendas fuera de la UE con envío a la UE:
  - una línea "Puede tener aduana/IVA de importación (21 % en ES)";
  - el total estimado entre paréntesis, marcado como estimación.
- Aplica a FansJerseyHub y Pro:Direct UK.
- Con la tabla `SHIPPING_RATES` de hoy, el total con envío ya es real para Foot-Store, Sport is Good y Forum Sport en 20 países.

### 9. Cupón ya restado
- Awin publica vales por anunciante en la misma API de feeds que ya se usa (`reference_awin_feed_list_api`).
- Se bajan cada noche y se muestran como "−10 % con el código X".
- **El total no se toca**, para que el orden siga siendo honesto: el cupón puede tener condiciones.

## Lo que necesita tu OK antes de aplicarlo
- **Idea 3**: cambiar el cron de alertas de semanal a diario. Es crontab.
- **Idea 4**: publicar mensajes en los canales de Telegram.
- Todo lo demás es código del sitio y entra en un despliegue normal, con tu OK de despliegue.
