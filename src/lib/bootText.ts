import type { HubLocale } from "@/data/teamMeta";

// Nombre de una bota fuera de /es (2027-01-01). gearText.ts solo traduce lo que
// va ANTES de la marca, y 900 botas quedaban en castellano: adidas describe la
// superficie al final ("Bota de fútbol con lengüeta plegable PREDATOR CLUB
// césped natural seco / multisuperficie") y FutbolEmotion escribe "Niño". Acá se
// sacan del título las frases conocidas, queda el modelo tal cual lo escribe la
// tienda y se arma de nuevo: tipo + modelo, detalles, superficie.
type Loc = Exclude<HubLocale, "es">;
type Words = Record<Loc, string>;
const w = (en: string, pt: string, fr: string, it: string): Words => ({ en, pt, fr, it });
// "ñ", "ü" y compañía no son \w: los bordes van por letra Unicode.
const re = (src: string) => new RegExp(`(?<![\\p{L}\\d])(?:${src})(?![\\p{L}\\d])`, "giu");

const SHOE = "botas?|botines?|calzado|zapatillas?|zapatos?|chaussures|chuteiras?";
const NOUNS: [RegExp, Words][] = [
  [re(`(?:${SHOE}) (?:de f[uú]tbol )?(?:indoor|de interior|de f[uú]tbol sala|de futsal)|(?:${SHOE}) de f[uú]tbol sala|para f[uú]tbol sala`), w("Futsal shoes", "Chuteiras de futsal", "Chaussures de futsal", "Scarpe da calcetto")],
  [re(`(?:${SHOE}) de (?:f[uú]tbol|football|futebol)|botas?|botines?|chuteiras?`), w("Football boots", "Chuteiras", "Chaussures de football", "Scarpe da calcio")],
  [re(SHOE), w("Shoes", "Tênis", "Chaussures", "Scarpe")],
];
const WHO: [RegExp, Words][] = [
  [re("(?:para )?(?:mini )?beb[eé]s?(?: niños?)?|(?:para )?mini niños?|ligeros mini niño"), w("Baby", "bebê", "bébé", "neonato")],
  [re("(?:para |de )?(?:niñoo?s?|niñas?|infantil(?:es)?|adolescentes|enfants?)"), w("Kids'", "infantil", "enfant", "bambino")],
  [re("(?:para |de )?(?:mujer(?:es)?|femme)"), w("Women's", "feminina", "femme", "donna")],
  [re("(?:para |de )?(?:hombres?|homme)"), w("Men's", "masculina", "homme", "uomo")],
];
const DETAILS: [RegExp, Words][] = [
  [re("sin cordones|sans lacets"), w("laceless", "sem cadarço", "sans lacets", "senza lacci")],
  [re("(?:con )?leng[uü]eta(?: plegable| abatible)?|com língua dobrada"), w("fold-over tongue", "língua dobrável", "languette rabattable", "linguetta ripiegabile")],
  [re("(?:de )?(?:caña media|media caña|corte medio)"), w("mid cut", "cano médio", "tige mi-haute", "taglio medio")],
  [re("con velcro|con correa autoadherente"), w("hook-and-loop strap", "fecho de velcro", "fermeture auto-agrippante", "chiusura a strappo")],
  [re("de piel|de cuero"), w("leather", "couro", "cuir", "pelle")],
  [re("sint[eé]ticas?(?= (?:niño|nike|adidas|puma|sin))|sint[eé]ticas(?=$)"), w("synthetic", "sintética", "synthétique", "sintetico")],
  [re("para porteros?"), w("goalkeeper", "goleiro", "gardien", "portiere")],
];
const HARD = w("firm ground", "campo seco", "terrain sec", "terreni compatti");
const SOFT = w("soft ground", "campo molhado", "terrain gras", "terreni morbidi");
const FAKE = w("artificial grass", "grama sintética", "terrain synthétique", "erba sintetica");
const MULTI = w("multi-ground", "multissuperfície", "multi-surfaces", "multisuperficie");
const GROUND: [RegExp, Words][] = [
  [re("(?:de |para )?(?:c[eé]sped|pasto) natural h[uú]medo|(?:para )?terreno blando"), SOFT],
  [re("(?:de |para )?c[eé]sped (?:natural )?seco|(?:para )?(?:terreno )?firme"), HARD],
  [re("(?:de |para )?(?:c[eé]sped|pasto|terreno|cancha|piso|superficie) (?:artificial|sint[eé]tic[oa])(?: de 2\\.ª y 3\\.ª generación)?|artificial(?! grass)"), FAKE],
  [re("(?:de |para )?(?:multisuperficies?|multi-?terreno|multisuelo|vers[aá]til)"), MULTI],
  [re("(?:de |para )?moqueta"), w("turf", "society", "turf", "turf")],
  [re("(?:de |para )?c[eé]sped(?: natural)?"), w("grass", "grama", "herbe", "erba")],
  [/(?<!top |super |supersala |joma )(?<![\p{L}\d])sala(?: indoor)?$/giu, w("indoor", "futsal", "salle", "indoor")],
];
// Relleno que la suela ya dice ("con tacos … FG") o que no distingue nada.
const DROP = re("(?:bajas )?con tacos(?: bajos)?|ligeros|de competición|año nuevo lunar(?=$)");
const COLOUR: Record<string, Words> = {
  noir: w("black", "preto", "noir", "nero"),
  jaune: w("yellow", "amarelo", "jaune", "giallo"),
};

