import firstSeen from "@/data/productFirstSeen.json";
import { bestOffer, products, teamNames, typeNames } from "@/data/products";
import type { Offer, Product, TeamKey, TypeKey } from "@/data/products";
import { getAgeGroup, seasonSortValue } from "@/lib/productMeta";
import { offerTotalInEUR } from "@/lib/offerMoney";
import { LEAGUES, TEAM_LEAGUE, leaguesOfCountry } from "@/data/teamMeta";

import { getRetailerFamily } from "@/lib/retailerFamily";
import { isReplica } from "@/lib/officialStores";
// Datos de las páginas hub (equipo / liga / país). SOLO servidor: importa
// el catálogo entero, no usar desde componentes "use client" (ver el
// comentario largo en src/lib/offerMoney.ts sobre por qué).

export interface HubItem {
  product: Product;
  offer: Offer;
  eur: number;
}

const TYPE_ORDER: TypeKey[] = ["home", "away", "third", "fourth", "goalkeeper", "training", "prematch", "retro"];

let cache: Map<string, HubItem[]> | null = null;

function byTeam(): Map<string, HubItem[]> {
  if (cache) return cache;
  const m = new Map<string, HubItem[]>();
  for (const product of products) {
    const offer = bestOffer(product);
    if (!offer) continue;
    const list = m.get(product.teamKey) ?? [];
    list.push({ product, offer, eur: offerTotalInEUR(offer) });
    m.set(product.teamKey, list);
  }
  for (const list of m.values()) {
    list.sort(
      (a, b) =>
        seasonSortValue(b.product.season) - seasonSortValue(a.product.season) ||
        // "2026/27" y "2026" valen lo mismo: sin esto la página de equipo las intercala.
        b.product.season.localeCompare(a.product.season) ||
        TYPE_ORDER.indexOf(a.product.typeKey) - TYPE_ORDER.indexOf(b.product.typeKey) ||
        a.eur - b.eur
    );
  }
  cache = m;
  return m;
}

export function teamItems(team: string): HubItem[] {
  return byTeam().get(team) ?? [];
}

export function teamKeysWithItems(): string[] {
  return [...byTeam().keys()];
}

export function leagueTeams(leagueSlug: string): string[] {
  return Object.keys(TEAM_LEAGUE).filter((k) => TEAM_LEAGUE[k] === leagueSlug && teamItems(k).length > 0);
}

export function countryTeams(country: string): string[] {
  const clubs = leaguesOfCountry(country).flatMap((l) => leagueTeams(l.slug));
  return teamItems(country).length > 0 ? [country, ...clubs] : clubs;
}

/** Cifras de /argentina, /francia e /italia: fichas de la selección y tiendas que comparan su 1.ª y 2.ª de 2026. Estaban escritas a mano y envejecían. */
export function nationalFacts(team: string): { n: number; a: number; b: number } {
  const items = teamItems(team);
  const stores = (kit: TypeKey) =>
    Math.max(1, ...items.filter((it) => it.product.season === "2026" && it.product.typeKey === kit && getAgeGroup(it.product) === "men").map((it) => new Set(it.product.offers.filter((o) => o.inStock).map((o) => getRetailerFamily(o.store))).size));
  return { n: items.length, a: stores("home"), b: stores("away") };
}

export interface HubStats {
  count: number;
  stores: number;
  minEur: number;
  minOffer: Offer | undefined;
}

export function statsOf(items: HubItem[]): HubStats {
  const stores = new Set<string>();
  let min: HubItem | undefined;
  // "Desde X" de la oficial si hay alguna: la réplica de FansJerseyHub a
  // 29,99 USD tapaba la oficial de ~84 € (auditoría 2026-12-17).
  const official = items.some((it) => !isReplica(it.offer.store));
  for (const it of items) {
    for (const o of it.product.offers) if (o.inStock) stores.add(getRetailerFamily(o.store));
    if (official && isReplica(it.offer.store)) continue;
    if (!min || it.eur < min.eur) min = it;
  }
  return { count: items.length, stores: stores.size, minEur: min?.eur ?? 0, minOffer: min?.offer };
}

export function cheapest(items: HubItem[], n: number): HubItem[] {
  return [...items].sort((a, b) => a.eur - b.eur).slice(0, n);
}

export function teamName(team: string, locale: "es" | "en" | "pt" | "fr" | "it"): string {
  return teamNames[team as TeamKey]?.[locale] ?? team;
}

export function kindsLabel(items: HubItem[], locale: "es" | "en" | "pt" | "fr" | "it"): string {
  const seen = new Set<TypeKey>();
  for (const it of items) if (getAgeGroup(it.product) === "men") seen.add(it.product.typeKey);
  return TYPE_ORDER.filter((t) => seen.has(t))
    .map((t) => typeNames[t][locale].toLowerCase())
    .join(", ");
}

export { LEAGUES };

// Camisetas de temporada que entraron al catálogo en los últimos `days` días,
// de la más nueva a la más vieja (para /novedades). La fecha de alta sale de
// productFirstSeen.json, que arma scripts/catalog-mining/first_seen.py desde
// el historial de git -- NO de la historia de precios, cuyas URLs de Awin
// cambian entre descargas y reinician la fecha.
export function newArrivals(days = 30): (HubItem & { since: string })[] {
  const cutoff = new Date(Date.now() - days * 86_400_000).toISOString().slice(0, 10);
  const out: (HubItem & { since: string })[] = [];
  for (const product of products) {
    // Solo la temporada en curso: una camiseta 2025/26 que NOSOTROS sumamos
    // hace poco (las de mujer del 28-09, por ejemplo) no es una camiseta nueva.
    if (product.typeKey === "retro" || !/^(2026\/27|2026)$/.test(product.season)) continue;
    const since = (firstSeen as Record<string, string>)[product.id];
    if (!since || since < cutoff) continue;
    const offer = bestOffer(product);
    if (!offer) continue;
    out.push({ product, offer, eur: offerTotalInEUR(offer), since });
  }
  return out.sort((a, b) => b.since.localeCompare(a.since) || a.eur - b.eur);
}
