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
