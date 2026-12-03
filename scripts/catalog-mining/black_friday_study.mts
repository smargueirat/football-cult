// Estudio "Black Friday 2026": compara el precio en EUR de cada oferta de camisetas
// el 10-nov, 28-nov y 2-dic usando data/price-history. Escribe los agregados
// (src/data/blackFriday2026.json) y la tabla completa (src/data/blackFriday2026.csv).
// Rehacer: npx tsx scripts/catalog-mining/black_friday_study.mts
import fs from "node:fs";
import { products } from "../../src/data/products";
import { isVintageRetro, isClassicKit } from "../../src/lib/productMeta";
import { archive, offerKey } from "../../src/lib/priceArchive";

const D0 = "2026-11-10", D1 = "2026-11-28", D2 = "2026-12-02", EPS = 0.005;
const a = archive();
const at = (pts: { d: string; p: number }[], d: string) => {
  let r: { d: string; p: number } | null = null;
  for (const x of pts) { if (x.d <= d) r = x; else break; }
  return r;
};
const med = (v: number[]) => { const s = [...v].sort((x, y) => x - y); return s.length ? s[Math.floor(s.length / 2)] : 0; };
type Row = { id: string; store: string; group: string; p0: number; p1: number; p2: number };
const rows: Row[] = [];
for (const p of products) {
  const group = isVintageRetro(p) ? "retro" : isClassicKit(p) ? "clasica" : "actual";
  for (const o of p.offers) {
    const pts = a.byKey.get(offerKey(o.url)); if (!pts) continue;
    const eur = pts.filter((x) => x.c === "EUR");
    const b = at(eur, D0), m = at(eur, D1), n = at(eur, D2);
    if (b && m && n) rows.push({ id: p.id, store: o.store, group, p0: b.p, p1: m.p, p2: n.p });
  }
}
const down = (r: Row) => r.p1 < r.p0 * (1 - EPS);
const up = (r: Row) => r.p1 > r.p0 * (1 + EPS);
const depth = (rs: Row[]) => +med(rs.filter(down).map((r) => (1 - r.p1 / r.p0) * 100)).toFixed(1);
const agg = (rs: Row[]) => ({ n: rs.length, down: rs.filter(down).length, up: rs.filter(up).length, medianDropPct: depth(rs) });
const groups: Record<string, Row[]> = {};
for (const r of rows) (groups[r.store] ??= []).push(r);
const byStore = Object.entries(groups)
  .map(([store, rs]) => ({ store, ...agg(rs) })).filter((s) => s.n >= 50).sort((x, y) => y.down / y.n - x.down / x.n);
const dn = rows.filter(down);
const out = {
  dates: { before: D0, blackFriday: D1, after: D2 },
  generated: new Date().toISOString().slice(0, 10),
  total: agg(rows),
  byGroup: Object.fromEntries(["actual", "clasica", "retro"].map((g) => [g, agg(rows.filter((r) => r.group === g))])),
  byStore,
  deep30: dn.filter((r) => r.p1 <= r.p0 * 0.7).length,
  droppedBackToBase: dn.filter((r) => r.p2 >= r.p0 * (1 - EPS)).length,
  droppedStill5: dn.filter((r) => r.p2 <= r.p0 * 0.95).length,
  droppedN: dn.length,
  actualRoseAfter: rows.filter((r) => r.group === "actual" && r.p2 > r.p1 * (1 + EPS)).length,
};
fs.writeFileSync("src/data/blackFriday2026.json", JSON.stringify(out, null, 1));
fs.writeFileSync("src/data/blackFriday2026.csv",
  "product_id,store,group,price_eur_2026-11-10,price_eur_2026-11-28,price_eur_2026-12-02\n" +
  rows.map((r) => [r.id, r.store, r.group, r.p0, r.p1, r.p2].join(",")).join("\n") + "\n");
console.log(JSON.stringify(out).slice(0, 1500));
