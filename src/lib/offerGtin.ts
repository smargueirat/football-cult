import gtins from "@/data/offerGtins.json";
import mpns from "@/data/offerMpns.json";
import { products, type Product } from "@/data/products";
import { withMpnVersions } from "@/lib/jerseyVersionResolve";

// EAN/GTIN real de cada oferta, indexado por su URL.
//
// Vive FUERA de products.ts a propósito: ese archivo está al borde del límite
// de complejidad de tipos de TypeScript y sumarle un campo opcional más a las
// ofertas lo revienta con "Expression produces a union type that is too
// complex to represent" (probado el 2026-09-28). Mismo motivo y mismo patrón
// que las bajadas de precio en priceDrops.ts.
//
// El dato lo genera scripts/catalog-mining/update_gtins.py cruzando las URLs
// del catálogo con la columna de EAN de cada feed. Nunca se deriva ni se
// inventa: si la tienda no lo publica, la oferta simplemente no está acá.
const MAP = gtins as Record<string, string>;

/** Dígito de control GS1 de un EAN-8 / UPC-A / EAN-13 / GTIN-14: Google
 *  descarta (y Merchant Center marca) los que no cuadran. */
export function validGtin(g: string): boolean {
  if (!/^(\d{8}|\d{12,14})$/.test(g)) return false;
  const sum = [...g.slice(0, -1)].reverse().reduce((t, c, i) => t + Number(c) * (i % 2 ? 1 : 3), 0);
  return (10 - (sum % 10)) % 10 === Number(g.slice(-1));
}

/** El GTIN de esa oferta, o undefined si su tienda no lo publica (o no es válido). */
export function gtinFor(url: string): string | undefined {
  const g = MAP[url];
  return g && validGtin(g) ? g : undefined;
}

/** `{ gtin13: "…" }` (gtin8/12/14 según la longitud) para el JSON-LD. */
const gtinLd = (g?: string): Record<string, string> => (g ? { [`gtin${g.length}`]: g } : {});

type Sized = { url: string; sizes?: readonly string[] };

/** El GTIN para el JSON-LD de una Offer, solo si la oferta es de UNA talla
 *  (el EAN identifica una talla concreta). */
export function singleSizeGtin(o: Sized): Record<string, string> {
  return gtinLd(o.sizes?.length === 1 ? gtinFor(o.url) : undefined);
}

/** El GTIN del Product: el de sus ofertas de talla única, solo si todas
 *  coinciden (con tallas distintas hay un EAN por talla: ninguno es "la" ficha). */
export function productGtin(offers: readonly Sized[]): Record<string, string> {
  const all = new Set(offers.map((o) => (o.sizes?.length === 1 ? gtinFor(o.url) : undefined)).filter(Boolean));
  return all.size === 1 ? gtinLd([...all][0]) : {};
}

const MPN = mpns as Record<string, string>;

/** Código del fabricante de esa oferta ("KC3993"), o undefined. */
export function mpnFor(url: string): string | undefined {
  return MPN[url];
}

let resolved: Product[] | undefined;
/**
 * El catálogo con la versión jugador/aficionado completa (también el paso por
 * código de fabricante). Solo servidor: lo usan la ficha, las tarjetas del
 * listado, la guía y el estudio de precios. `products` a secas trae solo el
 * paso por precio porque llega al navegador (jerseyVersionResolve.ts).
 */
export function productsResolved(): Product[] {
  return (resolved ??= products.map((p) => withMpnVersions(p, mpnFor)));
}

/**
 * El código del fabricante de una FICHA: el que más se repite entre sus
 * ofertas. A diferencia del EAN, no depende de la talla, así que es el
 * identificador correcto para una ficha que agrupa todas las tallas.
 */
export function productMpn(offers: { url: string }[]): string | undefined {
  const count = new Map<string, number>();
  for (const o of offers) {
    const m = MPN[o.url];
    if (m) count.set(m, (count.get(m) ?? 0) + 1);
  }
  let best: string | undefined;
  let n = 0;
  for (const [k, v] of count) if (v > n) [best, n] = [k, v];
  return best;
}

