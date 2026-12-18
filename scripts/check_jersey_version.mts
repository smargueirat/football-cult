// Chequeo del detector de versión jugador/hincha:
//   npx tsx scripts/check_jersey_version.mts
import assert from "node:assert";
import { offerVersion, splitByVersion } from "../src/lib/jerseyVersion";

const player = (store: string, title: string) =>
  assert.strictEqual(offerVersion({ store, title }), "player", `deberia ser jugador: ${title}`);
const fan = (store: string, title: string) =>
  assert.strictEqual(offerVersion({ store, title }), "fan", `deberia ser hincha: ${title}`);

// Señales inequívocas, en cualquier tienda
player("eBay", "Netherlands Away Player Version Football Jersey 2026 World Cup");
player("eBay", "Germany 2022 Away Adidas Authentic Soccer Jersey - Player Issue");
player("AdidasES", "Camiseta Real Madrid HEAT.RDY 25/26");
player("FootStoreFR", "Maillot Nike Dri-FIT ADV PSG 2025");
player("eBay US", "USMNT 2026 Home On-Field Jersey");

// "Authentic" en tienda oficial = gama de jugador
player("AdidasES", "Camiseta primera equipacion Italia 2024 Authentic");
player("FootStoreES", "Camiseta Authentic Espana Segunda Equipacion");
player("SportIsGoodFR", "Maillot Exterieur Authentique France 2025");

// El caso que rompia todo: en un marketplace "authentic" es "no es falsa"
fan("eBay", "Adidas LAFC Away Authentic Soccer Jersey 2023/24 - 100% Authentic");
fan("eBay ES", "Camiseta Barcelona 2025 autentica nueva con etiquetas");
fan("Amazon", "Authentic Real Madrid Home Shirt 2025/26");

// Normales
fan("AdidasES", "Camiseta segunda equipacion Columbus Crew 2025/26");
fan("FootStoreES", "Camiseta 1a Equipacion San Diego FC 2025/26");
fan("eBay", "");

const g = splitByVersion([
  { store: "AdidasES", title: "Italia 2024 Authentic" },
  { store: "AdidasPT", title: "Camisola Principal Oficial 2024 da Italia" },
]);
assert.strictEqual(g.player.length, 1);
assert.strictEqual(g.fan.length, 1);
assert.strictEqual(g.mixed, true);

console.log("OK: detector de version jugador/hincha");

// Manga larga vs corta: el segundo atributo que colisionaba igual.
import { offerSleeve, variantKey } from "../src/lib/jerseyVersion";
assert.strictEqual(offerSleeve({ title: "Camiseta manga larga Barcelona" }), "long");
assert.strictEqual(offerSleeve({ title: "Maillot manches longues FC Barcelone" }), "long");
assert.strictEqual(offerSleeve({ title: "Maglia maniche lunghe Inter" }), "long");
assert.strictEqual(offerSleeve({ title: "Camiseta segunda equipacion FC Barcelone" }), "short");
// " LS " suelto no cuenta: aparece en nombres y codigos
assert.strictEqual(offerSleeve({ title: "Camiseta LS Lopez 2025" }), "short");
// "M/L": manga larga en tienda (Futbol Emotion), talla en un marketplace
assert.strictEqual(offerSleeve({ store: "Futbol Emotion", title: "Camiseta adidas Real Madrid Primera Equipación M/L 2025-2026" }), "long");
assert.strictEqual(offerSleeve({ store: "eBay", title: "Leeds United adults M/L 2011 home football shirt" }), "short");
assert.strictEqual(variantKey({ store: "AdidasES", title: "Italia Authentic manga larga" }), "player|long");
assert.strictEqual(variantKey({ store: "eBay", title: "Italy 2024 home shirt" }), "fan|short");
console.log("OK: manga y clave de variante");

// 2026-12-18: gamas de jugador que no se leían, y "Pre-Match" que no lo es.
player("Futbolmania", "Camiseta Nike 2a Brasil Match 26 Aero-Fit");
player("Subside Sports", "Nike Atletico Madrid Dri-Fit ADV Match Home Shirt 2025-2026");
player("Subside Sports", "Kappa Fiorentina Kombat Pro Home Shirt 2025-2026");
fan("Futbol Emotion", "Camiseta Puma Manchester City Pre-Match 2025-2026");
fan("AdidasPT", "SL Benfica Pre-Match Jersey");
fan("eBay", "Real Madrid match worn style shirt"); // en un marketplace "match" no es la gama

// Regla del precio (resolveVersions): sin señal en el título, 30 % o más por
// encima del precio de lista de aficionado de la marca = jugador.
import { resolveVersions, withMpnVersions } from "../src/lib/jerseyVersionResolve";
const filler = Array.from({ length: 20 }, (_, i) => ({
  id: `x${i}-home-202627`, season: "2026/27", typeKey: "home", brand: "adidas",
  offers: [{ store: "FootStoreES", url: `u${i}`, title: "Camiseta primera equipación", price: 100, currency: "EUR" }],
}));
const probe = (title: string, price: number, extra: Partial<(typeof filler)[0] & { ageGroup: string }> = {}) =>
  offerVersion(resolveVersions([...filler, { ...filler[0], id: "t-home-202627", ...extra, offers: [{ store: "AdidasES", url: "t", title, price, currency: "EUR" }] }]).at(-1)!.offers[0]);
assert.strictEqual(probe("Camiseta tercera equipación Liverpool FC 26/27 Oficial", 150), "player");
assert.strictEqual(probe("Camiseta primera equipación Gales 26", 100), "fan");
assert.strictEqual(probe("Puma Portugal 2026 Home Shirt with Ronaldo 7", 150), "fan"); // nombre impreso
assert.strictEqual(probe("Camiseta manga larga", 150), "fan"); // la manga larga cuesta más
assert.strictEqual(probe("Camiseta niño", 150, { ageGroup: "kids" }), "fan"); // solo adulto
assert.strictEqual(probe("Camiseta portero", 150, { id: "t-goalkeeper-202627", typeKey: "goalkeeper" }), "fan");
assert.strictEqual(probe("Camiseta 1990", 150, { season: "1990", typeKey: "retro", id: "t-retro-1990-home" }), "fan");
// Código de fabricante: misma prenda que la de jugador, a ±15 % y misma moneda.
const mpn = (u: string) => ({ a: "JY1", b: "JY1", c: "JY1", d: "JY2" })[u];
const byMpn = withMpnVersions(
  { id: "m-home-202627", season: "2026/27", typeKey: "home", offers: [
    { store: "AdidasES", url: "a", title: "Camiseta Authentic", price: 150, currency: "EUR" },
    { store: "AdidasPT", url: "b", title: "Camiseta", price: 135, currency: "EUR" },
    { store: "AdidasPT", url: "c", title: "Camiseta", price: 90, currency: "EUR" },
    { store: "AdidasPT", url: "d", title: "Camiseta", price: 150, currency: "EUR" },
  ] },
  mpn,
).offers.map(offerVersion);
assert.deepStrictEqual(byMpn, ["player", "player", "fan", "fan"]);
console.log("OK: versión por precio");
