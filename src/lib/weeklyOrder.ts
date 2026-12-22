import type { Product } from "@/data/products";
import { getAgeGroup, kitOf } from "@/lib/productMeta";
import { countDistinctRetailers } from "@/lib/retailerFamily";

// Orden que cambia una vez por semana (pedido 12-22: "siempre entro y veo el
// mismo orden"). Solo desempata: lo más atractivo (equipos más populares,
// fichas con más tiendas) sigue primero; lo que cambia es el orden DENTRO de
// cada nivel. Determinista por semana para que servidor y navegador coincidan.

/** Semana actual, de lunes a domingo (UTC). */
export const orderWeek = (now = Date.now()) => Math.floor((now / 86_400_000 + 3) / 7);

/** Puesto pseudoaleatorio de `key` en esa semana (FNV-1a + mezcla). */
export function weekRank(key: string, week: number): number {
  let h = 0x811c9dc5;
  for (const c of `${week}:${key}`) h = Math.imul(h ^ c.charCodeAt(0), 0x01000193);
  // Mezcla final (murmur3): sin esto ids parecidos ("...-fg" / "...-ag") caían pegados.
  h = Math.imul(h ^ (h >>> 16), 0x85ebca6b);
  h = Math.imul(h ^ (h >>> 13), 0xc2b2ae35);
  return (h ^ (h >>> 16)) >>> 0;
}

/** Botas por atractivo: gama alta (tier 1+/1) que compara tiendas, el resto que
 *  compara, gama alta de una sola tienda y las demás. El nivel es una VENTAJA
 *  sobre el sorteo semanal, no un bloque fijo: en España (474 del primer nivel)
 *  las primeras 48 son casi todas de ahí; en Argentina (5) con bloques fijos
 *  abrirían siempre las mismas. */
export function orderBoots<T extends { id: string; tier: string | null; offers: readonly { store: string }[] }>(boots: T[], week: number): T[] {
  return boots
    .map((b) => {
      const level = (countDistinctRetailers(b.offers) > 1 ? 0 : 2) + (b.tier === "1+" || b.tier === "1" ? 0 : 1);
      return { b, score: weekRank(b.id, week) / 2 ** 32 + level * 0.1 };
    })
    .sort((x, y) => x.score - y.score)
    .map((x) => x.b);
}

const MATCH_KITS = new Set<string | undefined>(["home", "away", "third", "fourth"]);

/** Camisetas de UN equipo: rota cuál lo representa cada semana (con "más
 *  tiendas primero" a secas era siempre la misma: 16-19 de las primeras 24 se
 *  repetían). Primero las de partido de adulto que comparan, con ventaja para
 *  las de 3+ tiendas; después entrenamiento, arquero, niños y mujer que
 *  comparan; al final las de una sola tienda. */
export function orderJerseys<T extends Product>(jerseys: T[], week: number): T[] {
  return jerseys
    .map((p) => {
      const stores = countDistinctRetailers(p.offers);
      const main = getAgeGroup(p) === "men" && MATCH_KITS.has(kitOf(p));
      return { p, score: weekRank(p.id, week) / 2 ** 32 + (stores > 2 ? 0 : stores > 1 ? 0.5 : 4) + (main ? 0 : 2) };
    })
    .sort((x, y) => x.score - y.score)
    .map((x) => x.p);
}
