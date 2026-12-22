import { createHash } from "node:crypto";
import {
  getAgeGroup,
  seasonSortValue,
  shipsToCountry,
  teamCategory,
  teamPopularity,
  type TeamKey,
  type CountryCode,
} from "@/data/products";
import { bootProducts } from "@/data/boots";
import { ticketProducts, type TicketProduct } from "@/data/tickets";
import { ticketHasRealComparison } from "@/lib/offerMoney";
import { ticketTeams } from "@/lib/ticketHubs";
import { productsResolved } from "@/lib/offerGtin";
import { byMoreRetailers } from "@/lib/retailerFamily";
import { orderBoots, orderWeek, weekRank } from "@/lib/weeklyOrder";
import { isClassicKit, kitOf, shipsAnywhere } from "@/lib/productMeta";
import { bootLinesOf, isKidsBoot } from "@/lib/bootLines";
import { bootMatchesGroundType } from "@/lib/bootGroundType";
import type { Locale } from "@/lib/i18n/translations";
import type { CatalogBoot, CatalogJersey, CatalogSeed, SearchExplorerProps } from "@/components/SearchExplorer";
import { bootColorKey, bootTierInfo, productColorKey } from "@/lib/catalogTags";

// SOLO servidor. El buscador de camisetas y botas (SearchExplorer) bajaba los
// dos catálogos enteros como JavaScript: 24 MB (3,46 MB gzip) en /botas,
// /retro, /clubes, los hubs y el home (auditoría 2026-12-17). Ahora el HTML
// lleva solo lo que se ve de entrada -- calculado acá con los mismos recortes
// que aplica SearchExplorer sin filtros del usuario (país por defecto ES,
// orden "relevance") -- y el resto llega como JSON (/api/catalog) cuando la
// persona toca algo (useCatalogPool).

const FIRST = 48; // dos tandas de "Ver más" (CATALOG_PAGE_SIZE = 24)
const COUNTRY = "ES"; // país del primer render (CountryContext)

let data: { jerseys: CatalogJersey[]; boots: CatalogBoot[]; tickets: TicketProduct[] } | null = null;
/** Catálogo con color (por foto) y gama ya resueltos: el navegador no carga esos mapas. */
export function catalogData() {
  data ??= {
    jerseys: productsResolved().map((p) => ({ ...p, colorKey: productColorKey(p) })),
    boots: bootProducts.map((b) => ({ ...b, colorKey: bootColorKey(b.id), tier: bootTierInfo(b.id)?.tier ?? null })),
    tickets: ticketProducts,
  };
  return data;
}

let versions: { jerseys: string; boots: string; tickets: string } | null = null;
/** ?v= del JSON: cambia con los datos, así se cachea un año sin servir uno viejo. */
export function catalogVersions() {
  if (!versions) {
    const h = (x: unknown) => createHash("sha1").update(JSON.stringify(x)).digest("hex").slice(0, 12);
    versions = { jerseys: h(catalogData().jerseys), boots: h(catalogData().boots), tickets: h(ticketProducts) };
  }
  return versions;
}

function jerseyPool(p: SearchExplorerProps, country?: CountryCode): CatalogJersey[] {
  return catalogData().jerseys.filter((x) => {
    if (p.forcedType) {
      if (p.forcedType !== "retro") {
        if (kitOf(x) !== p.forcedType) return false;
      } else if (x.typeKey !== "retro" || !(p.forcedClassic ? isClassicKit(x) : seasonSortValue(x.season) <= 2006)) return false;
    }
    if (p.forcedCategory && teamCategory[x.teamKey] !== p.forcedCategory) return false;
    if (p.forcedTeam && x.teamKey !== p.forcedTeam) return false;
    if (p.forcedDecade && Math.floor(seasonSortValue(x.season) / 10) * 10 !== p.forcedDecade) return false;
    if (p.forcedAgeGroup && getAgeGroup(x) !== p.forcedAgeGroup) return false;
    return !country || shipsToCountry(x, country);
  });
}

