"use client";

import { isPriceDropped } from "@/lib/priceDrops";
import { useDeferredValue, useEffect, useMemo, useRef, useState } from "react";
import type { AgeGroup, CategoryKey, Product, TeamKey, TypeKey } from "@/data/products";
import {
  SIZES,
  availableSizes,
  bestOfferForCountry,
  brandNames,
  getAgeGroup,
  isVintageRetro,
  productPriceDropped,
  seasonSortValue,
  shipsToCountry,
  sortSafeOfferTotalInEUR,
  teamCategory,
  teamColors,
  teamFlags,
  teamNames,
  teamPopularity,
  typeNames,
} from "@/lib/productMeta";
import { isClassicKit, kitOf } from "@/lib/productMeta";
import type { BootProduct } from "@/data/boots";
import { useCatalogPool } from "@/lib/useCatalogPool";
import { bootOfferTotalInEUR } from "@/lib/offerMoney";
import { offerShipsTo, offersForCountry, shipsAnywhere } from "@/lib/productMeta";
import BootCard from "./BootCard";
import { offersWithSize } from "@/lib/sizeScope";
import { byMoreRetailers } from "@/lib/retailerFamily";
import { orderBoots, orderJerseys, weekRank } from "@/lib/weeklyOrder";
import {
  AGE_GROUP_FILTERS,
  BOOT_SIZES,
  BOOT_KIDS_SIZES,
  BRAND_FILTERS,
  QUICK_PICK_TEAMS,
  TYPE_FILTERS,
} from "@/lib/search/filterOptions";
import { BOOT_TIER_ORDER, type BootTier } from "@/lib/bootTier";
import { BOOT_GROUND_TYPE_ORDER, BootGroundType, bootMatchesGroundType } from "@/lib/bootGroundType";
import { bootLinesOf, isKidsBoot } from "@/lib/bootLines";
import ScrollArrowRow from "./ScrollArrowRow";
import SectionIcon from "./SectionIcon";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { splitPlaceholder } from "@/lib/convStrings";
import {
  CATALOG_PAGE_SIZE,
  PRICE_RANGE_MAX,
  PRICE_RANGE_MIN,
  SectionKey,
  useSearchFilter,
} from "@/lib/search/SearchFilterContext";
import { markCatalogVisited } from "@/lib/search/catalogVisit";
import { COLOR_LABEL_KEY, COLOR_ORDER, COLOR_SWATCH, type ColorKey } from "@/lib/colorClassify";
import PriceRangeSlider from "./PriceRangeSlider";
import { useCountry } from "@/lib/country/CountryContext";
import ProductCard from "./ProductCard";
import Chip from "./Chip";
import TeamBadge from "./TeamBadge";
import Portal from "./Portal";
import Link from "@/lib/i18n/LocaleLink";
import { SECTION_PATHS } from "@/lib/sections";

const SCROLL_KEY = "football-cult-catalog-scroll";

// Sinónimos latinoamericanos de la equipación: el texto de /es ya dice
// "primera/segunda equipación" y "portero", pero quien busque "titular",
// "suplente" o "arquero" tiene que seguir encontrando la camiseta.
const TYPE_SEARCH_ALIASES: Partial<Record<TypeKey, string>> = {
  home: "titular local",
  away: "suplente visitante alternativa",
  third: "alternativa",
  fourth: "cuarta 4th",
  goalkeeper: "arquero",
  prematch: "pre-match",
};

