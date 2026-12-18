// Versión jugador / aficionado de cada oferta. El precio (pasos 1-2) se
// resuelve UNA vez para todo el catálogo: products.ts lo aplica al exportar.
// El código de fabricante (paso 3) necesita un mapa de 3,3 MB y products.ts
// llega al navegador (favoritos, comparar, vistos), así que va aparte y solo
// en el servidor: productsResolved() en offerGtin.ts (tarjetas del listado,
// guía, estudio de precios) y la ficha. Las tarjetas de favoritos/vistos y el
// aviso de Telegram ven solo el paso por precio (medido 12-18: 5 ofertas de
// diferencia, todas adidas Portugal).
//
// Regla del dueño (2026-12-18): "si no se sabe, aficionado, salvo que el
// precio diga otra cosa". En orden:
//   1. El título (offerVersion): "Authentic", "Match", "Aero-Fit"... manda.
//   2. El precio: una oferta sin señal en el título, de tienda oficial,
//      adulto, manga corta y equipación titular/suplente/tercera, que cuesta
//      30 % o más por encima del precio de lista de aficionado de su marca
//      (percentil 90 de las ofertas de aficionado de esa marca y moneda) es de
//      jugador. Medido el 2026-12-18: adidas EUR lista 100 -> umbral 130,
//      Nike 110 -> 143, Puma 99 -> 129; marcó 14 ofertas y la única errónea
//      era una camiseta con nombre y dorsal impresos ("with Ronaldo 7"), que
//      ahora se excluye (PRINTED). Con P90 de cada temporada por separado no
//      servía: las temporadas pasadas están rebajadas y la de lista parecía
//      de jugador (Gales a 100, 2024/25 a 100).
//   3. El código de fabricante: misma prenda que una de jugador (mismo código,
//      misma moneda y precio a ±15 %) -- adidas Portugal no escribe "Authentic".
// Nunca se pasa de jugador a aficionado: un título que dice jugador manda.
import { offerSleeve, offerVersion, versionApplies, type JerseyVersion } from "./jerseyVersion";
import { isMarketplace, isReplica } from "./officialStores";

type O = { url: string; store: string; title?: string; price: number; currency: string; version?: JerseyVersion };
type P = { id: string; season: string; typeKey: string; brand?: string; ageGroup?: string; offers: O[] };

const PRICE_FACTOR = 1.3;
/** Con menos ofertas de aficionado de esa marca y moneda no hay precio de lista fiable. */
const MIN_SAMPLE = 15;
/** Nombre y dorsal impresos: cuesta más sin ser de jugador. */
const PRINTED = /\b(with|personali[sz]\w*|flocage|floque\w*|dorsal|stampa\w*|print\w*|beflock\w*)\b/i;

function priceComparable(p: P, o: O): boolean {
  return (
    (p.ageGroup ?? "men") === "men" &&
    versionApplies(p) &&
    !isMarketplace(o.store) &&
    !isReplica(o.store) &&
    offerSleeve(o) === "short" &&
    !PRINTED.test(o.title ?? "")
  );
}

function p90(xs: number[]): number {
  const s = [...xs].sort((a, b) => a - b);
  return s[Math.round((s.length - 1) * 0.9)];
}

export function resolveVersions<T extends P>(list: T[]): T[] {
  const fanPrices = new Map<string, number[]>();
  for (const p of list)
    for (const o of p.offers)
      if (priceComparable(p, o) && offerVersion(o) === "fan") {
        const k = `${p.brand ?? "?"}|${o.currency}`;
        if (!fanPrices.has(k)) fanPrices.set(k, []);
        fanPrices.get(k)!.push(o.price);
      }
  const limit = new Map([...fanPrices].filter(([, xs]) => xs.length >= MIN_SAMPLE).map(([k, xs]) => [k, PRICE_FACTOR * p90(xs)]));

  return list.map((p) => {
    const byPrice = (o: O) => priceComparable(p, o) && o.price >= (limit.get(`${p.brand ?? "?"}|${o.currency}`) ?? Infinity);
    const offers = p.offers.map((o) => (offerVersion(o) === "fan" && byPrice(o) ? { ...o, version: "player" as const } : o));
    return offers.some((o, i) => o !== p.offers[i]) ? { ...p, offers } : p;
  });
}

/** Paso 3, solo servidor: mismo código, misma moneda y precio a ±15 % de una de jugador. */
export function withMpnVersions<T extends P>(p: T, mpnFor: (url: string) => string | undefined): T {
  const players = p.offers.filter((o) => offerVersion(o) === "player" && mpnFor(o.url));
  const sameAsPlayer = (o: O) =>
    players.some((pl) => mpnFor(pl.url) === mpnFor(o.url) && pl.currency === o.currency && Math.max(pl.price, o.price) <= 1.15 * Math.min(pl.price, o.price));
  const offers = p.offers.map((o) => (offerVersion(o) === "fan" && mpnFor(o.url) && sameAsPlayer(o) ? { ...o, version: "player" as const } : o));
  return offers.some((o, i) => o !== p.offers[i]) ? { ...p, offers } : p;
}
