// Versión JUGADOR vs HINCHA de una camiseta.
//
// Las marcas venden dos prendas distintas del mismo equipo y temporada:
// la de jugador (adidas "Authentic", Nike "Match"/"Dri-FIT ADV", Puma
// "Authentic"), con corte ajustado y tejido de competición, y la de
// hincha ("Stadium", "Fan", "Replica"). Suelen separarlas 50-70 EUR.
//
// Estaban mezcladas en la misma ficha: 197 de 1.831 productos
// comparables (10%) tenían ofertas de las dos, así que el sitio decía
// "esta tienda la tiene 60 EUR más barata" comparando prendas distintas
// -- justo lo que un comparador no puede hacer. Detectado en la
// auditoría del 2026-09-24; mismo tipo de bug que el de colorways de
// botas (2026-09-14), dos productos distintos tratados como uno.
//
// Se resuelve leyendo el título de cada oferta, no migrando datos: la
// señal ya está ahí y así vale también para todo lo que entre mañana.

export type JerseyVersion = "player" | "fan";

// Inequívocas: si aparecen, es versión jugador en cualquier tienda.
const PLAYER_STRONG =
  /\b(player\s*issue|player\s*version|versi[oó]n\s*jugador|vers[aã]o\s*jogador|heat[\s.\-]*rdy|dri[\s.\-]*fit[\s.\-]*adv|on[\s.\-]*field|match\s*version)\b/;

// "Authentic" es el nombre comercial de la gama de jugador de adidas y
// Puma, PERO en un marketplace suele querer decir "no es una imitación":
// 428 títulos de eBay lo usan así, contra ~34 de tiendas oficiales.
// Tomarlo como versión jugador ahí habría etiquetado mal cientos de
// ofertas, así que solo cuenta fuera de los marketplaces.
// "Jugador" suelto: así titulan las tiendas argentinas ("Titular Jugador",
// Newsport, 2026-12-15); en marketplaces no cuenta, igual que Authentic.
const PLAYER_BRAND_LINE = /\b(authentic|authentique|aut[eé]ntic[ao]|jugador)\b/;

const MARKETPLACES = new Set([
  "eBay",
  "eBay ES",
  "eBay IT",
  "eBay GB",
  "eBay FR",
  "eBay DE",
  "eBay US",
  "Amazon",
  "FansJerseyHub",
]);

