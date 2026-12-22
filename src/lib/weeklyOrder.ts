// Orden que cambia una vez por semana (pedido 12-22: "siempre entro y veo el
// mismo orden"). Solo desempata: lo más atractivo (equipos más populares,
// fichas con más tiendas) sigue primero; lo que cambia es el orden DENTRO de
// cada nivel. Determinista por semana para que servidor y navegador coincidan.

/** Semana actual, de lunes a domingo (UTC). */
export const orderWeek = (now = Date.now()) => Math.floor((now / 86_400_000 + 3) / 7);

/** Puesto pseudoaleatorio de `key` en esa semana (FNV-1a). */
export function weekRank(key: string, week: number): number {
  let h = 0x811c9dc5;
  for (const c of `${week}:${key}`) h = Math.imul(h ^ c.charCodeAt(0), 0x01000193);
  return h >>> 0;
}
