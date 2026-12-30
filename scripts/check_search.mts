// Lo que la gente escribe en los buscadores: que encuentre y que derive. Sin red.
import { products, type TeamKey } from "../src/data/products";
import { bootProducts } from "../src/data/boots";
import { hasWords, bootHay, jerseyHay, sectionForQuery, splitWords } from "../src/lib/search/words";
import { getAgeGroup } from "../src/lib/productMeta";

let bad = 0;
const ok = (c: boolean, m: string) => { if (!c) { bad++; console.error("✗ " + m); } };
const jerseys = (q: string) => products.filter((p) => hasWords(jerseyHay(p), splitWords(q)));
const boots = (q: string) => bootProducts.filter((b) => hasWords(bootHay(b), splitWords(q)));
const n = Object.fromEntries(
  ["boca", '"boca"', "camisetas de boca", "niño boca", "camiseta seleccion argentina", "boca 1993", "real madrid 25/26", "messi", "xeneize", "maglia italia", "japon", "arquero river", "camiseta adidas boca", "retro italia"].map((q) => [q, jerseys(q).length]),
);
const m = Object.fromEntries(["botines nike", "chuteiras puma", "scarpe adidas predator", "mercurial vapor 16", "botas de futbol joma"].map((q) => [q, boots(q).length]));
console.log(n, m);
for (const [q, c] of Object.entries({ ...n, ...m })) ok(c > 0, `"${q}" no encuentra nada`);
ok(n["boca"] === n['"boca"'] && n["boca"] === n["camisetas de boca"], "comillas o relleno cambian el resultado");
const team = (q: string, k: TeamKey) => ok(jerseys(q).every((p) => p.teamKey === k), `"${q}" trae otros equipos: ${jerseys(q).find((p) => p.teamKey !== k)?.id}`);
ok(n["real madrid 25/26"] === jerseys("real madrid 2025/26").length, "25/26 y 2025/26 dan distinto");
team("xeneize", "boca");
ok(jerseys("niño boca").every((p) => getAgeGroup(p) === "kids"), "niño boca trae adultos");
for (const [q, path] of [["guantes nike", "/guantes"], ["pelota mundial", "/pelotas"], ["entradas real madrid", "/tickets"], ["short boca", "/ropa"], ["botines", "/botas"]] as const) ok(sectionForQuery(q)?.path === path, `${q} -> ${path}`);
ok(!sectionForQuery("boca juniors"), "boca juniors no es una sección");
if (bad) process.exit(1);
console.log("✓ buscadores");
