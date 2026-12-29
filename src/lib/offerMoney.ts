// Helpers de moneda/precio para ofertas (camisetas y botas), separados
// de src/data/products.ts y src/data/boots.ts a propósito: esos dos
// archivos son el catálogo entero (14000+ productos, varios MB) -- un
// componente "use client" que importa CUALQUIER cosa de esos módulos
// (aunque sea una función de 3 líneas como formatOfferMoney) arrastra
// el array gigante entero al bundle del cliente, porque Turbopack
// bundlea el módulo completo, no solo el símbolo usado (mismo bug ya
// encontrado y arreglado una vez para src/data/countries.ts -- ver
// [[project_performance_fixes_2026_09]] en la memoria del usuario).
// Confirmado en vivo 2026-09-15: la ficha de UNA sola bota cargaba
// ~1.47MB comprimidos (~10MB sin comprimir) de JS -- el catálogo
// entero de camisetas Y botas -- solo porque BootDetailClient.tsx
// importaba bootOfferTotalInEUR desde "@/data/boots" y formatOfferMoney
// desde "@/data/products".
//
// Los tipos de moneda quedan como uniones estructurales locales (no se
// importa Offer/BootOffer desde los archivos grandes) para que este
// archivo no dependa de ellos en ningún sentido.
import { previousPriceOf } from "@/lib/priceDrops";
// Solo el tipo (se borra al compilar): no arrastra translations.ts al bundle.
import type { Locale } from "@/lib/i18n/translations";

export type OfferCurrencyCode = "EUR" | "USD" | "GBP" | "BRL" | "CLP" | "ARS" | "MXN" | "COP";
export type BootCurrencyCode = OfferCurrencyCode;

// Formatea un monto en SU propia moneda real (la de la tienda), sin
// convertir a la moneda del país seleccionado. Así el precio mostrado
// siempre coincide con el que la tienda cobra de verdad.
const OFFER_CURRENCY_LOCALE: Record<OfferCurrencyCode, string> = {
  EUR: "de-DE",
  USD: "en-US",
  GBP: "en-GB",
  BRL: "pt-BR",
  CLP: "es-CL",
  ARS: "es-AR",
  MXN: "es-MX",
  COP: "es-CO",
};

// Con `locale`, el NÚMERO sigue el idioma de la página (/en "€22.20",
// /es "22,20 €", /fr "22,20 €", /it, /pt) en vez de la convención de la moneda.
// Se arma a mano, sin Intl: el servidor y el navegador (o un Node con ICU
// reducido) devuelven separadores distintos y daría error de hidratación.
// Mismo criterio: sin decimales desde 100; EUR con símbolo, el resto con código.
const NUM_FORMAT: Record<Locale, { group: string; dec: string }> = {
  es: { group: ".", dec: "," },
  en: { group: ",", dec: "." },
  pt: { group: "\u00A0", dec: "," },
  fr: { group: "\u202F", dec: "," },
  it: { group: ".", dec: "," },
};

function formatLocalized(amount: number, currency: OfferCurrencyCode, locale: Locale, symbol: boolean, whole = false): string {
  const { group, dec } = NUM_FORMAT[locale];
  const fixed = whole || amount >= 100 ? String(Math.round(amount)) : currency === "CLP" ? String(+amount.toFixed(2)) : amount.toFixed(2);
  const [int, frac] = fixed.split(".");
  const num = int.replace(/\B(?=(\d{3})+(?!\d))/g, group) + (frac ? dec + frac : "");
  if (symbol && locale === "en") return `\u20AC${num}`;
  const nbsp = "\u00A0";
  if (symbol) return `${num}${nbsp}\u20AC`;
  return locale === "en" ? `${currency}${nbsp}${num}` : `${num}${nbsp}${currency}`;
}