// Apodos y siglas con los que la gente busca de verdad: "xeneize" o
// "albiceleste" no aparecen en ningún título de tienda.
const TEAM_SEARCH_ALIASES: Partial<Record<TeamKey, string>> = {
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
  psg: "paris saint-germain",
  marseille: "om olympique",
  lyon: "ol olympique",
  argentina: "albiceleste afa",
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

// Saca tildes/diacríticos y pasa a minúsculas -- para que buscar "Japon"
// (sin acento, como escribe la mayoría) encuentre "Japón" igual, y para
// que la búsqueda no dependa de en qué idioma esté puesta la página.
function normalizeSearchText(text: string): string {
  return text
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
}


export interface SearchExplorerProps {
  // Fuerzan una sección (usado por las páginas de categoría dedicadas:
  // /clubes, /selecciones, /retro, /mujer, /ninos) evaluándose ya en el
  // primer render -- no dependen de un efecto post-hidratación, así el
  // HTML servido es correcto desde el vamos. undefined = comportamiento
  // normal del home, gobernado por los filtros interactivos del usuario.
  forcedCategory?: CategoryKey;
  forcedType?: TypeKey;
  forcedAgeGroup?: AgeGroup;
  forcedSection?: SectionKey;
  // Hubs (2026-10-09): recortan el catálogo de base y dejan el resto de
  // filtros y el orden funcionando encima. Botas: línea (/botas/linea/x),
  // niño (/botas/ninos) y sala (/botas/futbol-sala). Camisetas: equipo y
  // década (/retro/[equipo], /retro/decada/[d]).
  forcedBootLine?: string;
  forcedBootKids?: boolean;
  forcedBootGround?: BootGroundType;
  forcedTeam?: TeamKey;
  forcedDecade?: number;
  /** Clásicas (/clasicas): con forcedType "retro", tramo 2007-2019
   *  (isClassicKit) en vez de <= 2006. */
  forcedClassic?: boolean;
}

/** Primeras fichas (en el HTML) y adónde pedir el resto: ver catalogSeed.ts. */
/** Fichas del buscador con color y gama ya resueltos en el servidor (catalogTags.ts). */
export type CatalogJersey = Product & { colorKey: ColorKey };
export type CatalogBoot = BootProduct & { colorKey: ColorKey | null; tier: BootTier | null };

export interface CatalogSeed {
  jerseys: CatalogJersey[];
  boots: CatalogBoot[];
  jerseysTotal: number;
  bootsTotal: number;
  /** Semana del orden "relevance" (weeklyOrder.ts), fijada por el servidor para que el navegador ordene igual. */
  week: number;
  jerseysUrl?: string;
  bootsUrl?: string;
}

export default function SearchExplorer({
  forcedCategory,
  forcedType,
  forcedAgeGroup,
  forcedSection,
  forcedBootLine,
  forcedBootKids,
  forcedBootGround,
  forcedTeam,
  forcedDecade,
  forcedClassic,
  seed,
}: SearchExplorerProps & { seed: CatalogSeed }) {
  const { locale, t } = useLanguage();
  const {
    query,
    setQuery,
    typeFilter,
    toggleTypeFilter,
    setTypeFilter,
    categoryFilter,
    toggleCategoryFilter,
    setCategoryFilter,
    seasonFilter,
    toggleSeasonFilter,
    setSeasonFilter,
    ageGroupFilter,
    toggleAgeGroupFilter,
    setAgeGroupFilter,
    brandFilter,
    toggleBrandFilter,
    setBrandFilter,
    sizeFilter,
    toggleSizeFilter,
    setSizeFilter,
    bootSizeFilter,
    toggleBootSizeFilter,
    setBootSizeFilter,
    colorFilter,
    toggleColorFilter,
    setColorFilter,
    bootTierFilter,
    toggleBootTierFilter,
    setBootTierFilter,
    bootGroundTypeFilter,
    toggleBootGroundTypeFilter,
    setBootGroundTypeFilter,
    bootKidsFilter,
    setBootKidsFilter,
    sectionFilter,
    setSectionFilter,
    priceRange,
    setPriceRange,
    onSaleFilter,
    toggleOnSaleFilter,
    sortBy,
    setSortBy,
    activeFilterCount,
    clearAllFilters,
    visibleCount,
    setVisibleCount,
  } = useSearchFilter();
  const { countryCode } = useCountry();
  // Con filtros o búsqueda ya puestos (vienen de otra página) o varias tandas
  // de "Ver más" cargadas, hace falta el catálogo entero desde el principio.
  // También si las fichas del servidor (calculadas para España) no llenan la
  // primera página en el país del visitante: `short`, más abajo.
  const [short, setShort] = useState(false);
  const eager = short || activeFilterCount > 0 || query.trim() !== "" || sortBy !== "relevance" || visibleCount > CATALOG_PAGE_SIZE;
  const { items: products, full: jerseysFull } = useCatalogPool(seed.jerseys, seed.jerseysUrl, eager);
  const { items: bootProducts, full: bootsFull } = useCatalogPool(seed.boots, seed.bootsUrl, eager);
  const catalogFull = jerseysFull && bootsFull;
  const SEASONS = useMemo(() => Array.from(new Set(products.map((p) => p.season))).sort((a, b) => b.localeCompare(a)), [products]);
  const [filtersOpen, setFiltersOpen] = useState(false);
  const [sortOpen, setSortOpen] = useState(false);
  const sortButtonRef = useRef<HTMLButtonElement>(null);
  const sortPanelRef = useRef<HTMLDivElement>(null);
  // Sheet móvil de "Ordenar por": si no se exime del click-afuera, el
  // mousedown sobre una opción lo desmonta antes de que llegue el click.
  const sortSheetRef = useRef<HTMLDivElement>(null);
  const [sortPanelPos, setSortPanelPos] = useState({ top: 0, right: 0 });

  // Primer intento: dropdown posicionado con position:absolute dentro del
  // flujo normal de la página, cerrado con un listener de click-afuera por
  // ref. Se siguió reportando que en desktop tocar "Price: high to low" /
  // "Newest first" / "Oldest first" (las opciones de más abajo del panel,
  // justo donde el panel se superpone con la primera fila de tarjetas del
  // catálogo) no hacía nada -- mientras que "Relevance"/"Price: low to
  // high" (arriba del panel, sin superposición) sí andaban. Eso apunta a
  // que ProductCard3D (tiene su propio stacking context por el tilt 3D
  // con transform) termina ganándole al panel en esa franja, pese al
  // z-index más alto del panel. La forma de sacarse esa duda de encima
  // del todo es renderizar el panel con Portal (al final de <body>, como
  // ya se hace con el bottom sheet de Filters) en vez de confiar en
  // z-index relativo -- así queda garantizado por encima de cualquier
  // otro stacking context de la página, sea cual sea la causa real.
  useEffect(() => {
    if (!sortOpen || !sortButtonRef.current) return;
    const rect = sortButtonRef.current.getBoundingClientRect();
    setSortPanelPos({ top: rect.bottom + 8, right: window.innerWidth - rect.right });
  }, [sortOpen]);

  useEffect(() => {
    if (!sortOpen) return;
    const handleClickOutside = (e: MouseEvent) => {
      const target = e.target as Node;
      if (
        sortButtonRef.current &&
        !sortButtonRef.current.contains(target) &&
        sortPanelRef.current &&
        !sortPanelRef.current.contains(target) &&
        !sortSheetRef.current?.contains(target)
      ) {
        setSortOpen(false);
      }
    };
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, [sortOpen]);

  // ESC cierra el panel de filtros y el de orden, en cualquiera de las
  // dos versiones (bottom sheet mobile o dropdown desktop).
  useEffect(() => {
    if (!filtersOpen && !sortOpen) return;
    function handleEscape(e: KeyboardEvent) {
      if (e.key !== "Escape") return;
      setFiltersOpen(false);
      setSortOpen(false);
    }
    document.addEventListener("keydown", handleEscape);
    return () => document.removeEventListener("keydown", handleEscape);
  }, [filtersOpen, sortOpen]);

  // Marca que esta pestaña pasó por una página de catálogo -- ver
  // catalogVisit.ts. Cubre home, /clubes, /selecciones, /retro, /mujer,
  // /ninos y /botas de una sola vez (todas montan este componente).
  useEffect(() => {
    markCatalogVisited();
  }, []);

  // El input sigue atado a `query` (así el texto tipeado no se atrasa
  // nunca), pero el filtro pesado de abajo -- recorre las 5500+ camisetas
  // en cada letra -- usa esta versión "diferida": React la actualiza
  // después de la letra en sí, sin competir por el mismo frame. Sin
  // esto, cada tecla se sentía trabada en un celular real (~35-90ms de
  // bloqueo del hilo principal, medido).
  const deferredQuery = useDeferredValue(query);

  // Cuando una página de categoría fuerza una dimensión (prop), esa
  // dimensión ignora el filtro interactivo del usuario por completo --
  // se resuelve acá, no en un efecto, así el primer render (server y
  // cliente) ya es correcto.
  const effectiveTypeFilter = forcedType ? [forcedType] : typeFilter;
  const effectiveCategoryFilter = forcedCategory ? [forcedCategory] : categoryFilter;
  const effectiveAgeGroupFilter = forcedAgeGroup ? [forcedAgeGroup] : ageGroupFilter;
  const effectiveSection: SectionKey = forcedSection ?? sectionFilter;
  const effectiveBootKids = forcedBootKids ?? bootKidsFilter;
  const effectiveBootGrounds = useMemo(
    () => (forcedBootGround ? [forcedBootGround] : bootGroundTypeFilter),
    [forcedBootGround, bootGroundTypeFilter],
  );

  const results = useMemo(() => {
    const queryWords = normalizeSearchText(deferredQuery.trim())
      .split(/\s+/)
      .filter(Boolean);

    // Mismo recorte que en botas (más abajo): con talle filtrado, precio,
    // orden, envío y "mejor oferta" salen solo de las tiendas que lo tienen
    // (antes: filtro M y la tarjeta mostraba una tienda sin el M).
    const pool = sizeFilter.length === 0
      ? products
      : products.map((p) => ({ ...p, offers: p.offers.filter((o) => o.sizes.some((s) => sizeFilter.includes(s))) }));
    const filtered = pool.filter((p) => {
      // Cada palabra de la búsqueda tiene que aparecer en algún lado del
      // texto del producto (no las tres seguidas como una sola frase) --
      // así "boca 1993" encuentra "Boca Juniors 1993-95 Home Retro
      // Jersey" aunque "juniors" quede en el medio. Junta el nombre del
      // equipo y el tipo en los tres idiomas (no solo el de la página
      // actual) más el texto real de cada oferta -- así la búsqueda no
      // depende de en qué idioma esté puesta la página, y también
      // encuentra por jugador ("messi"), por variante ("pre-match") o
      // cualquier otra palabra que solo aparezca en el título tal como
      // lo puso la tienda, no en nuestros campos curados.
      const matchesQuery =
        queryWords.length === 0
          ? true
          : (() => {
              // La palabra "retro" (nuestra categoría interna, no el título
              // real de la tienda) solo entra al haystack cuando la prenda
              // es vintage de verdad -- si no, buscar "retro" traería
              // reediciones modernas etiquetadas typeKey:"retro" por error
              // de la minería. El título real de la oferta (offer.title)
              // sigue intacto siempre, diga lo que diga la tienda.
              // Las de 2007+ etiquetadas "retro" se buscan por su
              // equipación real (kitOf: "segunda", "away"...).
              const typeKeys = [
                ...(p.typeKey !== "retro" || isVintageRetro(p) ? [p.typeKey] : []),
                ...(p.typeKey === "retro" && kitOf(p) ? [kitOf(p)!] : []),
              ];
              const typeWords = typeKeys.flatMap((k) => [typeNames[k].es, typeNames[k].en, typeNames[k].pt, typeNames[k].fr, typeNames[k].it, TYPE_SEARCH_ALIASES[k] ?? ""]);
              const haystack = normalizeSearchText(
                [
                  teamNames[p.teamKey].es,
                  teamNames[p.teamKey].en,
                  teamNames[p.teamKey].pt,
                  teamNames[p.teamKey].fr,
                  teamNames[p.teamKey].it,
                  TEAM_SEARCH_ALIASES[p.teamKey] ?? "",
                  // "maglia italia" o "maillot boca": el sustantivo solo estaba en
                  // el título de las tiendas de ese idioma.
                  "camiseta camisa camisola maillot maglia shirt jersey trikot",
                  ...typeWords,
                  p.season,
                  ...p.offers.map((o) => o.title ?? ""),
                ].join(" ")
              );
              return queryWords.every((w) => haystack.includes(w));
            })();
      // "retro" además exige temporada 2006 o anterior -- una camiseta de
      // 2023/24 ya reemplazada por la actual no es "retro" en el sentido
      // en que el usuario espera navegar esa categoría (vintage real, no
      // "temporada pasada reciente").
      const matchesType =
        effectiveTypeFilter.length === 0 ||
        effectiveTypeFilter.some((tf) => {
          // Equipación por kitOf(): una "Segunda 2019/20" de eBay etiquetada
          // typeKey "retro" es segunda equipación igual (auditoría 12-17:
          // 3.627 fichas no salían en ningún chip de equipación).
          if (tf !== "retro") return kitOf(p) === tf;
          if (p.typeKey !== "retro") return false;
          return forcedClassic ? isClassicKit(p) : seasonSortValue(p.season) <= 2006;
        });
      const matchesCategory =
        effectiveCategoryFilter.length === 0 || effectiveCategoryFilter.includes(teamCategory[p.teamKey]);
      const matchesForced =
        (!forcedTeam || p.teamKey === forcedTeam) &&
        (!forcedDecade || Math.floor(seasonSortValue(p.season) / 10) * 10 === forcedDecade);
      const matchesSeason = seasonFilter.length === 0 || seasonFilter.includes(p.season);
      const matchesAgeGroup =
        effectiveAgeGroupFilter.length === 0 || effectiveAgeGroupFilter.includes(getAgeGroup(p));
      const matchesBrand =
        brandFilter.length === 0 || (!!p.brand && brandFilter.includes(p.brand));
      const matchesSize =
        sizeFilter.length === 0 || availableSizes(p).some((s) => sizeFilter.includes(s));
      const matchesColor =
        colorFilter.length === 0 || colorFilter.includes(p.colorKey);
      const matchesShipping = shipsToCountry(p, countryCode);
      const matchesOnSale = !onSaleFilter || productPriceDropped(p, countryCode);
      const matchesPriceRange = (() => {
        if (priceRange[0] === PRICE_RANGE_MIN && priceRange[1] === PRICE_RANGE_MAX) return true;
        const best = bestOfferForCountry(p, countryCode);
        if (!best) return false;
        const totalEUR = sortSafeOfferTotalInEUR(best);
        // Llevar la manija de arriba al tope del slider quita el límite
        // superior por completo (ver comentario en SearchFilterContext.tsx).
        const withinMax = priceRange[1] === PRICE_RANGE_MAX || totalEUR <= priceRange[1];
        return totalEUR >= priceRange[0] && withinMax;
      })();
      return (
        matchesQuery &&
        matchesType &&
        matchesCategory &&
        matchesForced &&
        matchesSeason &&
        matchesAgeGroup &&
        matchesBrand &&
        matchesSize &&
        matchesColor &&
        matchesShipping &&
        matchesPriceRange &&
        matchesOnSale
      );
    });

    if (sortBy === "relevance") {
      // No alcanza con ordenar por popularidad del equipo: eso deja todas
      // las camisetas de un mismo club juntas (ej. 15 del Real Madrid
      // seguidas) antes de pasar al próximo. El usuario pidió una MEZCLA:
      // los equipos más importantes tienen que aparecer primero, pero
      // intercalados entre sí, no en bloques por club. Agrupamos por
      // equipo, ordenamos los grupos por popularidad, y los intercalamos
      // round-robin (una camiseta de cada equipo por vuelta).
      const groups = new Map<TeamKey, Product[]>();
      for (const p of filtered) {
        const g = groups.get(p.teamKey);
        if (g) g.push(p);
        else groups.set(p.teamKey, [p]);
      }
      // Desempates con orden semanal (weeklyOrder.ts): más tiendas y equipos más populares siguen primero.
      const wk = seed.week;
      // Con una búsqueda escrita manda la que más tiendas compara; la sorpresa es para quien mira.
      const searching = deferredQuery.trim() !== "";
      for (const [team, g] of groups) groups.set(team, searching ? g.sort(byMoreRetailers) : orderJerseys(g, wk));
      const orderedGroups = [...groups.entries()].sort(
        ([teamA], [teamB]) =>
          teamPopularity(teamB) - teamPopularity(teamA) ||
          (searching ? teamNames[teamA][locale].localeCompare(teamNames[teamB][locale]) : weekRank(teamA, wk) - weekRank(teamB, wk)),
      );
      const mixed: Product[] = [];
      let round = 0;
      let remaining = filtered.length;
      while (remaining > 0) {
        for (const [, group] of orderedGroups) {
          if (round < group.length) {
            mixed.push(group[round]);
            remaining--;
          }
        }
        round++;
      }
      return mixed;
    }

    return [...filtered].sort((a, b) => {
      if (sortBy === "seasonNewest" || sortBy === "seasonOldest") {
        const diff = seasonSortValue(a.season) - seasonSortValue(b.season);
        return sortBy === "seasonNewest" ? -diff : diff;
      }
      const bestA = bestOfferForCountry(a, countryCode);
      const bestB = bestOfferForCountry(b, countryCode);
      const totalA = bestA ? sortSafeOfferTotalInEUR(bestA) : Infinity;
      const totalB = bestB ? sortSafeOfferTotalInEUR(bestB) : Infinity;
      return sortBy === "priceDesc" ? totalB - totalA : totalA - totalB;
    });
  }, [
    products,
    seed.week,
    deferredQuery,
    locale,
    effectiveTypeFilter,
    effectiveCategoryFilter,
    forcedTeam,
    forcedDecade,
    forcedClassic,
    seasonFilter,
    effectiveAgeGroupFilter,
    brandFilter,
    sizeFilter,
    colorFilter,
    priceRange,
    onSaleFilter,
    countryCode,
    sortBy,
  ]);

  // Botas: no tienen talle de ropa/temporada/categoría de camiseta, así
  // que esos filtros no les aplican -- pero SÍ tienen marca real
  // (boot.brand), precio real, talla real de calzado (boot.offers[].sizes,
  // EU) y color real (análisis de píxel de la foto, igual que camisetas)
  // -- y con ~1740 modelos esos dejaron de ser opcionales: sin ellos,
  // activar cualquier filtro mostraba camisetas filtradas correctamente +
  // TODAS las botas sin filtrar mezcladas igual, lo que se sentía como "el
  // filtro no funciona" (reportado por el usuario). Tienda NO se filtra acá
  // -- pedido explícito del usuario, "no me interesa el local" para botas.
  // boot.brand usa mayúscula inicial ("Puma", "Adidas") mientras que
  // brandFilter usa minúscula ("puma", "adidas" -- mismo Brand type que
  // camisetas), por eso la comparación es case-insensitive en vez de
  // igualdad estricta. Nivel/Gama (Tier) viene de b.tier (catalogTags.ts), precalculado
  // por separado (ver src/lib/bootTier.ts) -- no todas las botas tienen
  // tier real conocido, esas simplemente no matchean si el filtro de Tier
  // está activo (no se inventa un tier por defecto). Se excluyen del todo
  // cuando la sección efectiva es "jerseys" (páginas de categoría de
  // camiseta, donde una bota no pinta nada).
  const filteredBoots = useMemo(() => {
    if (effectiveSection === "jerseys") return [];
    const queryWords = normalizeSearchText(deferredQuery.trim()).split(/\s+/).filter(Boolean);
    // Con talla filtrada, cada bota se queda solo con las tiendas que tienen
    // esa talla: si no, la tarjeta (precio, "N tiendas") y el orden salían
    // de una oferta sin la talla (reportado: filtro 40, mejor precio en
    // Pro:Direct que solo tenía la 36).
    const pool = bootSizeFilter.length === 0
      ? bootProducts
      : bootProducts
          .map((b) => ({ ...b, offers: offersWithSize(b.offers, bootSizeFilter) }))
          .filter((b) => b.offers.length > 0);
    const filtered = pool.filter((b) => {
      // Niño o adulto, nunca mezclados: otras tallas, y "más baratas
      // primero" abría con botas de niño a 20 EUR.
      if (isKidsBoot(b) !== effectiveBootKids) return false;
      if (!shipsAnywhere(b.offers, countryCode)) return false;
      if (forcedBootLine && !bootLinesOf(b).includes(forcedBootLine)) return false;
      const matchesQuery =
        queryWords.length === 0 ||
        queryWords.every((w) => normalizeSearchText(`${b.brand} ${b.model}`).includes(w));
      const matchesBrand =
        brandFilter.length === 0 || brandFilter.some((bf) => bf.toLowerCase() === b.brand.toLowerCase());
      const matchesColor = (() => {
        if (colorFilter.length === 0) return true;
        return b.colorKey !== null && colorFilter.includes(b.colorKey);
      })();
      const matchesTier = (() => {
        if (bootTierFilter.length === 0) return true;
        return b.tier !== null && bootTierFilter.includes(b.tier);
      })();
      const matchesGroundType =
        effectiveBootGrounds.length === 0 ||
        effectiveBootGrounds.some((code) =>
          bootMatchesGroundType(b.groundType, code as (typeof BOOT_GROUND_TYPE_ORDER)[number])
        );
      const matchesPriceRange = (() => {
        if (priceRange[0] === PRICE_RANGE_MIN && priceRange[1] === PRICE_RANGE_MAX) return true;
        // bootOfferTotalInEUR (no el precio bruto) porque el slider está en
        // EUR y Pro Soccer factura en USD -- ver el comentario en boots.ts.
        const cheapest = Math.min(...offersForCountry(b.offers, countryCode).map(bootOfferTotalInEUR));
        const withinMax = priceRange[1] === PRICE_RANGE_MAX || cheapest <= priceRange[1];
        return cheapest >= priceRange[0] && withinMax;
      })();
      // El chip "en baja" no hacía NADA en botas: el rastreo nocturno
      // solo marcaba bajadas de camisetas, así que el filtro ni se
      // escribió acá. Con priceDrops.ts cubriendo las siete secciones ya
      // tiene sentido, y se mide sobre la MISMA oferta que la tarjeta
      // muestra (la más barata), igual que hace el filtro de camisetas
      // con bestOfferForCountry.
      const matchesOnSale =
        !onSaleFilter ||
        isPriceDropped(
          offersForCountry(b.offers, countryCode).reduce((x, y) => (bootOfferTotalInEUR(x) <= bootOfferTotalInEUR(y) ? x : y))
        );
      return (
        matchesQuery &&
        matchesBrand &&
        matchesColor &&
        matchesTier &&
        matchesGroundType &&
        matchesPriceRange &&
        matchesOnSale
      );
    });

    // "Ordenar por" no tenía ningún efecto acá -- reportado por el usuario
    // ("no hace nada"). Precio real más barato entre todas las ofertas,
    // misma cifra que matchesPriceRange ya usa arriba, así el orden es
    // consistente con el precio que el usuario ve filtrar. "Relevance" y
    // los dos órdenes por temporada no tienen sentido para una bota (no
    // hay campo season real en BootProduct) -- esas opciones se ocultan
    // en el dropdown de Ordenar cuando la sección es "boots" (ver
    // SORT_OPTIONS más abajo), así que acá solo hace falta cubrir
    // priceAsc/priceDesc; el resto va por atractivo con orden semanal.
    if (sortBy === "priceAsc" || sortBy === "priceDesc") {
      // Botas que no envían al país del visitante (p. ej. Clovis BR desde
      // España) al final: si no, "más barato primero" abría con ellas.
      const shipsHere = (p: (typeof filtered)[number]) => p.offers.some((o) => offerShipsTo(o.store, countryCode));
      return [...filtered].sort((a, b) => {
        const byShipping = Number(shipsHere(b)) - Number(shipsHere(a));
        if (byShipping) return byShipping;
        const cheapestA = Math.min(...offersForCountry(a.offers, countryCode).map(bootOfferTotalInEUR));
        const cheapestB = Math.min(...offersForCountry(b.offers, countryCode).map(bootOfferTotalInEUR));
        return sortBy === "priceAsc" ? cheapestA - cheapestB : cheapestB - cheapestA;
      });
    }
    return orderBoots(filtered, seed.week);
  }, [
    bootProducts,
    seed.week,
    effectiveSection,
    deferredQuery,
    brandFilter,
    bootSizeFilter,
    colorFilter,
    bootTierFilter,
    effectiveBootGrounds,
    effectiveBootKids,
    forcedBootLine,
    priceRange,
    onSaleFilter,
    sortBy,
    countryCode,
  ]);

  type CatalogItem =
    | { kind: "jersey"; key: string; product: Product }
    | { kind: "boot"; key: string; boot: CatalogBoot };

  // Mezcla por defecto ("all"): 1 bota cada 8 camisetas, así aparecen
  // temprano en el mix relevante sin dominarlo -- son 20 modelos contra
  // miles de camisetas. "jerseys"/"boots" muestran solo esa sección.
  const catalogItems = useMemo<CatalogItem[]>(() => {
    const jerseyItems: CatalogItem[] =
      effectiveSection === "boots" ? [] : results.map((p) => ({ kind: "jersey", key: `j-${p.id}`, product: p }));
    const bootItems: CatalogItem[] = filteredBoots.map((b) => ({ kind: "boot", key: `b-${b.id}`, boot: b }));

    if (effectiveSection === "jerseys") return jerseyItems;
    if (effectiveSection === "boots") return bootItems;

    // Un filtro que solo existe en una sección no lo puede cumplir la
    // otra, así que en la vista mezclada la otra no va. Con "Retro"
    // activo el listado seguía mostrando las botas enteras (reportado por
    // el usuario), y al revés pasaba lo mismo: elegir un tipo de tapón
    // dejaba igual las miles de camisetas.
    //
    // Solo se aplica en "all". Si el usuario ELIGIÓ una sección, el
    // filtro de la otra simplemente no le aplica y se ignora -- si no, un
    // "Retro" que quedó puesto en el home dejaría la página de botas
    // vacía, porque estos filtros viven en un contexto que sobrevive a la
    // navegación (ver SearchFilterContext).
    const jerseyOnlyActive =
      effectiveTypeFilter.length > 0 ||
      effectiveCategoryFilter.length > 0 ||
      seasonFilter.length > 0 ||
      effectiveAgeGroupFilter.length > 0 ||
      sizeFilter.length > 0;
    const bootOnlyActive =
      bootSizeFilter.length > 0 || bootTierFilter.length > 0 || bootGroundTypeFilter.length > 0 || bootKidsFilter;
    if (jerseyOnlyActive) return jerseyItems;
    if (bootOnlyActive) return bootItems;

    if (bootItems.length === 0) return jerseyItems;
    const BOOT_EVERY = 8;
    const mixed: CatalogItem[] = [];
    let bootIdx = 0;
    jerseyItems.forEach((item, i) => {
      mixed.push(item);
      if ((i + 1) % BOOT_EVERY === 0 && bootIdx < bootItems.length) {
        mixed.push(bootItems[bootIdx]);
        bootIdx++;
      }
    });
    while (bootIdx < bootItems.length) {
      mixed.push(bootItems[bootIdx]);
      bootIdx++;
    }
    return mixed;
  }, [
    results,
    filteredBoots,
    effectiveSection,
    effectiveTypeFilter,
    effectiveCategoryFilter,
    effectiveAgeGroupFilter,
    seasonFilter,
    sizeFilter,
    bootSizeFilter,
    bootTierFilter,
    bootGroundTypeFilter,
    bootKidsFilter,
  ]);

  // Cuando el usuario cambia de verdad los filtros/orden/búsqueda mientras
  // está en esta página, volvemos a mostrar solo la primera tanda. OJO:
  // esto NO debe dispararse en el primer render tras un montaje -- entrar
  // a una camiseta y volver (con "volver al catálogo" o con atrás del
  // navegador) desmonta y remonta este componente con los mismos filtros
  // de antes, y ahí es donde queremos CONSERVAR cuántas tandas de "Ver
  // más" había cargado el usuario (visibleCount vive en el contexto de
  // filtros, que no se desmonta, así que sobrevive solo si no lo
  // reseteamos acá).
  const isFirstRun = useRef(true);
  useEffect(() => {
    if (isFirstRun.current) {
      isFirstRun.current = false;
      return;
    }
    setVisibleCount(CATALOG_PAGE_SIZE);
    sessionStorage.removeItem(SCROLL_KEY);
  }, [query, typeFilter, categoryFilter, seasonFilter, ageGroupFilter, brandFilter, sizeFilter, bootSizeFilter, colorFilter, bootTierFilter, bootGroundTypeFilter, bootKidsFilter, sectionFilter, priceRange, onSaleFilter, countryCode, sortBy]);

  // Restaura la posición de scroll al volver de una camiseta -- Next.js
  // solo restaura scroll nativamente en navegación "atrás" del navegador,
  // no cuando se vuelve por el link "volver al catálogo" (es una
  // navegación nueva, no un pop), así que lo hacemos a mano. Se guarda al
  // desmontar (que es cuando el usuario se va de esta página) y se
  // restaura al montar, después de que las cartas de visibleCount ya
  // restaurado le dieron a la página el mismo alto que tenía antes.
  useEffect(() => {
    const saved = sessionStorage.getItem(SCROLL_KEY);
    if (saved) {
      requestAnimationFrame(() => window.scrollTo(0, parseInt(saved, 10)));
    }
    return () => {
      sessionStorage.setItem(SCROLL_KEY, String(window.scrollY));
    };
  }, []);

  const visibleItems = catalogItems.slice(0, visibleCount);
  useEffect(() => {
    if (!catalogFull && catalogItems.length < CATALOG_PAGE_SIZE) setShort(true);
  }, [catalogFull, catalogItems.length]);
  // Hasta que llega el catálogo entero (useCatalogPool), el total es el que
  // contó el servidor para esta misma vista sin filtros.
  const totalCount = catalogFull
    ? catalogItems.length
    : effectiveSection === "boots"
      ? seed.bootsTotal
      : effectiveSection === "jerseys"
        ? seed.jerseysTotal
        : seed.jerseysTotal + seed.bootsTotal;

  // "Más nueva"/"Más antigua" ordenan por temporada -- un campo que no
  // existe en BootProduct (las botas no tienen season real), así que en
  // la sección de botas esas dos opciones no tienen nada que hacer y se
  // ocultan del dropdown.
  const SORT_OPTIONS: { key: typeof sortBy; label: string }[] = [
    { key: "relevance", label: t.search.sortRelevance },
    { key: "priceAsc", label: t.search.sortPriceAsc },
    { key: "priceDesc", label: t.search.sortPriceDesc },
    ...(effectiveSection === "boots"
      ? []
      : [
          { key: "seasonNewest" as const, label: t.search.sortNewest },
          { key: "seasonOldest" as const, label: t.search.sortOldest },
        ]),
  ];

  const searchHint = effectiveSection === "boots" ? t.search.placeholderBoots : t.search.placeholder;

  return (
    <div className="flex flex-col gap-6">
      <div className="vintage-card flex flex-col gap-4 rounded-3xl p-5 sm:p-6">
        <div className="flex flex-col gap-2">
          <label htmlFor="search" className="font-tagline text-sm not-italic text-[#5b5442]">
            {splitPlaceholder(searchHint).label}
          </label>
          <div className="relative">
            <svg
              className="pointer-events-none absolute left-4 top-1/2 h-5 w-5 -translate-y-1/2 text-[#a8926a]"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M21 21l-4.35-4.35M17 11a6 6 0 11-12 0 6 6 0 0112 0z"
              />
            </svg>
            <input
              id="search"
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder={splitPlaceholder(searchHint).example}
              className="w-full rounded-2xl border border-[#C9A24B]/30 bg-[#FFFDF8] py-4 pl-12 pr-11 text-base text-[#1a1a1a] placeholder-[#a8926a] outline-none transition focus:border-[#1B3B2B]/40 focus:bg-white focus:ring-2 focus:ring-[#1B3B2B]/10"
            />
            {query && (
              <button
                onClick={() => setQuery("")}
                aria-label={t.search.clearAria}
                className="absolute right-3 top-1/2 flex h-7 w-7 -translate-y-1/2 items-center justify-center rounded-full text-[#675c44] transition-colors hover:bg-black/[0.05] hover:text-[#1a1a1a]"
              >
                <svg fill="none" viewBox="0 0 24 24" stroke="currentColor" className="h-4 w-4">
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M6 18L18 6M6 6l12 12"
                  />
                </svg>
              </button>
            )}
          </div>
        </div>

        <div className="grid grid-cols-2 gap-3">
          <button
            onClick={() => setFiltersOpen(true)}
            className="relative flex items-center justify-center gap-2 rounded-2xl border border-[#C9A24B]/30 bg-[#FFFDF8] py-3 text-sm font-medium text-[#1a1a1a] transition-colors hover:border-[#1B3B2B]/40"
          >
            <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M3 4h18M6 12h12M10 20h4"
              />
            </svg>
            {t.search.filtersButton}
            {activeFilterCount > 0 && (
              <span className="flex h-5 w-5 items-center justify-center rounded-full bg-[#D97706] text-[10px] font-semibold text-white">
                {activeFilterCount}
              </span>
            )}
          </button>
          <button
            ref={sortButtonRef}
            onClick={() => setSortOpen((o) => !o)}
            className="flex w-full items-center justify-center gap-2 rounded-2xl border border-[#C9A24B]/30 bg-[#FFFDF8] py-3 text-sm font-medium text-[#1a1a1a] transition-colors hover:border-[#1B3B2B]/40"
          >
            <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M3 7h10M3 12h6M3 17h3M17 4v16m0 0l-3.5-3.5M17 20l3.5-3.5"
              />
            </svg>
            {t.search.sortLabel}
          </button>
        </div>

        {sortOpen && (
          <Portal>
            <div
              ref={sortPanelRef}
              className="fixed z-50 hidden w-64 flex-col gap-1 rounded-2xl border border-[#C9A24B]/30 bg-[#FFFDF8] p-2 shadow-[0_16px_40px_-12px_rgba(0,0,0,0.25)] md:flex"
              style={{ top: sortPanelPos.top, right: sortPanelPos.right }}
            >
              {SORT_OPTIONS.map((opt) => (
                <button
                  key={opt.key}
                  onClick={() => {
                    setSortBy(opt.key);
                    setSortOpen(false);
                  }}
                  className={`flex items-center justify-between rounded-xl px-4 py-2.5 text-left text-sm transition-colors ${
                    sortBy === opt.key
                      ? "bg-[#1B3B2B] text-[#F3E9C9]"
                      : "text-[#3a3a36] hover:bg-black/[0.04]"
                  }`}
                >
                  {opt.label}
                  {sortBy === opt.key && (
                    <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeWidth={2}
                        d="M5 13l4 4L19 7"
                      />
                    </svg>
                  )}
                </button>
              ))}
            </div>
          </Portal>
        )}

        {(activeFilterCount > 0 || query.trim().length > 0) && (
          <button
            onClick={clearAllFilters}
            className="flex items-center gap-1.5 self-start text-xs font-medium text-[#675c44] transition-colors hover:text-[#1a1a1a]"
          >
            <svg className="h-3.5 w-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M6 18L18 6M6 6l12 12"
              />
            </svg>
            {t.search.clearFilters}
          </button>
        )}
      </div>

      {/* Solo tiene sentido cuando la sección no viene forzada por la
          página (home): en una página de categoría dedicada, tocar esto
          no tendría ningún efecto visible, así que ni se muestra. */}
      {forcedSection === undefined && (
      <div className="flex flex-wrap gap-2">
        {(
            [
              { key: "all" as const, label: t.botas.sectionAll, icon: "all" as const },
              { key: "jerseys" as const, label: t.botas.sectionJerseys, icon: "jerseys" as const },
              { key: "boots" as const, label: t.botas.sectionBoots, icon: "boots" as const },
            ]
          ).map((opt) => (
            <button
              key={opt.key}
              onClick={() => setSectionFilter(opt.key)}
              className={`flex items-center gap-1.5 rounded-full border px-3.5 py-1.5 text-xs font-semibold transition-colors ${
                effectiveSection === opt.key
                  ? "border-[#1B3B2B] bg-[#1B3B2B] text-[#F3E9C9]"
                  : "border-[#C9A24B]/30 bg-[#FFFDF8] text-[#675c44] hover:border-[#1B3B2B]/40"
              }`}
            >
              <SectionIcon name={opt.icon} className="h-4 w-4 shrink-0" />
              {opt.label}
            </button>
          ))}
          {/* Guantes/Pelotas/Ropa/Tickets NO se pueden filtrar in-place acá
              -- son catálogos propios (varios MB cada uno) que ya tienen su
              propia página con filtros correctos para ese tipo de producto
              (talle de guante, no de camiseta, etc.). Cargarlos enteros acá
              solo para que aparezcan como una sección más reintroduciría el
              bug de bundle gigante que se acaba de arreglar (ver
              SearchExplorer/boots.ts). En vez de eso, mismo look de chip
              pero un <Link> real a esa página -- el picker de sección lee
              como un solo control aunque unas opciones filtren en el lugar
              y otras naveguen. */}
          {(
            [
              { href: SECTION_PATHS[6], label: t.guantes.navLabel, icon: "gloves" as const },
              { href: SECTION_PATHS[7], label: t.pelotas.navLabel, icon: "balls" as const },
              { href: SECTION_PATHS[9], label: t.ropa.navLabel, icon: "apparel" as const },
              { href: SECTION_PATHS[10], label: t.entrenamiento.navLabel, icon: "training" as const },
              { href: SECTION_PATHS[8], label: t.tickets.navLabel, icon: "tickets" as const },
            ]
          ).map((opt) => (
            <Link
              key={opt.href}
              href={opt.href}
              className="flex items-center gap-1.5 rounded-full border border-[#C9A24B]/30 bg-[#FFFDF8] px-3.5 py-1.5 text-xs font-semibold text-[#675c44] transition-colors hover:border-[#1B3B2B]/40"
            >
              <SectionIcon name={opt.icon} className="h-4 w-4 shrink-0" />
              {opt.label}
            </Link>
          ))}
      </div>
      )}

      {catalogItems.length === 0 && !catalogFull ? (
        <div className="min-h-[60svh]">
          <div className="h-16 w-full animate-pulse rounded-2xl bg-[#f6efdd]" />
        </div>
      ) : catalogItems.length === 0 ? (
        <p className="text-[#8a8a84]">
          {t.search.noResults.replace("{query}", query)}
        </p>
      ) : (
        <>
          <p className="text-xs text-[#675c44]">
            {(effectiveSection === "boots"
              ? t.search.resultsCountBoots
              : effectiveSection === "all"
                ? t.search.resultsCountAll
                : t.search.resultsCount
            ).replace("{n}", String(totalCount))}
          </p>
          <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 sm:gap-5 lg:grid-cols-4 2xl:grid-cols-6">
            {visibleItems.map((item, i) => (
              <div
                key={item.key}
                className="card-rise-in"
                style={{ animationDelay: `${(i % 12) * 35}ms` }}
              >
                {item.kind === "jersey" ? (
                  <ProductCard product={item.product} priority={i < 8} />
                ) : (
                  (() => {
                    const ck = item.boot.colorKey;
                    return (
                      <BootCard
                        boot={item.boot}
                        priority={i < 8}
                        colorLabel={ck ? t.search[COLOR_LABEL_KEY[ck]] : undefined}
                        colorHex={ck ? COLOR_SWATCH[ck] : undefined}
                      />
                    );
                  })()
                )}
              </div>
            ))}
          </div>
          {visibleCount < totalCount && (
            <button
              onClick={() => setVisibleCount((c) => c + CATALOG_PAGE_SIZE)}
              className="mx-auto flex items-center justify-center gap-2 rounded-full border border-[#C9A24B]/30 bg-[#FFFDF8] px-6 py-3 text-sm font-medium text-[#1a1a1a] shadow-vintage-sm transition-transform transition-colors duration-150 hover:-translate-y-0.5 hover:border-[#1B3B2B]/40 active:scale-95"
            >
              {t.search.loadMore} ({totalCount - visibleCount})
            </button>
          )}
        </>
      )}

      {filtersOpen && (
        <Portal>
          <div
            className="fixed inset-0 z-40 bg-black/30"
            onClick={() => setFiltersOpen(false)}
          />
          <div className="fixed inset-x-0 bottom-0 z-50 flex max-h-[85vh] flex-col rounded-t-3xl bg-[#FFFDF8] shadow-[0_-16px_40px_-12px_rgba(0,0,0,0.25)]">
            <div className="flex items-center justify-between border-b border-[#C9A24B]/20 px-5 py-4">
              <p className="font-card-title text-lg text-[#1a1a1a]">
                {t.search.filtersButton}
              </p>
              <div className="flex items-center gap-3">
                {activeFilterCount > 0 && (
                  <button
                    onClick={clearAllFilters}
                    className="text-xs font-medium text-[#675c44] transition-colors hover:text-[#1a1a1a]"
                  >
                    {t.search.clearFilters}
                  </button>
                )}
                <button
                  onClick={() => setFiltersOpen(false)}
                  aria-label={t.search.clearAria}
                  className="flex h-11 w-11 items-center justify-center rounded-full text-[#675c44] hover:bg-black/[0.05] hover:text-[#1a1a1a]"
                >
                  <svg fill="none" viewBox="0 0 24 24" stroke="currentColor" className="h-4 w-4">
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M6 18L18 6M6 6l12 12"
                    />
                  </svg>
                </button>
              </div>
            </div>

            <div className="flex flex-col gap-5 overflow-y-auto px-5 py-5">
              {/* Pedido del usuario: poder filtrar directo por las mismas 6
                  secciones que ya se ven en "Explorá por sección" del home
                  (selecciones/clubes/retro/mujer/niños/botas) desde ADENTRO
                  del panel de filtros, no solo tocando esos círculos en el
                  home. Son links reales a las páginas dedicadas (no un
                  filtro de estado nuevo) -- cada una ya arma exactamente
                  esa combinación de categoría/tipo/edad/sección con SSR
                  correcto (ver CategoryCatalogPage.tsx), reinventar esa
                  lógica acá como filtro interactivo hubiera duplicado algo
                  que ya funciona. Solo tiene sentido en el home (una página
                  de categoría dedicada ya ES una de estas secciones). */}
              {forcedSection === undefined && (
                <div className="flex flex-col gap-1.5">
                  <span className="text-xs text-[#675c44]">{t.botas.exploreSections}:</span>
                  <ScrollArrowRow className="-mx-5 gap-2 px-5">
                    {SECTION_PATHS.map((path, i) => (
                      <Link
                        key={path}
                        href={path}
                        onClick={() => setFiltersOpen(false)}
                        className="flex flex-shrink-0 items-center gap-1.5 whitespace-nowrap rounded-full border border-[#C9A24B]/30 bg-[#FFFDF8] px-3.5 py-1.5 text-sm text-[#5b5442] transition-colors hover:border-[#C9A24B]/70 hover:text-[#1a1a1a]"
                      >
                        {t.heroSlides[i]?.eyebrow}
                      </Link>
                    ))}
                  </ScrollArrowRow>
                </div>
              )}

              {/* Los grupos que solo tienen sentido para camisetas (equipo,
                  en baja, categoría, tipo, talle de ropa, temporada, edad)
                  se ocultan del todo en la sección "botas". Tienda también
                  se oculta ahí -- pedido explícito del usuario: "en el
                  filtro de las botas no me interesa el local". Marca,
                  Precio y Color aplican a ambas secciones (boot.brand,
                  precio real, color real por análisis de píxel de la
                  foto -- igual que camisetas) y se quedan siempre
                  visibles. Talla (EU real de calzado, no S/M/L) y Nivel/
                  Gama (Tier 1+ a 4, ver src/lib/bootTier.ts) son
                  exclusivos de botas. */}
              {effectiveSection !== "boots" && (
                <>
                  {!forcedTeam && (
                  <div className="flex flex-col gap-1.5">
                    <span className="text-xs text-[#675c44]">{t.search.quickSelectLabel}:</span>
                    <ScrollArrowRow className="-mx-5 gap-2 px-5">
                      {QUICK_PICK_TEAMS.map((key) => {
                        const active = query.toLowerCase() === teamNames[key].es.toLowerCase();
                        return (
                          <Chip
                            key={key}
                            active={active}
                            onClick={() => setQuery(active ? "" : teamNames[key][locale])}
                            className="flex-shrink-0 whitespace-nowrap"
                          >
                            {teamCategory[key] === "national" ? (
                              <span className="text-base leading-none">{teamFlags[key]}</span>
                            ) : (
                              <TeamBadge colors={teamColors[key]} className="h-4 w-4" />
                            )}
                            {teamNames[key][locale]}
                          </Chip>
                        );
                      })}
                    </ScrollArrowRow>
                  </div>
                  )}

                  <div className="flex flex-col gap-1.5">
                    <Chip
                      active={onSaleFilter}
                      onClick={toggleOnSaleFilter}
                      accent="amber"
                      className="flex-shrink-0 whitespace-nowrap self-start"
                    >
                      {t.priceDrop.filterLabel}
                    </Chip>
                  </div>

                  <div className="flex flex-col gap-1.5">
                    <span className="text-xs text-[#675c44]">{t.nav.categories}:</span>
                    <ScrollArrowRow className="-mx-5 gap-2 px-5">
                      <Chip
                        active={categoryFilter.length === 0}
                        onClick={() => setCategoryFilter([])}
                        accent="amber"
                        className="flex-shrink-0 whitespace-nowrap"
                      >
                        {t.search.allCategories}
                      </Chip>
                      <Chip
                        active={categoryFilter.includes("national")}
                        onClick={() => toggleCategoryFilter("national")}
                        accent="amber"
                        className="flex-shrink-0 whitespace-nowrap"
                      >
                        {t.search.categoryNational}
                      </Chip>
                      <Chip
                        active={categoryFilter.includes("club")}
                        onClick={() => toggleCategoryFilter("club")}
                        accent="amber"
                        className="flex-shrink-0 whitespace-nowrap"
                      >
                        {t.search.categoryClubs}
                      </Chip>
                    </ScrollArrowRow>
                  </div>

                  <div className="flex flex-col gap-1.5">
                    <span className="text-xs text-[#675c44]">{t.search.typeLabel}:</span>
                    <ScrollArrowRow className="-mx-5 gap-2 px-5">
                      <Chip
                        active={typeFilter.length === 0}
                        onClick={() => setTypeFilter([])}
                        className="flex-shrink-0 whitespace-nowrap"
                      >
                        {t.search.allCategories}
                      </Chip>
                      {TYPE_FILTERS.map((key) => (
                        <Chip
                          key={key}
                          active={typeFilter.includes(key)}
                          onClick={() => toggleTypeFilter(key)}
                          className="flex-shrink-0 whitespace-nowrap"
                        >
                          {typeNames[key][locale]}
                        </Chip>
                      ))}
                    </ScrollArrowRow>
                  </div>
                </>
              )}

              <div className="flex flex-col gap-1.5">
                <span className="text-xs text-[#675c44]">{t.search.brandLabel}:</span>
                <ScrollArrowRow className="-mx-5 gap-2 px-5">
                  <Chip
                    active={brandFilter.length === 0}
                    onClick={() => setBrandFilter([])}
                    className="flex-shrink-0 whitespace-nowrap"
                  >
                    {t.search.allCategories}
                  </Chip>
                  {BRAND_FILTERS.map((key) => (
                    <Chip
                      key={key}
                      active={brandFilter.includes(key)}
                      onClick={() => toggleBrandFilter(key)}
                      className="flex-shrink-0 whitespace-nowrap"
                    >
                      {brandNames[key]}
                    </Chip>
                  ))}
                </ScrollArrowRow>
              </div>

              <div className="flex flex-col gap-1.5">
                <span className="text-xs text-[#675c44]">{t.search.priceRangeLabel}:</span>
                <PriceRangeSlider
                  min={PRICE_RANGE_MIN}
                  max={PRICE_RANGE_MAX}
                  value={priceRange}
                  onChange={setPriceRange}
                />
              </div>

              {/* "!== jerseys" (no "=== boots") a propósito -- pedido del
                  usuario: los filtros de bota tienen que estar disponibles
                  también en la vista "Todos" (camisetas+botas mezcladas),
                  no solo cuando se aisla la sección Botas. */}
              {effectiveSection !== "jerseys" && (
                <>
                  {forcedBootKids === undefined && (
                    <div className="flex flex-col gap-1.5">
                      <span className="text-xs text-[#675c44]">{t.search.ageGroupLabel}:</span>
                      <ScrollArrowRow className="-mx-5 gap-2 px-5">
                        <Chip active={!bootKidsFilter} onClick={() => setBootKidsFilter(false)} className="flex-shrink-0 whitespace-nowrap">
                          {t.botas.ageAdult}
                        </Chip>
                        <Chip
                          active={bootKidsFilter}
                          onClick={() => {
                            setBootKidsFilter(true);
                            setBootSizeFilter([]);
                          }}
                          className="flex-shrink-0 whitespace-nowrap"
                        >
                          {t.search.ageGroupKids}
                        </Chip>
                      </ScrollArrowRow>
                    </div>
                  )}

                  <div className="flex flex-col gap-1.5">
                    <span className="text-xs text-[#675c44]">{t.search.bootSizeLabel}:</span>
                    <ScrollArrowRow className="-mx-5 gap-2 px-5">
                      <Chip
                        active={bootSizeFilter.length === 0}
                        onClick={() => setBootSizeFilter([])}
                        className="flex-shrink-0 whitespace-nowrap"
                      >
                        {t.search.allCategories}
                      </Chip>
                      {(effectiveBootKids ? BOOT_KIDS_SIZES : BOOT_SIZES).map((size) => (
                        <Chip
                          key={size}
                          active={bootSizeFilter.includes(size)}
                          onClick={() => toggleBootSizeFilter(size)}
                          className="flex-shrink-0 whitespace-nowrap"
                        >
                          {size}
                        </Chip>
                      ))}
                    </ScrollArrowRow>
                  </div>

                  <div className="flex flex-col gap-1.5">
                    <span className="text-xs text-[#675c44]">{t.search.bootTierLabel}:</span>
                    <ScrollArrowRow className="-mx-5 gap-2 px-5">
                      <Chip
                        active={bootTierFilter.length === 0}
                        onClick={() => setBootTierFilter([])}
                        className="flex-shrink-0 whitespace-nowrap"
                      >
                        {t.search.allCategories}
                      </Chip>
                      {BOOT_TIER_ORDER.map((tier) => (
                        <Chip
                          key={tier}
                          active={bootTierFilter.includes(tier)}
                          onClick={() => toggleBootTierFilter(tier)}
                          className="flex-shrink-0 whitespace-nowrap"
                        >
                          {t.botas.tiers[tier]}
                        </Chip>
                      ))}
                    </ScrollArrowRow>
                  </div>

                  {!forcedBootGround && (
                  <div className="flex flex-col gap-1.5">
                    <span className="text-xs text-[#675c44]">{t.search.bootGroundTypeLabel}:</span>
                    <ScrollArrowRow className="-mx-5 gap-2 px-5">
                      <Chip
                        active={bootGroundTypeFilter.length === 0}
                        onClick={() => setBootGroundTypeFilter([])}
                        className="flex-shrink-0 whitespace-nowrap"
                      >
                        {t.search.allCategories}
                      </Chip>
                      {BOOT_GROUND_TYPE_ORDER.map((code) => (
                        <Chip
                          key={code}
                          active={bootGroundTypeFilter.includes(code)}
                          onClick={() => toggleBootGroundTypeFilter(code)}
                          className="flex-shrink-0 whitespace-nowrap"
                          title={t.botas.grounds[code].description}
                        >
                          {t.botas.grounds[code].label}
                        </Chip>
                      ))}
                    </ScrollArrowRow>
                  </div>
                  )}
                </>
              )}

              {effectiveSection !== "boots" && (
                <div className="flex flex-col gap-1.5">
                  <span className="text-xs text-[#675c44]">{t.search.sizeLabel}:</span>
                  <ScrollArrowRow className="-mx-5 gap-2 px-5">
                    <Chip
                      active={sizeFilter.length === 0}
                      onClick={() => setSizeFilter([])}
                      className="flex-shrink-0 whitespace-nowrap"
                    >
                      {t.search.allCategories}
                    </Chip>
                    {SIZES.map((size) => (
                      <Chip
                        key={size}
                        active={sizeFilter.includes(size)}
                        onClick={() => toggleSizeFilter(size)}
                        className="flex-shrink-0 whitespace-nowrap"
                      >
                        {size}
                      </Chip>
                    ))}
                  </ScrollArrowRow>
                </div>
              )}

              <div className="flex flex-col gap-1.5">
                <span className="text-xs text-[#675c44]">{t.search.colorLabel}:</span>
                <ScrollArrowRow className="-mx-5 gap-2 px-5">
                  <Chip
                    active={colorFilter.length === 0}
                    onClick={() => setColorFilter([])}
                    className="flex-shrink-0 whitespace-nowrap"
                  >
                    {t.search.allCategories}
                  </Chip>
                  {COLOR_ORDER.map((key) => (
                    <Chip
                      key={key}
                      active={colorFilter.includes(key)}
                      onClick={() => toggleColorFilter(key)}
                      className="flex-shrink-0 whitespace-nowrap"
                    >
                      <span
                        className="h-3.5 w-3.5 flex-shrink-0 rounded-full border border-black/10"
                        style={{ backgroundColor: COLOR_SWATCH[key] }}
                      />
                      {t.search[COLOR_LABEL_KEY[key]]}
                    </Chip>
                  ))}
                </ScrollArrowRow>
              </div>

              {effectiveSection !== "boots" && (
                <>
                  <div className="flex flex-col gap-1.5">
                    <span className="text-xs text-[#675c44]">{t.search.seasonLabel}:</span>
                    <ScrollArrowRow className="-mx-5 gap-2 px-5">
                      <Chip
                        active={seasonFilter.length === 0}
                        onClick={() => setSeasonFilter([])}
                        className="flex-shrink-0 whitespace-nowrap"
                      >
                        {t.search.allCategories}
                      </Chip>
                      {SEASONS.map((season) => (
                        <Chip
                          key={season}
                          active={seasonFilter.includes(season)}
                          onClick={() => toggleSeasonFilter(season)}
                          className="flex-shrink-0 whitespace-nowrap"
                        >
                          {season}
                        </Chip>
                      ))}
                    </ScrollArrowRow>
                  </div>

                  <div className="flex flex-col gap-1.5">
                    <span className="text-xs text-[#675c44]">{t.search.ageGroupLabel}:</span>
                    <ScrollArrowRow className="-mx-5 gap-2 px-5">
                      <Chip
                        active={ageGroupFilter.length === 0}
                        onClick={() => setAgeGroupFilter([])}
                        className="flex-shrink-0 whitespace-nowrap"
                      >
                        {t.search.allCategories}
                      </Chip>
                      {AGE_GROUP_FILTERS.map((key) => (
                        <Chip
                          key={key}
                          active={ageGroupFilter.includes(key)}
                          onClick={() => toggleAgeGroupFilter(key)}
                          className="flex-shrink-0 whitespace-nowrap"
                        >
                          {key === "men"
                            ? t.search.ageGroupMen
                            : key === "women"
                              ? t.search.ageGroupWomen
                              : t.search.ageGroupKids}
                        </Chip>
                      ))}
                    </ScrollArrowRow>
                  </div>
                </>
              )}
            </div>

            <div className="border-t border-[#C9A24B]/20 p-4">
              <button
                onClick={() => setFiltersOpen(false)}
                className="w-full rounded-full bg-[#1B3B2B] py-3 text-sm font-medium text-[#F3E9C9] transition-colors hover:bg-[#15301f]"
              >
                {t.search.showResults} ({totalCount})
              </button>
            </div>
          </div>
        </Portal>
      )}

      {sortOpen && (
        <Portal>
          <div
            className="fixed inset-0 z-40 bg-black/30 md:hidden"
            onClick={() => setSortOpen(false)}
          />
          <div ref={sortSheetRef} className="fixed inset-x-0 bottom-0 z-50 flex flex-col rounded-t-3xl bg-[#FFFDF8] shadow-[0_-16px_40px_-12px_rgba(0,0,0,0.25)] md:hidden">
            <div className="flex items-center justify-between border-b border-[#C9A24B]/20 px-5 py-4">
              <p className="font-card-title text-lg text-[#1a1a1a]">{t.search.sortLabel}</p>
              <button
                onClick={() => setSortOpen(false)}
                aria-label={t.search.clearAria}
                className="flex h-11 w-11 items-center justify-center rounded-full text-[#675c44] hover:bg-black/[0.05] hover:text-[#1a1a1a]"
              >
                <svg fill="none" viewBox="0 0 24 24" stroke="currentColor" className="h-4 w-4">
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M6 18L18 6M6 6l12 12"
                  />
                </svg>
              </button>
            </div>
            <div className="flex flex-col gap-1 p-3">
              {SORT_OPTIONS.map((opt) => (
                <button
                  key={opt.key}
                  onClick={() => {
                    setSortBy(opt.key);
                    setSortOpen(false);
                  }}
                  className={`flex items-center justify-between rounded-2xl px-4 py-3 text-left text-sm transition-colors ${
                    sortBy === opt.key
                      ? "bg-[#1B3B2B] text-[#F3E9C9]"
                      : "text-[#3a3a36] hover:bg-black/[0.04]"
                  }`}
                >
                  {opt.label}
                  {sortBy === opt.key && (
                    <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                    </svg>
                  )}
                </button>
              ))}
            </div>
          </div>
        </Portal>
      )}
    </div>
  );
}