function normalize(title: string): string {
  return title
    .normalize("NFKD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase();
}

/** Versión de una oferta concreta. Sin título no se puede saber, y el
 *  reparto real es ~9 de cada 10 de hincha, así que ese es el supuesto. */
export function offerVersion(offer: { store: string; title?: string; version?: JerseyVersion }): JerseyVersion {
  if (offer.version) return offer.version;
  const title = normalize(offer.title ?? "");
  if (!title) return "fan";
  if (PLAYER_STRONG.test(title)) return "player";
  if (!MARKETPLACES.has(offer.store) && PLAYER_BRAND_LINE.test(title)) return "player";
  return "fan";
}

/** Mismo código de fabricante Y precio parecido (±15 %, misma moneda) que una
 *  oferta cuyo título ya dice "jugador": es la misma prenda. adidas Portugal no
 *  escribe "Authentic" y su Authentic salía como de hincha al mismo precio que
 *  la de adidas España (7 fichas al 2026-12-17). Sin el precio no alcanza: hay
 *  tiendas con el código de la Authentic al precio de la de hincha (Forum Sport
 *  México 98,99 frente a 149,95) y no se sabe cuál de los dos datos está mal.
 *  Solo servidor: el mapa de códigos pesa 3 MB. */
export function withMpnVersions<O extends { url: string; store: string; title?: string; price: number; currency: string }>(
  offers: O[],
  mpn: (url: string) => string | undefined,
): (O & { version?: JerseyVersion })[] {
  const players = offers.filter((o) => offerVersion(o) === "player" && mpn(o.url));
  const samePlayer = (o: O) =>
    players.some((p) => mpn(p.url) === mpn(o.url) && p.currency === o.currency && Math.max(p.price, o.price) <= 1.15 * Math.min(p.price, o.price));
  return offers.map((o) => (offerVersion(o) === "fan" && mpn(o.url) && samePlayer(o) ? { ...o, version: "player" as const } : o));
}

// MANGA LARGA vs CORTA: el segundo atributo que colisionaba igual que
// jugador/hincha -- 43 fichas comparables mezclaban las dos (auditoría
// 2026-09-24). Es otra prenda y cuesta más.
//
// No se incluye " LS " suelto a propósito: aparece dentro de nombres y
// códigos y etiquetaría mal. La lección la dejó "Neymar Jr", que una
// regla ingenua de "junior" marcaba como camiseta infantil.
//
// "ML" sí se incluye (2026-09-29): es como Pro:Direct escribe manga larga
// ("Camiseta adidas Bayern Munich 26/27 Primera equipación ML", 100 EUR frente
// a 90 de la de manga corta). A diferencia de "LS", al agregarlo no había
// NINGUNA oferta del catálogo con "ML" suelto, así que no etiqueta mal nada
// que ya existía.
const LONG_SLEEVE =
  /\b(manga\s*larga|mangas\s*largas|manga\s*comprida|long\s*sleeves?|manches\s*longues|maniche\s*lunghe|langarm|ml)\b/;

export type Sleeve = "long" | "short";

// "M/L" (2026-10-09): así escribe Futbol Emotion la manga larga ("Real Madrid
// Primera Equipación M/L 2025-2026", 109,99 frente a 89,99). En un marketplace
// es una talla ("adults M/L", "Size M/L"), así que ahí no cuenta.
const LONG_SLEEVE_SHOP = /\bm\/l\b/;

export function offerSleeve(offer: { store?: string; title?: string }): Sleeve {
  const t = normalize(offer.title ?? "");
  const shop = offer.store !== undefined && !MARKETPLACES.has(offer.store);
  return LONG_SLEEVE.test(t) || (shop && LONG_SLEEVE_SHOP.test(t)) ? "long" : "short";
}

/** Clave de variante: dos ofertas solo son comparables si coinciden en
 *  TODOS los atributos que hacen que sean la misma prenda. Empezó siendo
 *  solo la versión; se generalizó al aparecer la manga. Para sumar otro
 *  (reedición oficial vs vintage, match worn) se agrega acá y lo heredan
 *  el estudio y la ficha, que ya agrupan por esta clave. */
export function variantKey(offer: { store: string; title?: string }, vintage = false): string {
  return `${offerVersion(offer)}|${offerSleeve(offer)}${vintage ? `|${offerEra(offer)}` : ""}`;
}

// ÉPOCA, solo en fichas vintage (temporada <= 2006): una adidas de 1990 de
// segunda mano, la reedición oficial de 2024 y la réplica de FansJerseyHub
// son tres prendas distintas (auditoría 12-17: irlanda-retro-199092 ponía la
// réplica a 36,99 como "mejor precio" de la original de época a 175).
export type Era = "original" | "reissue" | "replica";

const REISSUE =
  /\b(re-?issue|reedicion|reedicao|re-?edition|riedizione|remake|score\s*draw|copa\s*football|original\s*retro\s*brand|cruyff\s*classics)\b/;

export function offerEra(offer: { store: string; title?: string }): Era {
  if (offer.store === "FansJerseyHub") return "replica";
  // Una tienda oficial no vende segunda mano: lo que tiene es reedición.
  if (!MARKETPLACES.has(offer.store)) return "reissue";
  return REISSUE.test(normalize(offer.title ?? "")) ? "reissue" : "original";
}

/** Agrupa las ofertas por versión. La de hincha va primero porque es la
 *  que busca la mayoría y la que marca el precio de referencia. */
export function splitByVersion<T extends { store: string; title?: string }>(
  offers: T[],
): { fan: T[]; player: T[]; mixed: boolean } {
  const fan: T[] = [];
  const player: T[] = [];
  for (const o of offers) (offerVersion(o) === "player" ? player : fan).push(o);
  return { fan, player, mixed: fan.length > 0 && player.length > 0 };
}