export function formatOfferMoney(amount: number, currency: OfferCurrencyCode, locale?: Locale): string {
  if (locale) return formatLocalized(amount, currency, locale, currency === "EUR");
  const maximumFractionDigits = amount >= 100 ? 0 : 2;
  // currencyDisplay: "code" muestra "USD"/"EUR" en vez del símbolo ($/€),
  // porque la tienda de destino puede mostrarle al usuario un precio
  // convertido a SU propia moneda (ej. Shopify detecta la ubicación y
  // muestra euros en vez de dólares), y un símbolo ambiguo hace parecer
  // que el precio no coincide cuando en realidad es el mismo precio real.
  // El euro es la excepción: "€" no es ambiguo, y así /es lee "1.234,56 €".
  return new Intl.NumberFormat(OFFER_CURRENCY_LOCALE[currency], {
    style: "currency",
    currency,
    currencyDisplay: currency === "EUR" ? "symbol" : "code",
    maximumFractionDigits,
  }).format(amount);
}

// Tasas aproximadas de cada moneda respecto al EUR, usadas ÚNICAMENTE
// para poder comparar/ordenar ofertas de distinta moneda entre sí y para el
// "≈" orientativo de approxPriceLabel (nunca en lugar del precio real).
const OFFER_CURRENCY_TO_EUR: Record<OfferCurrencyCode, number> = {
  EUR: 1,
  USD: 1.08,
  GBP: 0.86,
  BRL: 6.05,
  CLP: 1076.5,
  ARS: 1754.6,
  // adidas MX / CO (2026-10-28): tasas orientativas, solo para ordenar y para el "≈".
  MXN: 20.5,
  COP: 4300,
};

export function offerTotalInEUR(offer: { price: number; shipping: number; currency: OfferCurrencyCode }): number {
  return (offer.price + offer.shipping) / OFFER_CURRENCY_TO_EUR[offer.currency];
}

// Equivalente aproximado ("≈ 54 EUR") de un importe en otra moneda, con las
// mismas tasas fijas del orden. Va SIEMPRE junto al precio real de la tienda,
// nunca en su lugar. `to` es la moneda del país del visitante; si no la
// soportamos (CHF, UYU...) se usa EUR. null si ya está en esa moneda.
export function approxPriceLabel(amount: number, from: OfferCurrencyCode, to: string, locale?: Locale): string | null {
  const target: OfferCurrencyCode = to in OFFER_CURRENCY_TO_EUR ? (to as OfferCurrencyCode) : "EUR";
  if (target === from) return null;
  const value = (amount / OFFER_CURRENCY_TO_EUR[from]) * OFFER_CURRENCY_TO_EUR[target];
  if (locale) return `≈ ${formatLocalized(value, target, locale, false, true)}`;
  return `≈ ${new Intl.NumberFormat(OFFER_CURRENCY_LOCALE[target], {
    style: "currency",
    currency: target,
    currencyDisplay: "code",
    maximumFractionDigits: 0,
  }).format(value)}`;
}

export function offerTotal(offer: { price: number; shipping: number }): number {
  return offer.price + offer.shipping;
}

// Todas las variantes de eBay (eBay, eBay GB/ES/IT): el envío real depende del
// país del comprador y se consulta en vivo (/api/ebay-shipping).
export function isEbayStore(store: string): boolean {
  return store.startsWith("eBay");
}

