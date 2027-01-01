// Chequeo del glosario de src/lib/gearText.ts:  npx tsx scripts/check_gear_text.mts
// Cubre lo que se rompió mientras se construía -- el orden del modificador
// en inglés, las traducciones malas del propio feed español, y que un
// prefijo desconocido caiga al texto original en vez de a medias.
import assert from "node:assert";
import { localizeGearModel as L, localizeGearColour as C } from "../src/lib/gearText";

const cases: [string, string, "es" | "en" | "pt" | "fr" | "it", string][] = [
  ["Pantalón corto Nike Dri-FIT - Noir", "Nike", "en", "Shorts Nike Dri-FIT - Black"],
  ["Pantalón corto Nike Dri-FIT - Noir", "Nike", "es", "Pantalón corto Nike Dri-FIT - Negro"],
  ["Cône d'entraînement Martes Termio - Multicolore", "Martes", "es", "Cono de entrenamiento Martes Termio - Multicolor"],
  // el feed español traduce mal desde el francés; el glosario lo corrige
  ["Cono de accionamiento Martes Termio - Multicolore", "Martes", "es", "Cono de entrenamiento Martes Termio - Multicolor"],
  ["Sudor Jako Base - Noir", "Jako", "es", "Sudadera Jako Base - Negro"],
  ["Gants de gardien Uhlsport Speed Contact - Blanc", "Uhlsport", "it", "Guanti da portiere Uhlsport Speed Contact - Bianco"],
  // modificador componible: "chasuble" + "reversible"
  ["Chasuble réversible Acerbis Gamos - Bleu", "Acerbis", "en", "Reversible training bib Acerbis Gamos - Blue"],
  // en inglés el modificador va delante, en el resto detrás
  ["Pantalón corto mujer Jako Power - Bleu", "Jako", "en", "Women's shorts Jako Power - Blue"],
  ["Pantalón corto mujer Jako Power - Bleu", "Jako", "es", "Pantalón corto de mujer Jako Power - Azul"],
  // el título ya empieza por la marca: solo cambia el color
  ["adidas COPA Gloves CLB Guantes JH3790 - plata", "adidas", "en", "adidas COPA Gloves CLB Guantes JH3790 - Silver"],
  // segunda tanda: basura del feed, no francés ("plots de marquage" ->
  // "implantes de marcapasos", "haie" -> "seto antilesión")
  ["Kit de 25 implantes de marcapasos Sporti Pro - Jaune", "Sporti", "es", "Kit de 25 discos de marcaje Sporti Pro - Amarillo"],
  ["Seto antilesión Sporti Soft - Rouge", "Sporti", "en", "Soft training hurdle Sporti Soft - Red"],
  ["escala rítmica Sporti Agility - Bleu", "Sporti", "it", "Scala per agilità Sporti Agility - Blu"],
  // prefijo desconocido -> texto original intacto, nunca traducido a medias
  ["Cacharro rarísimo Xyz Modelo - Bleu", "Xyz", "en", "Cacharro rarísimo Xyz Modelo - Blue"],  // código de fabricante que distingue colorways con el mismo nombre
  ["Pantalón corto adidas Tiro 24 - Negro (IM9968)", "adidas", "en", "Shorts adidas Tiro 24 - Black (IM9968)"],
];

for (const [model, brand, locale, want] of cases) {
  assert.strictEqual(L(model, brand, locale), want, `[${locale}] ${model}`);
}
assert.strictEqual(C("Argenté", "pt"), "Prateado");
assert.strictEqual(C("Fucsia inventado", "en"), "Fucsia inventado");
console.log(`OK: ${cases.length + 2} casos`);

// Dos modificadores encadenados: "chaleco" + "reversible" + "de malla".
// Pelando uno solo esto quedaba sin traducir.
assert.strictEqual(
  L("Chaleco reversible de malla Precision - Rose", "Precision", "es"),
  "Chaleco reversible de malla Precision - Rosa",
);
assert.strictEqual(
  L("Chaleco reversible de malla Precision - Rose", "Precision", "it"),
  "Gilet reversibile in rete Precision - Rosa",
);
assert.strictEqual(
  L("Chaleco reversible de malla Precision - Rose", "Precision", "en"),
  "Reversible mesh gilet Precision - Pink",
);
console.log("OK: encadenado de modificadores");

// Botas fuera de /es (src/lib/bootText.ts): nada en castellano, el modelo intacto.
const boots: [string, "en" | "pt" | "fr" | "it", string | null][] = [
  ["Bota de fútbol con lengüeta plegable PREDATOR CLUB césped natural seco / multisuperficie", "en", "Football boots PREDATOR CLUB, fold-over tongue, firm ground / multi-ground"],
  ["Bota de fútbol F50 Hyperfast Elite Y-3 para césped natural seco para niños", "en", "Kids' football boots F50 Hyperfast Elite Y-3, firm ground"],
  ["Bota de fútbol F50 SPARKFUSION PRO de media caña para césped natural seco o artificial para mujer", "fr", "Chaussures de football femme F50 SPARKFUSION PRO, tige mi-haute, terrain sec / terrain synthétique"],
  ["adidas adiPure Elite FG Niño", "en", "adidas adiPure Elite FG (kids)"],
  ["adidas adiPure Elite FG Niño", "it", "adidas adiPure Elite FG (bambino)"],
  ["Zapatilla de fútbol Copa Gloro 2 moqueta", "pt", "Chuteiras Copa Gloro 2, society"],
  ["Nike Mercurial Vapor 17 Elite FG", "en", null],
  ["Joma Top Sala 2601 IC", "en", null],
];
const { bootTitle } = await import("../src/lib/bootText");
for (const [model, locale, want] of boots) assert.strictEqual(bootTitle(model, locale), want, `[${locale}] ${model}`);
console.log(`OK: ${boots.length} botas`);