// Código escrito en el título real de la oferta (sobre todo eBay, que no
// tiene feed con MPN): Nike "893873-100" / "IB5321-718", Puma "773346-02",
// adidas "KV2847" (solo si el título dice adidas). La consulta con más
// impresiones de Search Console (sep-oct 2026) es "893873 euros", el código
// de la camiseta de Francia 2018 que solo figura en el título de eBay.
const NIKE_CODE = /\b((?:[A-Z]{2}\d{4}|\d{6})-\d{3})\b/;
const PUMA_CODE = /\b(\d{6}-\d{2})\b/;
const ADIDAS_CODE = /\b([A-Z]{2}\d{4})\b/;

export function titleCode(title: string): string | undefined {
  const t = title.toUpperCase();
  return t.match(NIKE_CODE)?.[1] ?? t.match(PUMA_CODE)?.[1] ?? (t.includes("ADIDAS") ? t.match(ADIDAS_CODE)?.[1] : undefined);
}

/** Código del fabricante de una ficha: el MPN del feed y, si no hay, el que
 *  aparece en los títulos de sus ofertas, solo si es UNO (dos códigos
 *  distintos suelen ser versión jugador y aficionado mezcladas). */
export function productCode(offers: { url: string; title?: string }[]): string | undefined {
  const mpn = productMpn(offers);
  if (mpn) return mpn;
  const codes = new Set(offers.map((o) => (o.title ? titleCode(o.title) : undefined)).filter(Boolean));
  return codes.size === 1 ? [...codes][0] : undefined;
}

type Coded = { id: string; offers: readonly { url: string; title?: string; imageUrl?: string }[] };

// Nike "fq8331-800", Puma "109139-01", adidas "ie1802", y el genérico.
const SKU_TAIL = /-([a-z]{2}\d{4}-\d{3}|\d{6}-\d{2}|(?=[a-z0-9]*\d)(?=[a-z0-9]*[a-z])[a-z0-9]{5,12}|\d{6,})$/;
/** Código de fabricante de una ficha de equipamiento que se puede MOSTRAR
 *  (texto, <title>, JSON-LD `mpn`): el MPN del feed o, si no, el de gearCode
 *  solo con forma de código real de adidas ("IE1802"), Nike ("FQ8331-800",
 *  "893873-100") o Puma ("107771-01"). gearCode a secas también devuelve
 *  restos del nombre de la foto ("2025-12", "033200-FTW") que sirven para
 *  desempatar títulos pero no como dato. */
export function gearMpn(item: Coded): string | undefined {
  const mpn = productMpn([...item.offers]);
  if (mpn) return mpn.toUpperCase();
  const c = gearCode(item);
  return c && /^(?:[A-Z]{2}\d{4}(?:-\d{3})?|\d{6}-\d{2,3})$/.test(c) ? c : undefined;
}

export function gearCode(item: Coded): string | undefined {
  const mpn = productMpn([...item.offers]);
  if (mpn) return mpn.toUpperCase();
  const m = item.id.match(SKU_TAIL);
  if (m) return m[1].toUpperCase();
  // Ropa/equipamiento: la referencia del fabricante va en el nombre de la
  // foto ("acerbis_0012185.041_...", "3814_89_glasgow_2_0"), la misma clave
  // estable de gear_ids.json.
  for (const o of item.offers) {
    const raw = o.imageUrl ?? "";
    const inner = raw.includes("url=") ? (new URLSearchParams(raw.slice(raw.indexOf("?") + 1)).get("url") ?? raw) : raw;
    const file = inner.split("?")[0].split(/[/:]/).pop()?.replace(/\.(jpe?g|png|webp)$/i, "") ?? "";
    const rest = file.replace(/^[a-z]+[_-]/i, "");
    const m = rest.match(/^([a-z]{0,3}\d{3,}[a-z0-9]*)[_.-]([0-9a-z]{2,3})(?=[_.-]|$)/i) ?? rest.match(/()([a-z]{1,3}\d{4,}[a-z0-9]*)/i);
    if (m) return (m[1] ? `${m[1]}-${m[2]}` : m[2]).toUpperCase();
  }
  return undefined;
}

/** Todos los códigos por los que se encuentra una ficha en los buscadores: los
 *  de los feeds, los de los títulos y el que muestra la ficha. Sin separadores
 *  ("ib5321718"), como los compara hasWords (search/words.ts). */
export function searchCodes(item: Coded): string | undefined {
  const all = [...item.offers.flatMap((o) => [mpnFor(o.url), o.title && titleCode(o.title)]), gearMpn(item)];
  return [...new Set(all.map((c) => c?.toLowerCase().replace(/[^a-z0-9]/g, "")).filter(Boolean))].join(" ") || undefined;
}