// El `shipping` de una oferta es lo que cobra la tienda en SU país (el del
// feed). Al abrir tiendas a otros países, ese número no vale para el resto:
// Futbol Emotion "+0 € envío" a un visitante de Argentina era falso. Aquí,
// por tienda, los países para los que el dato es el coste real; fuera de
// ellos el envío es "a calcular en la tienda" (nunca 0 €/gratis) y no cuenta
// como 0 para elegir la mejor oferta (ver shippingNotMeasured).
//   []    = ningún país: la minería guarda 0 porque la tienda no lo publica
//           (adidas CL, Decathlon IE, Clovis: ver mine_boots.py; Nike/Puma
//           minadas a mano; Como FC lo calcula en el checkout).
//   "all" = vale en todos (FansJerseyHub: "FREE Shipping Worldwide!", 2026-10-09).
// Tienda que no está aquí (y no es eBay): desconocido en todos los países.
export const SHIPPING_KNOWN_FOR: Record<string, readonly string[] | "all"> = {
  FansJerseyHub: "all",
  FootStoreES: ["ES"],
  SportIsGoodES: ["ES"],
  AdidasES: ["ES"],
  "Futbol Emotion": ["ES"], // 4,99 / gratis desde 60 (2026-12-29)
  FutbolEmotion: ["ES"],
  ForumSport: ["ES"],
  DeporteOutlet: ["ES"],
  "Futbol Factory": ["ES"],
  "Shop Real Betis": ["ES"],
  Futbolmania: ["ES"], // 5,99 / gratis desde 100 a la península (productMeta.ts)
  Unisport: ["ES"], // 4,99 / gratis desde 69 (productMeta.ts)
  FootStoreFR: ["FR"],
  SportIsGoodFR: ["FR"],
  PlanetFoot: ["FR"], // "Livraison Gratuite après 30€" (Francia)
  GigasportFR: ["FR"],
  GigasportDE: ["DE"],
  GigasportCH: ["CH"],
  AdidasPT: ["PT"],
  "Pro:Direct Soccer": ["GB"],
  BSTNUK: ["GB"],
  "UK Soccer Shop": ["GB"],
  "Classic Football Shirts": ["GB"],
  // Medido con el estimador de la tienda (productMeta.ts).
  "Pro:Direct ES": ["ES", "IT", "FR", "DE"],
  // reebok.eu: 5,99 EUR / gratis desde 50 en la UE; CZ y CH pagan 9,95, GB en GBP.
  "Reebok DE": ["DE", "AT", "BE", "BG", "DK", "ES", "FI", "FR", "GR", "HR", "HU", "IE", "IT", "NL", "NO", "PL", "PT", "RO", "SE", "SK"],
  // reebok.eu/en-gb (feed Awin "Reebok UK"): 5,99 GBP / gratis desde 50 GBP.
  "Reebok UK": ["GB"],
  // umbro.co.uk (impact.com, catálogo 39004): Evri 3,99 GBP / gratis desde 60 GBP, medido 2026-11-18.
  "Umbro UK": ["GB"],
  // subsidesports.de/de/versand (2026-12-03, revisado 12-19): UE 10,00 EUR fijo; Alemania
  // 4,95 / gratis desde 60 (no listada: el 10 no vale ahí); Suecia, Finlandia, Suiza y
  // fuera de la UE 18 EUR (SE/FI en SHIPPING_RATES).
  "Subside Sports": ["AT", "BE", "BG", "CY", "CZ", "DK", "EE", "ES", "FR", "GR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SI", "SK"],
  // Sportsafe UK: unas fichas "FREE mainland UK delivery", otras 3,95 GBP por
  // debajo de 40 GBP sin IVA, y el feed no dice cuál (ver mine_gear.py).
  "Sportsafe UK": [],
  // El feed IT (EUR) es la tarifa de la UE.
  BSTNIT: ["ES", "FR", "DE", "IT", "PT", "NL", "BE", "AT", "IE", "GR", "FI", "SE", "DK", "PL", "CZ", "HU", "RO", "BG", "HR", "SK", "SI"],
  AdidasCL: [],
  AdidasMX: [],
  AdidasCO: [],
  DecathlonIE: [],
  ClovisCalcadosBR: [],
  ComoFCShop: [],
  NikeCL: [],
  NikeAR: [],
  PumaAR: [],
  SantosStore: [],
  InterStore: [],
  CruzeiroStore: [],
  ShopTimao: [],
  LojaPST: [],
  // newsport.com.ar: gratis desde $149.000, si no $10.900 (attach_nocommission.py).
  Newsport: ["AR"],
  // River y Boca no publican el coste: la minería guarda 0, se calcula en la tienda.
  "Tienda River": [],
  "Boca Shop": [],
  // Open Sports: gratis desde $149.999, por debajo no lo publica (2026-12-28).
  "Open Sports": [],
  // Sporting y Sportotal: gratis desde $159.999, por debajo no lo publican (2026-12-29).
  Sporting: [],
  Sportotal: [],
  // Dexter y Stock Center: a sucursal $10.999, gratis desde $159.999 (attach_nocommission.py).
  Dexter: ["AR"],
  "Stock Center": ["AR"],
};