/** Lo que el orden "relevance" (ronda por equipo, equipos por popularidad)
 *  pone en las primeras FIRST posiciones: los FIRST equipos más populares y,
 *  de cada uno, las primeras ceil(FIRST / equipos) camisetas. */
function jerseyFirst(pool: CatalogJersey[], week: number): CatalogJersey[] {
  const groups = new Map<TeamKey, CatalogJersey[]>();
  for (const x of pool) groups.set(x.teamKey, [...(groups.get(x.teamKey) ?? []), x]);
  const teams = [...groups.keys()]
    .sort((a, b) => teamPopularity(b) - teamPopularity(a) || weekRank(a, week) - weekRank(b, week))
    .slice(0, FIRST);
  const per = Math.ceil(FIRST / Math.max(teams.length, 1));
  const keep = new Set(teams.flatMap((t) =>
    groups.get(t)!.sort((a, b) => byMoreRetailers(a, b) || weekRank(a.id, week) - weekRank(b.id, week)).slice(0, per)));
  return pool.filter((x) => keep.has(x));
}

function bootPool(p: SearchExplorerProps, country?: CountryCode): CatalogBoot[] {
  return catalogData().boots.filter(
    (b) =>
      isKidsBoot(b) === (p.forcedBootKids ?? false) &&
      (!country || shipsAnywhere(b.offers, country)) &&
      (!p.forcedBootLine || bootLinesOf(b).includes(p.forcedBootLine)) &&
      (!p.forcedBootGround || bootMatchesGroundType(b.groundType, p.forcedBootGround)),
  );
}

export function catalogSeed(p: SearchExplorerProps, locale: Locale): CatalogSeed {
  const v = catalogVersions();
  const wantJerseys = p.forcedSection !== "boots";
  const wantBoots = p.forcedSection !== "jerseys";
  const jp = wantJerseys ? jerseyPool(p, COUNTRY) : [];
  const bp = wantBoots ? bootPool(p, COUNTRY) : [];
  // Vista chica (un hub de equipo o de década): si entra entera, de todos los
  // países, va completa en el HTML y no se pide ningún JSON.
  const jAll = wantJerseys ? jerseyPool(p) : [];
  const bAll = wantBoots ? bootPool(p) : [];
  const jComplete = jAll.length <= FIRST;
  const week = orderWeek();
  const bComplete = bAll.length <= FIRST;
  return {
    jerseys: !wantJerseys ? [] : jComplete ? jAll : jerseyFirst(jp, week),
    boots: bComplete ? bAll : orderBoots(bp, week).slice(0, FIRST),
    jerseysTotal: jp.length,
    bootsTotal: bp.length,
    week,
    jerseysUrl: wantJerseys && !jComplete ? `/api/catalog/jerseys?v=${v.jerseys}` : undefined,
    bootsUrl: wantBoots && !bComplete ? `/api/catalog/boots?v=${v.boots}` : undefined,
  };
}

export type TicketSeed = { items: TicketProduct[]; total: number; poolSize: number; compared: number; url?: string };

/** Lo mismo para entradas: el HTML lleva la primera tanda por fecha y el resto llega del JSON. */
export function ticketSeed(club?: string, competition?: string): TicketSeed {
  const pool = ticketProducts
    .filter((tk) => (!club || ticketTeams(tk.event).includes(club)) && (!competition || tk.competition === competition))
    .sort((a, b) => `${a.date}T${a.time}`.localeCompare(`${b.date}T${b.time}`));
  const complete = pool.length <= FIRST;
  return {
    items: complete ? pool : pool.slice(0, FIRST),
    total: ticketProducts.length,
    poolSize: pool.length,
    compared: pool.filter((p) => ticketHasRealComparison(p.offers)).length,
    url: complete ? undefined : `/api/catalog/tickets?v=${catalogVersions().tickets}`,
  };
}