/** null = no había nada que traducir: vale el glosario de gearText.ts. `bare`: sin tipo ni superficie, que el título SEO ya pone. */
export function bootTitle(model: string, locale: HubLocale, bare = false): string | null {
  if (locale === "es") return null;
  let rest = model.normalize("NFC");
  const take = (table: [RegExp, Words][], all = false) => {
    const found: string[] = [];
    for (const [r, words] of table) {
      if (!all && found.length) break;
      const next = rest.replace(r, " ");
      if (next !== rest) found.push(words[locale]);
      rest = next;
    }
    return found;
  };
  const ground = take(GROUND, true);
  const details = take(DETAILS, true);
  const [who] = take(WHO);
  let [noun] = take(NOUNS);
  if (!noun && !who && !ground.length && !details.length && rest.replace(DROP, "") === rest) return null;
  if (bare) noun = "";
  rest = rest
    .replace(DROP, " ")
    .replace(/(?<!\p{L})(?:premium )?para (?=["«\p{Lu}])/gu, "")
    .replace(re("noir|jaune"), (c) => COLOUR[c.toLowerCase()][locale])
    .replace(/\(\s*\)/g, " ")
    .replace(/\s+/g, " ")
    // Conectores y barras que quedaron colgando al sacar la superficie. La "Y" de "Y-3" se queda.
    .replace(/(?:\s*(?:\/|-|,|\s(?:y|o|de|para|con)))+(?=\s*$)/giu, "")
    .replace(/ \/ (?=\S+$)/, " ")
    .replace(/^\s*(?:de|para|con)\s/i, "")
    .trim();
  // En inglés "Kids' football boots X"; en el resto "Chuteiras infantil X" ->
  // detrás del tipo. Sin tipo en el título, detrás del modelo.
  const lower = (s: string) => s.charAt(0).toLowerCase() + s.slice(1);
  const head = noun && who ? (locale === "en" ? `${who} ${lower(noun)}` : `${noun} ${who}`) : (noun || "");
  const tail = !noun && who ? (locale === "en" ? `(${who.replace(/'s?$/, "").toLowerCase()})` : `(${who})`) : "";
  return [[head, rest, tail].filter(Boolean).join(" "), ...details, bare ? "" : ground.join(" / ")].filter(Boolean).join(", ");
}