// Tarifa a domicilio (EUR) a otros países, leída de la página de envíos de la
// tienda (2026-12-17). Con esto una oferta de FootStoreFR para un visitante de
// España ya no es "envío a calcular" (y relegada detrás de otras más caras),
// sino su precio con el envío real a España. Ver localizeShipping.
// foot-store.fr/tarifs-et-options-de-livraison = sportisgood.es/tarifas-y-opciones-de-envio
// (misma tabla en los cuatro sitios del grupo; sin envío gratis por importe).
const FOOTSTORE_GROUP_RATES: Record<string, number> = {
  DE: 9.99, AT: 14.49, BE: 8.99, BG: 25.99, HR: 25.99, DK: 13.91, SK: 25.99, SI: 25.99,
  ES: 10.49, FR: 7.99, GR: 21.99, HU: 11.84, IE: 14.49, IS: 25.99, IT: 10.49, NL: 9.99,
  PL: 12.38, PT: 9.49, GB: 21.53, CZ: 10.69, RO: 25.99, SE: 20.1, CH: 18.48, TR: 25.99,
};
/** Tarifa, o [tarifa, gratis desde este precio]. */
export const SHIPPING_RATES: Record<string, Record<string, number | [number, number]>> = {
  FootStoreES: FOOTSTORE_GROUP_RATES,
  FootStoreFR: FOOTSTORE_GROUP_RATES,
  SportIsGoodES: FOOTSTORE_GROUP_RATES,
  SportIsGoodFR: FOOTSTORE_GROUP_RATES,
  // forumsport.com/es-es/costes-de-envio (España va en el feed, con su envío gratis desde 39).
  ForumSport: {
    DE: 6.92, AT: 6.92, BE: 6.92, BG: 13.1, HR: 9.05, DK: 9.05, SK: 6.92, SI: 9.05, FR: 7.14,
    GR: 13.1, NL: 6.92, HU: 9.5, IE: 25, IT: 7.14, PL: 6.92, PT: 4.48, GB: 13.1, CZ: 9.05,
    RO: 13.1, SE: 19.81, FI: 19.81,
  },
  // subsidesports.de/de/versand: Suecia y Finlandia pagan la tarifa de fuera de la UE.
  "Subside Sports": { SE: 18, FI: 18 },
  // Ayuda de futbolfactory.es (2026-12-29). A otros países cuesta de 31 a 65 EUR: no se ofrece.
  "Futbol Factory": { PT: [5.95, 100], FR: [14.99, 150] },
};

function measuredInFeed(store: string, country: string): boolean {
  const known = SHIPPING_KNOWN_FOR[store];
  return known === "all" || (!!known && known.includes(country));
}

/** La oferta con el envío real a `country` cuando la tienda publica su tarifa
 *  para ese país (SHIPPING_RATES); si no, tal cual. Idempotente. */
export function localizeShipping<T extends { store: string; price?: number; shipping: number; currency: string }>(offer: T, country: string): T {
  if (offer.currency !== "EUR" || measuredInFeed(offer.store, country)) return offer;
  const entry = SHIPPING_RATES[offer.store]?.[country];
  const rate = Array.isArray(entry) ? ((offer.price ?? 0) >= entry[1] ? 0 : entry[0]) : entry;
  return rate === undefined || rate === offer.shipping ? offer : { ...offer, shipping: rate };
}

// Amazon: cada oferta es de un marketplace; su envío vale para ese país.
const AMAZON_TLD: Record<string, string> = { es: "ES", de: "DE", it: "IT", fr: "FR", "co.uk": "GB" };

/** El envío guardado NO es el coste real a `country` (tienda+país sin dato).
 *  eBay queda fuera: su envío se consulta en vivo (ver shippingUnknown). */
