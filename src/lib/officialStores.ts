import { variantKey } from "@/lib/jerseyVersion";
// Tiendas cuyo precio NO es comparable como "el mismo producto".
//
// Dos motivos distintos, los dos reales:
//  - Marketplaces (eBay, Amazon): el precio depende del vendedor y del
//    estado del artículo, no de la tienda. Un usado a mitad de precio no
//    dice nada sobre lo que cuesta la prenda nueva.
//  - Tiendas de réplicas no licenciadas (FansJerseyHub): directamente no
//    es el mismo producto que una camiseta oficial.
//
// Vivía solo dentro de priceStudy.ts. Se sacó acá el 2026-09-24 cuando el
// cálculo del ahorro de la ficha, recién añadido, empezó a anunciar
// "Ahorrás 90,21 EUR (76%)" comparando FansJerseyHub (27,77 EUR) contra
// FootStoreES (117,98 EUR): exactamente el mismo error de categoría que
// mezclar versión jugador con versión hincha, pero en el titular que más
// se ve. Las ofertas se siguen mostrando todas; lo que no se hace es
// anclar en ellas una promesa de ahorro.
export const NON_COMPARABLE_STORES = new Set([
  "eBay",
  "eBay ES",
  "eBay IT",
  "eBay GB",
  "eBay FR",
  "eBay DE",
  "eBay US",
  "Amazon",
  "Amazon US",
  "FansJerseyHub",
]);

/** Tienda de réplicas (no oficial): lleva la chapa "Réplica (no oficial)". */
export const isReplica = (store: string) => store === "FansJerseyHub";

export function isComparableStore(store: string): boolean {
  return !NON_COMPARABLE_STORES.has(store);
}

// Marketplaces: el precio lo pone cada vendedor independiente, no la
// tienda. Se marca en cada oferta con su propia chapa (2026-09-28), igual
// que ya se marcaban las réplicas: un comprador no tiene por qué saber que
// "eBay GB" no es una tienda sino miles de vendedores. FansJerseyHub NO va
// acá -- no es un marketplace sino una tienda de réplicas, y ya tiene su
// propia chapa.
const MARKETPLACE_STORES = new Set(["eBay", "eBay ES", "eBay IT", "eBay US", "eBay GB", "eBay FR", "eBay DE", "Amazon", "Amazon US"]);

export function isMarketplace(store: string): boolean {
  return MARKETPLACE_STORES.has(store);
}

// Tiendas que ponen marca de agua en sus fotos. FansJerseyHub estampa
// "Fanjerseyhub" + su logo varias veces sobre la camiseta (visto 2026-10-08
// en manutd-home-202627, que salía así en og:image y Product.image por ser
// la oferta más barata). Es una tienda de réplicas: su foto solo sirve de
// principal si ninguna otra oferta de la ficha trae foto. La detección es
// por tienda y no por dominio: su CDN (cdn.shopify.com) es el mismo que el
// de PlanetFoot, Pro:Direct o el Betis, que no marcan nada.
const WATERMARKED_PHOTO_STORES = new Set(["FansJerseyHub"]);

export function hasWatermarkedPhotos(store: string): boolean {
  return WATERMARKED_PHOTO_STORES.has(store);
}

type PhotoOffer = { store: string; title?: string; imageUrl?: string; inStock?: boolean };

// Solo nombres de archivo que lo dicen seguro: el resto queda en el medio. La "-1" de
// Foot-Store / Sport is Good (blazimg) es siempre de frente y casi siempre la prenda sola; la
// "-00-S-M" de Forum Sport siempre va con modelo (mirado en 60 fotos, 2027-01-01: la tercera
// del City 26/27 abría con las espaldas de Futbol Emotion).
const PRODUCT_ONLY = /front_center_view|_01_laydown|blazimg\.com.+[-_]1\.(?:webp|jpe?g|png)/i;
const ON_MODEL = /_21_model|on_model|medias-\d+-00-S-M/i;
// Futbol Emotion alterna frente y espalda en la "-1.jpg" de las camisetas (City y Real Madrid
// 26/27 abrían de espaldas): detrás de la foto de otra tienda oficial, si la hay. No detrás de
// las de vendedores (eBay, Amazon), que son peores.
const MAYBE_BACK = /imagesarticulos\/\d+\/\d+\/camiseta|\/maillot[^/]*_messi/i; // y la de PlanetFoot con el dorsal de Messi
const photoRank = ({ imageUrl: url = "" }: PhotoOffer) => (PRODUCT_ONLY.test(url) ? 0 : ON_MODEL.test(url) ? 2 : 1);

/** Ofertas con foto, la de `preferred` primero y las de tiendas con marca de agua al final.
 *  Entre las limpias, primero las de la misma prenda que `preferred` (revisión 12-22: la
 *  ficha del Real Madrid 26/27 abría con la espalda de la manga larga de Futbol Emotion). */
export function photoOrder<T extends PhotoOffer>(preferred: T | undefined, offers: T[]): T[] {
  const pool = [...(preferred ? [preferred] : []), ...offers.filter((o) => o !== preferred && o.inStock !== false),
    ...offers.filter((o) => o !== preferred && o.inStock === false)].filter((o) => o.imageUrl);
  const key = preferred && variantKey(preferred);
  // Foto de producto solo antes que con modelo (pedido 12-22: la de Futbol Emotion del
  // Real Madrid 26/27 es un modelo de espaldas). sort es estable: el resto no cambia de orden.
  const clean = pool.filter((o) => !hasWatermarkedPhotos(o.store));
  const back = (o: T) => MAYBE_BACK.test(o.imageUrl ?? "");
  const demote = clean.some(back) && clean.some((o) => !back(o) && !isMarketplace(o.store));
  const rank = (o: T) => (demote && (back(o) || isMarketplace(o.store)) ? 3 : photoRank(o));
  clean.sort((a, b) => rank(a) - rank(b));
  return [...clean.filter((o) => variantKey(o) === key), ...clean.filter((o) => variantKey(o) !== key),
    ...pool.filter((o) => hasWatermarkedPhotos(o.store))];
}

/** Foto principal (tarjeta, ficha, og:image, Product.image): la de la oferta elegida salvo que lleve marca de agua y otra oferta tenga foto limpia. */
export function mainPhoto<T extends PhotoOffer>(preferred: T | undefined, offers: T[]): string | undefined {
  return photoOrder(preferred, offers)[0]?.imageUrl;
}

/** Si la más barata (`best`) es una réplica (FansJerseyHub; eBay y Amazon no: venden oficiales y decir "Mejor oficial" al lado las pintaría de falsas): la oficial más barata de `pool` (ya ordenado por precio final, mismo criterio que la ficha) y adónde va la barra fija -- a la oficial si cuesta menos de un 15 % más, si no a la más barata. FansJerseyHub sigue listada y con su chapa; solo no se la empuja en el botón principal por unos pocos euros. */
export function pickOfficial<T extends { store: string }>(best: T | undefined, pool: T[], total: (o: T) => number) {
  const official = best && isReplica(best.store) ? pool.find((o) => isComparableStore(o.store)) : undefined;
  return { official, cta: best && official && total(official) < total(best) * 1.15 ? official : best };
}
