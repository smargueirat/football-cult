// Talla filtrada en un listado -> precio y "mejor oferta" de las tiendas que
// la tienen (2026-12-14: filtro 40 y mejor precio en una tienda que solo
// tenía la 36). Un solo criterio para botas, guantes, pelotas, ropa y
// entrenamiento; las camisetas usan su propia lista cerrada (SIZES).

// Cada tienda escribe la misma talla a su manera: FootStore/SportIsGood ES
// "Talla 8" (guantes, pelotas) frente a "8"; adidas/Gigasport "40 1/2"
// frente a "40.5"; ForumSport "XXL"/"XXXL" frente a "2XL"/"3XL". Los
// tercios de adidas ("40 2/3") son tallas reales distintas y no se tocan.
export function canonSize(s: string): string {
  return s
    .replace(/^(talla|tail+e)\s+/i, "")
    .replace(/^(\S+) \/ \1$/, "$1") // conjuntos de PlanetFoot: "S / S" (parte de arriba / de abajo)
    .replace(/^(\d+) 1\/2$/, "$1.5")
    .replace(/^XXXL$/i, "3XL")
    .replace(/^XXL$/i, "2XL");
}

// Letras primero (en su orden), después números por valor, el resto al final.
const LETTERS = ["4XS", "3XS", "2XS", "XXS", "XS", "S", "M", "L", "XL", "2XL", "3XL", "4XL", "5XL"];
export function sizeSortKey(s: string): number {
  const i = LETTERS.indexOf(s.toUpperCase());
  if (i !== -1) return i;
  const n = parseFloat(s);
  return Number.isNaN(n) ? 1000 : LETTERS.length + n;
}

export function sortedSizes(sizes: Iterable<string>): string[] {
  return [...new Set([...sizes].map(canonSize))].sort((a, b) => sizeSortKey(a) - sizeSortKey(b) || a.localeCompare(b));
}

type Sized = { sizes: string[]; price: number; priceMax?: number; sizePrices?: { size: string; price: number; url?: string }[] };

// Solo las ofertas que tienen alguna de las tallas pedidas (sin tallas = no
// cuenta como "tiene tu talla"). Si la tienda cobra distinto por talla
// (sizePrices), el precio pasa a ser el de esas tallas, no el de la más
// barata de todas, y el selector de la ficha solo ofrece esas.
export function offersWithSize<O extends Sized>(offers: readonly O[], wanted: readonly string[]): O[] {
  const want = new Set(wanted.map(canonSize));
  const has = (s: string) => want.has(canonSize(s));
  return offers.flatMap((o) => {
    if (!o.sizes.some(has)) return [];
    const sp = o.sizePrices?.filter((x) => has(x.size));
    if (!sp?.length) return [o];
    const lo = Math.min(...sp.map((x) => x.price));
    const hi = Math.max(...sp.map((x) => x.price));
    return [{ ...o, price: lo, priceMax: hi > lo ? hi : undefined, sizePrices: sp }];
  });
}

// Aviso en la ficha cuando se llega con talla filtrada (ropa, guantes,
// pelotas: "taille", no "pointure" como en botas).
export const SIZE_SCOPE: Record<string, { only: string; all: string; back: string }> = {
  es: { only: "Solo tiendas con talla {s}", all: "Ver todas las tiendas", back: "Solo talla {s}" },
  en: { only: "Only stores with size {s}", all: "Show all stores", back: "Only size {s}" },
  pt: { only: "Só lojas com tamanho {s}", all: "Ver todas as lojas", back: "Só tamanho {s}" },
  fr: { only: "Seulement les boutiques avec la taille {s}", all: "Voir toutes les boutiques", back: "Taille {s} seulement" },
  it: { only: "Solo negozi con la taglia {s}", all: "Vedi tutti i negozi", back: "Solo taglia {s}" },
};
