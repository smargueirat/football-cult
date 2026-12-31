// Lo que la gente escribe en los buscadores: que encuentre y que derive. Sin red.
import { products, type TeamKey } from "../src/data/products";
import { bootProducts } from "../src/data/boots";
import { ticketProducts } from "../src/data/tickets";
import { gloveProducts } from "../src/data/gloves";
import { ballProducts } from "../src/data/balls";
import { apparelProducts } from "../src/data/apparel";
import { trainingProducts } from "../src/data/training";
import { catalogData } from "../src/lib/catalogSeed";
import { slimGear } from "../src/lib/gearList";
import { localizeGearModel } from "../src/lib/gearText";
import { gearMpn, productCode } from "../src/lib/offerGtin";
import { hasWords, bootHay, gearHay, jerseyHay, sectionForQuery, splitWords, ticketHay } from "../src/lib/search/words";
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

// El enlace a otra sección lleva la búsqueda: lo que nombra la sección no puede vaciarla.
const { jerseys: J, boots: B } = catalogData();
const GEAR = { guantes: gloveProducts, pelotas: ballProducts, ropa: apparelProducts, entrenamiento: trainingProducts };
const hays: Record<string, string[]> = {
  botas: B.map(bootHay),
  tickets: ticketProducts.map(ticketHay),
  ...Object.fromEntries(Object.entries(GEAR).map(([s, items]) => [s, slimGear(items).map((i) => gearHay(i, localizeGearModel(i.model, i.brand, "es"), s))])),
};
const count = (s: string, q: string) => hays[s].filter((h) => hasWords(h, splitWords(q))).length;
const NAMES: Record<string, [string, string]> = {
  guantes: ["predator", "guante guantes glove gloves luva luvas gant gants guanti"],
  pelotas: ["adidas", "pelota pelotas balon balones ball balls bola bolas ballon ballons pallone palloni"],
  tickets: ["madrid", "entrada entradas ticket tickets ingresso ingressos bilhete bilhetes billet billets biglietto biglietti"],
  ropa: ["nike", "short shorts pantalon pantalones pantaloncini campera camperas chaqueta chaquetas jacket jackets buzo buzos sudadera sudaderas hoodie hoodies medias calcetines socks chandal tracksuit poleras mochila mochilas canilleras espinilleras calcao meias jaqueta jaquetas veste"],
  botas: ["nike", "bota botas botin botines chuteira chuteiras boot boots cleats crampons scarpe scarpa scarpini"],
};
for (const [s, [term, names]] of Object.entries(NAMES))
  for (const w of names.split(" ")) {
    ok(sectionForQuery(`${w} ${term}`)?.path === `/${s}`, `"${w} ${term}" no deriva a ${s}`);
    ok(count(s, `${w} ${term}`) > 0, `"${w} ${term}" llega vacía a ${s}`);
  }

// Buscar el código que muestra la ficha la encuentra, con o sin guion, y solo a las que lo tienen.
let coded = 0;
const finds = (hay: string, code: string | undefined, id: string) => {
  if (!code || code.replace(/[^A-Za-z0-9]/g, "").length < 5 || !/\d/.test(code)) return;
  coded++;
  for (const q of [code, code.replace(/[^A-Za-z0-9]/g, ""), code.replace(/[^A-Za-z0-9]/g, " ").toLowerCase()]) ok(hasWords(hay, splitWords(q)), `código "${q}" no encuentra ${id}`);
};
J.forEach((p) => finds(jerseyHay(p), productCode(p.offers), p.id));
B.forEach((b, i) => finds(hays.botas[i], gearMpn(bootProducts[i]), b.id));
for (const [s, items] of Object.entries(GEAR)) slimGear(items).forEach((p, i) => finds(hays[s][i], gearMpn(items[i]), p.id));
console.log(`${coded} fichas con código`);
const jc = (q: string) => J.filter((p) => hasWords(jerseyHay(p), splitWords(q))).length;
ok(jc("IQ1287") > 0 && jc("camiseta iq1287") === jc("IQ1287"), "IQ1287");
// Los números sueltos no son códigos: temporadas y modelos dan lo mismo que sin códigos.
for (const q of ["1993", "2025/26", "25/26", "real madrid 2025/26", "messi 10", "barcelona 100"]) ok(jc(q) === jerseys(q).length, `"${q}" trae camisetas por el código`);
for (const q of ["vapor 16", "predator 24", "tiempo 10", "future 8"]) ok(count("botas", q) === boots(q).length, `"${q}" trae botas por el código`);
if (bad) process.exit(1);
console.log("✓ buscadores");
