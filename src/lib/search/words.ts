import type { Product, TeamKey, TypeKey } from "@/data/products";
import { getAgeGroup, isVintageRetro, kitOf, teamCategory, teamNames, typeNames } from "@/lib/productMeta";
import { fold } from "@/lib/search/typeahead";

// Texto en el que buscan los listados. Lo importan componentes de cliente:
// nada de src/data/ salvo tipos.

// Sinónimos latinoamericanos de la equipación: el texto de /es ya dice
// "primera/segunda equipación" y "portero", pero quien busque "titular",
// "suplente" o "arquero" tiene que seguir encontrando la camiseta.
const TYPE_SEARCH_ALIASES: Partial<Record<TypeKey, string>> = {
  home: "titular local",
  away: "suplente visitante alternativa",
  third: "alternativa",
  fourth: "cuarta 4th",
  goalkeeper: "arquero",
  retro: "antiguas clasicas vintage",
  prematch: "pre-match",
};

// Apodos y siglas con los que la gente busca de verdad: "xeneize" o
// "albiceleste" no aparecen en ningún título de tienda.
export const TEAM_SEARCH_ALIASES: Partial<Record<TeamKey, string>> = {
  boca: "xeneize bostero cabj",
  riverplate: "millonario carp",
  racingclub: "academia",
  independiente: "rojo diablos",
  sanlorenzo: "ciclon cuervo casla",
  estudiantes: "pincha",
  realmadrid: "merengue merengues blancos madridista",
  barcelona: "barca culer cule blaugrana fcb",
  atleticomadrid: "atleti colchonero colchoneros",
  athleticbilbao: "leones",
  realbetis: "verdiblanco",
  manutd: "man utd united red devils mufc",
  mancity: "man city citizens",
  arsenal: "gunners",
  chelsea: "blues",
  liverpool: "reds lfc",
  tottenham: "spurs",
  juventus: "juve bianconeri vecchia signora",
  acmilan: "rossoneri",
  intermilan: "nerazzurri",
  roma: "giallorossi",
  lazio: "biancocelesti",
  napoli: "partenopei",
  bayern: "bayern munich munchen fcb",
  dortmund: "bvb",
  psg: "psg paris saint-germain",
  intermiami: "messi",
  marseille: "om olympique",
  lyon: "ol olympique",
  argentina: "albiceleste afa messi scaloneta",
  brasil: "canarinha selecao verdeamarela cbf",
  francia: "les bleus",
  espana: "la roja",
  alemania: "die mannschaft dfb",
  inglaterra: "three lions",
  italia: "azzurri",
  uruguay: "celeste charruas",
  paisesbajos: "oranje holanda",
  portugal: "selecao das quinas",
  mexico: "tri",
  colombia: "cafeteros",
  chile: "la roja",
  estadosunidos: "usa usmnt",
  flamengo: "mengao",
  corinthians: "timao",
  palmeiras: "verdao",
  saopaulo: "tricolor paulista",
  santos: "peixe",
  atleticomineiro: "galo",
  cruzeiro: "raposa",
  vascodagama: "vasco gigante da colina",
  gremio: "tricolor gaucho",
  internacional: "colorado",
  colocolo: "cacique",
  chivas: "rebano sagrado",
  clubamerica: "aguilas",
  tigresuanl: "felinos",
  pumasunam: "universitarios",
  penarol: "manya carbonero",
  nacional: "bolso tricolor",
  celtic: "bhoys",
  rangers: "gers",
  benfica: "aguias encarnados",
  porto: "dragoes",
  sportingcp: "leoes sporting lisboa",
  galatasaray: "cimbom",
};

// Lo que la gente escribe para nombrar la cosa, en los cinco idiomas y con
// los nombres de Argentina, y las palabras de relleno.
const FILLER = "de del la el los las para futbol football foot soccer calcio futebol";
const JERSEY_WORDS = `camisetas camisas camisolas maillots maglia maglie shirts jerseys trikots remeras playeras ${FILLER}`;
const BOOT_WORDS = `botas botines botin tacos chimpunes tenis zapatos zapatillas chuteiras boots shoes cleats crampons chaussures scarpe scarpini scarpa ${FILLER}`;
const AGE_WORDS = {
  men: "hombres adultos men homem homme uomo",
  women: "mujeres damas women femenina feminina femme donna",
  kids: "ninos ninas infantil juniors kids youth crianca enfant bambino",
};
const CATEGORY_WORDS = { national: "selecciones seleccion selecao selections national team nazionale", club: "clubes clubs equipos" };

/** "Botín Nike, (FG)" -> ["botin", "nike", "fg"]. */
export const splitWords = (q: string) => fold(q).split(" ").filter(Boolean);
/** Todas las palabras, en cualquier orden y por su comienzo: "boca 1993" encuentra
 *  "Boca Juniors 1993-95"; "tri" no encuentra "Patria". `hay` ya pasó por fold(). */
export const hasWords = (hay: string, words: string[]) =>
  words.every((w, i) => hay.startsWith(w) || hay.includes(` ${w}`) || hasCode(hay, w) || hasCode(hay, (words[i - 1] ?? "") + w) || hasCode(hay, w + (words[i + 1] ?? ""))) ||
  hasCode(hay, words.join(""));