export function shippingNotMeasured(offer: { store: string; url?: string }, country: string): boolean {
  if (isEbayStore(offer.store)) return false;
  if (offer.store === "Amazon") {
    const tld = offer.url?.match(/^https:\/\/www\.amazon\.([a-z.]+)\//)?.[1];
    return !tld || AMAZON_TLD[tld] !== country;
  }
  return !measuredInFeed(offer.store, country) && SHIPPING_RATES[offer.store]?.[country] === undefined;
}

// En eBay `shipping: 0` en el catálogo NO significa gratis: la minería guarda
// 0.0 cuando eBay no pudo calcular el envío (ebay_mine_full.py). Es "desconocido"
// hasta que el chequeo en vivo confirme un valor. El resto: ver SHIPPING_KNOWN_FOR.
export function shippingUnknown(offer: { store: string; shipping: number; url?: string }, country: string): boolean {
  return (isEbayStore(offer.store) && offer.shipping === 0) || shippingNotMeasured(offer, country);
}

// Total "anterior" para el par tachado/actual de una tarjeta con badge de
// baja de precio. `currentTotal` puede no ser simplemente price+shipping
// del offer -- para eBay puede ser un total EN VIVO (useLiveOfferTotal)
// que ya suma envío/impuestos reales, distintos del envío placeholder
// guardado en el catálogo. Si el tachado sumara ese envío placeholder en
// vez del mismo componente ya aplicado al actual, el par mostrado
// quedaría en dos bases distintas (uno con envío real, el otro sin) y
// podía verse el precio "actual" MÁS ALTO que el "anterior" aunque el
// precio de la tienda bajó de verdad -- bug real reportado (camiseta con
// badge "Bajó 10%" pero USD 86.99 tachado -> USD 88.28 actual, un alza).
// Invariante: previousOfferTotal y currentTotal siempre comparten la
// misma base de envío/extras, sea cual sea (estática o en vivo).
export function previousOfferTotal(
  offer: { url: string; price: number },
  currentTotal: number
): number {
  return (previousPriceOf(offer) ?? offer.price) + (currentTotal - offer.price);
}

export function bootOfferTotalInEUR(offer: { price: number; shipping: number; currency: BootCurrencyCode }): number {
  return (offer.price + offer.shipping) / OFFER_CURRENCY_TO_EUR[offer.currency];
}

// Entradas de partidos (tickets.ts): mismo motivo que bootOfferTotalInEUR
// (Pro Soccer en USD) -- acá el mismo evento real vale un precio
// genuinamente distinto en EUR/GBP/USD según la tienda regional, y esto
// es lo único que permite comparar "más barato" entre monedas. Reusa
// OFFER_CURRENCY_TO_EUR (ya tiene EUR/GBP/USD) en vez de una tabla nueva.
export function ticketOfferTotalInEUR(offer: { price: number; currency: OfferCurrencyCode }): number {
  return offer.price / OFFER_CURRENCY_TO_EUR[offer.currency];
}

// Football TicketNet UK y US son la MISMA tienda: el precio US es el UK x 1,33
// en 2587 de 2588 partidos (medido 2026-10-02), o sea una oferta en dos
// monedas, no dos tiendas. Una comparación real de entradas necesita al menos
// DOS vendedores distintos (hoy: Football TicketNet y Gigsberg), y eso es lo
// que decide si la UI puede hablar de "mejor precio" o no.
const TICKET_SELLER: Record<string, string> = {
  FootballTicketNetUK: "Football TicketNet",
  FootballTicketNetUS: "Football TicketNet",
  Gigsberg: "Gigsberg",
};
const TICKET_STORE_LABEL: Record<string, string> = {
  FootballTicketNetUK: "Football TicketNet (UK)",
  FootballTicketNetUS: "Football TicketNet (US)",
  Gigsberg: "Gigsberg",
};

export function ticketSeller(store: string): string {
  return TICKET_SELLER[store] ?? store;
}

export function ticketStoreLabel(store: string): string {
  return TICKET_STORE_LABEL[store] ?? store;
}

export function ticketSellers(offers: { store: string }[]): string[] {
  return [...new Set(offers.map((o) => ticketSeller(o.store)))];
}

// Precios "de relleno" de las entradas: Football TicketNet repite el mismo
// importe en decenas de partidos (423,17 GBP en 128 partidos distintos el
// 2026-10-09), es una tarifa de plantilla, no el precio de ese partido. Un
// salto entre dos de esas plantillas no es una bajada. Clave: tienda|precio.
export function ticketTemplatePrices(
  tickets: readonly { offers: readonly { store: string; price: number }[] }[],
  minEvents = 3,
): Set<string> {
  const count = new Map<string, number>();
  for (const t of tickets)
    for (const k of new Set(t.offers.map((o) => `${o.store}|${o.price}`))) count.set(k, (count.get(k) ?? 0) + 1);
  return new Set([...count].filter(([, n]) => n >= minEvents).map(([k]) => k));
}

export function ticketHasRealComparison(offers: { store: string }[]): boolean {
  return ticketSellers(offers).length > 1;
}