/** Código de fabricante, entero o su comienzo ("fq8446", "FQ8446-446"). Van en el
 *  texto con "#" delante y desde 5 letras: si no, "vapor 16" traía los Puma 16xxxx. */
export const isCode = (w: string) => w.length >= 5 && /\d/.test(w);
const hasCode = (hay: string, w: string) => isCode(w) && hay.includes(` #${w}`);

// Se arma una vez por ficha, no en cada tecla.
const cache = new WeakMap<object, string>();
function cached<T extends object>(item: T & { codes?: string }, build: () => string): string {
  let h = cache.get(item);
  if (h === undefined) cache.set(item, (h = fold(build()) + (item.codes ? ` #${item.codes.replaceAll(" ", " #")}` : "")));
  return h;
}

export function jerseyHay(p: Product & { codes?: string }): string {
  return cached(p, () => {
    // "retro" solo entra si es vintage de verdad: si no, traería reediciones
    // modernas etiquetadas "retro" por la minería. Las de 2007+ se buscan
    // por su equipación real (kitOf). El título de la tienda va siempre.
    const kit = kitOf(p);
    const types = [...(p.typeKey !== "retro" || isVintageRetro(p) ? [p.typeKey] : []), ...(p.typeKey === "retro" && kit ? [kit] : [])];
    return [
      ...Object.values(teamNames[p.teamKey]),
      TEAM_SEARCH_ALIASES[p.teamKey],
      JERSEY_WORDS,
      AGE_WORDS[getAgeGroup(p)],
      CATEGORY_WORDS[teamCategory[p.teamKey]],
      ...types.flatMap((k) => [...Object.values(typeNames[k]), TYPE_SEARCH_ALIASES[k]]),
      `${p.season} ${p.season.slice(2)}`, // "2025/26" y "25/26"
      p.brand,
      ...p.offers.map((o) => o.title),
    ].join(" ");
  });
}

export const bootHay = (b: { brand: string; model: string; codes?: string }) => cached(b, () => `${b.brand} ${b.model} ${BOOT_WORDS}`);

/** Guantes, pelotas, ropa, entrenamiento: el nombre de la tienda (ES o FR) y el traducido que se ve en la tarjeta. */
const GEAR_WORDS: Record<string, string> = {
  shorts: "shorts pantalon corto pantalones cortos bermudas calcao calcoes pantaloncini",
  jacket: "camperas chaquetas jackets jaquetas vestes giacche",
  pants: "pantalones joggings pants calcas pantaloni",
  socks: "medias calcetines socks meias chaussettes calzettoni",
  sweatshirt: "buzos sudaderas hoodies poleras sweatshirts felpe",
  polo: "polos chombas",
  set: "conjuntos chandal tracksuits survetements tute",
  tshirt: "remeras camisetas",
  shinguards: "canilleras espinilleras",
  bag: "bolsos mochilas",
};
/** Lo que nombra la sección entera: "guantes predator" en Guantes busca predator. */
const SECTION_WORDS: Record<string, string> = {
  guantes: "guantes gloves luvas gants guanti portero",
  pelotas: "pelotas balones balls bolas ballons palloni pallone",
};
export const gearHay = (i: { brand: string; model: string; type?: string; codes?: string }, shown: string, section = "") =>
  cached(i, () => `${i.brand} ${i.model} ${shown} ${GEAR_WORDS[i.type ?? ""] ?? ""} ${SECTION_WORDS[section] ?? ""} ${FILLER}`);
export const ticketHay = (t: { event: string; competition: string; venue: string; city?: string }) =>
  cached(t, () => `${t.event} ${t.competition} ${t.venue} ${t.city ?? ""} fc entradas tickets ingressos bilhetes billets biglietti biglietto ${FILLER}`);

const SECTIONS = [
  { path: "/guantes", key: "guantes", re: /^(guantes?|gloves?|luvas?|gants?|guanti)$/ },
  { path: "/pelotas", key: "pelotas", re: /^(pelotas?|balon(es)?|balls?|bolas?|ballons?|pallon[ei])$/ },
  { path: "/tickets", key: "tickets", re: /^(entradas?|tickets?|ingressos?|bilhetes?|billets?|bigliett[oi])$/ },
  { path: "/ropa", key: "ropa", re: /^(shorts?|pantalon(es)?|pantaloncini|camperas?|chaquetas?|jackets?|buzos?|sudaderas?|hoodies?|medias|calcetines|socks|chandal|tracksuits?|poleras?|mochilas?|canilleras|espinilleras|calcao|meias|jaquetas?|veste|short)$/ },
  { path: "/botas", key: "botas", re: /^(botas?|botin(es)?|chuteiras?|boots?|cleats|crampons|scarp[aei]|scarpini)$/ },
] as const;

/** Sección que nombra la búsqueda ("guantes boca" -> Guantes), para derivar cuando acá no hay nada. */
export const sectionForQuery = (q: string) => {
  const words = splitWords(q);
  return SECTIONS.find((s) => words.some((w) => s.re.test(w)));
};
