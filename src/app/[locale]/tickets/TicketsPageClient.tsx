"use client";

import { countText } from "@/lib/i18n/count";
import { useEffect, useMemo, useState } from "react";
import BackToCatalogLink from "@/components/BackToCatalogLink";
import type { TicketProduct } from "@/data/tickets";
import type { TicketSeed } from "@/lib/catalogSeed";
import TicketCard from "@/components/TicketCard";
import Chip from "@/components/Chip";
import ScrollArrowRow from "@/components/ScrollArrowRow";
import FilterSheet from "@/components/FilterSheet";
import SortDropdown from "@/components/SortDropdown";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { markCatalogVisited } from "@/lib/search/catalogVisit";
import { useKeepScroll, useKept, useKeptQuery } from "@/lib/search/backRestore";
import { hasWords, splitWords, ticketHay } from "@/lib/search/words";
import { useCatalogPool } from "@/lib/useCatalogPool";
import { ticketHasRealComparison } from "@/lib/offerMoney";

const PAGE_SIZE = 24;

// Listado propio (no GearListClient -- forma de datos distinta, sin
// talles). Filtros y formato de Filtros/Orden agregados 2026-09-18
// (pedido explícito del usuario: primero "filtro de ciudad, por club,
// por fecha, por liga", después "los filtros tienen que tener este
// formato siempre, como hiciste con los botines" -- mismo FilterSheet/
// SortDropdown que ya usan guantes/pelotas/ropa, ver esos archivos).
//
// Ciudad: el feed solo trae el nombre del estadio, así que la ciudad sale
// de Wikidata (scripts/tickets-mining/resolve_venue_cities.py, dato real
// cacheado en venue_cities.json -- pedido explícito del usuario: "fijate
// de dónde es el estadio y ahí matcheás ciudad"). Estadios sin resolver
// quedan sin ciudad (no aparecen en ese filtro), nunca inventada.
// Club: el evento es siempre "Equipo A vs Equipo B", separado acá para
// poder filtrar por cualquiera de los dos lados.
function splitTeams(event: string): [string, string] {
  const [a, b] = event.split(/\s+vs\s+/i);
  return [a?.trim() ?? event, b?.trim() ?? ""];
}

// Cruces sin definir del feed ("1A", "W53", "Winner ESP/FRA", "TBC"): no son un club.
const PLACEHOLDER = /^(\d[A-H]|W\d+|TBC|TBD|Winner .*)$/;

type SortKey = "dateAsc" | "dateDesc";

// Hubs (2026-10-09, /tickets/equipo/x y /tickets/competicion/x): recortan
// el listado a un equipo o competición (nombre tal cual viene en el feed) y
// el H1 lo pone la página de servidor, así que aquí se omite la cabecera.
export default function TicketsPageClient({
  forcedClub,
  forcedCompetition,
  seed,
}: { forcedClub?: string; forcedCompetition?: string; seed: TicketSeed }) {
  const { t } = useLanguage();
  const isHub = !!(forcedClub || forcedCompetition);
  // Primera tanda del HTML; si hay más, el catálogo entero llega del JSON
  // (antes iba como JavaScript en el bundle: 1,5 MB en cada página de entradas).
  const { items: all, full: loaded } = useCatalogPool<TicketProduct>(seed.items, seed.url, true);
  const pool = useMemo(
    () =>
      all.filter(
        (tk) => (!forcedClub || splitTeams(tk.event).includes(forcedClub)) && (!forcedCompetition || tk.competition === forcedCompetition),
      ),
    [all, forcedClub, forcedCompetition],
  );
  const comparedCount = useMemo(() => (loaded ? pool.filter((p) => ticketHasRealComparison(p.offers)).length : seed.compared), [pool, loaded, seed.compared]);
  const [query, setQuery] = useKeptQuery();
  const [visible, setVisible] = useKept("n", PAGE_SIZE);
  const [filtersOpen, setFiltersOpen] = useState(false);
  const [sortBy, setSortBy] = useKept<SortKey>("sort", "dateAsc");
  const [clubFilter, setClubFilter] = useKept("club", "");
  const [leagueFilter, setLeagueFilter] = useKept("league", "");
  const [venueFilter, setVenueFilter] = useKept("venue", "");
  const [cityFilter, setCityFilter] = useKept("city", "");
  const [dateFrom, setDateFrom] = useKept("from", "");
  const [dateTo, setDateTo] = useKept("to", "");

  useEffect(() => {
    markCatalogVisited();
  }, []);

  const activeFilterCount = [clubFilter, leagueFilter, venueFilter, cityFilter, dateFrom, dateTo].filter(Boolean).length;
  function clearAllFilters() {
    setClubFilter("");
    setLeagueFilter("");
    setVenueFilter("");
    setCityFilter("");
    setDateFrom("");
    setDateTo("");
    setVisible(PAGE_SIZE);
  }

  const clubs = useMemo(
    () => [...new Set(pool.flatMap((tk) => splitTeams(tk.event)))].filter((c) => c && c !== forcedClub && !PLACEHOLDER.test(c)).sort((a, b) => a.localeCompare(b)),
    [pool, forcedClub],
  );
  const leagues = useMemo(
    () => [...new Set(pool.map((tk) => tk.competition))].sort((a, b) => a.localeCompare(b)),
    [pool],
  );
  const cities = useMemo(
    () => [...new Set(pool.map((tk) => tk.city).filter((c): c is string => !!c))].sort((a, b) => a.localeCompare(b)),
    [pool],
  );
  const venues = useMemo(
    () => [...new Set(pool.map((tk) => tk.venue))].sort((a, b) => a.localeCompare(b)),
    [pool],
  );

  const filtered = useMemo(() => {
    const words = splitWords(query);
    const base = pool.filter((tk) => {
      if (words.length && !hasWords(ticketHay(tk), words)) return false;
      if (clubFilter && !splitTeams(tk.event).includes(clubFilter)) return false;
      if (leagueFilter && tk.competition !== leagueFilter) return false;
      if (venueFilter && tk.venue !== venueFilter) return false;
      if (cityFilter && tk.city !== cityFilter) return false;
      if (dateFrom && tk.date < dateFrom) return false;
      if (dateTo && tk.date > dateTo) return false;
      return true;
    });
    return [...base].sort((a, b) => {
      const cmp = `${a.date}T${a.time}`.localeCompare(`${b.date}T${b.time}`);
      return sortBy === "dateAsc" ? cmp : -cmp;
    });
  }, [pool, query, clubFilter, leagueFilter, venueFilter, cityFilter, dateFrom, dateTo, sortBy]);
  useKeepScroll(loaded || filtered.length >= visible);

  return (
    <div className={isHub ? "mb-10" : "mx-auto w-full max-w-[1800px] px-4 py-6 sm:px-8"}>
      {!isHub && (
        <>
          <BackToCatalogLink />
          <h1 className="font-vintage text-2xl text-[#1B3B2B] sm:text-3xl">{t.tickets.pageH1}</h1>
          <p className="mt-1 text-sm text-[#675c44]">{t.tickets.pageSubtitle.replace("{n}", String(seed.total))}</p>
        </>
      )}
      <p className="mt-1 text-xs text-[#675c44]">
        {comparedCount > 0
          ? t.tickets.partialSourceList.replace("{n}", String(comparedCount))
          : t.tickets.singleSourceList}
      </p>

      <div className="vintage-card mt-5 flex flex-col gap-4 rounded-3xl p-5 sm:p-6">
        <div className="flex flex-col gap-2">
          <label htmlFor="tickets-search" className="font-tagline text-sm not-italic text-[#5b5442]">
            {t.search.label}
          </label>
          <div className="relative">
            <svg
              className="pointer-events-none absolute left-4 top-1/2 h-5 w-5 -translate-y-1/2 text-[#a8926a]"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-4.35-4.35M17 11a6 6 0 11-12 0 6 6 0 0112 0z" />
            </svg>
            <input
              id="tickets-search"
              type="text"
              value={query}
              onChange={(e) => {
                setQuery(e.target.value);
                setVisible(PAGE_SIZE);
              }}
              placeholder={t.search.placeholderTickets}
              className="w-full rounded-2xl border border-[#C9A24B]/30 bg-[#FFFDF8] py-4 pl-12 pr-11 text-base text-[#1a1a1a] placeholder-[#a8926a] outline-none transition focus:border-[#1B3B2B]/40 focus:bg-white focus:ring-2 focus:ring-[#1B3B2B]/10"
            />
          </div>
        </div>

        <div className="grid grid-cols-2 gap-3">
          <button
            onClick={() => setFiltersOpen(true)}
            className="relative flex items-center justify-center gap-2 rounded-2xl border border-[#C9A24B]/30 bg-[#FFFDF8] py-3 text-sm font-medium text-[#1a1a1a] transition-colors hover:border-[#1B3B2B]/40"
          >
            <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 4h18M6 12h12M10 20h4" />
            </svg>
            {t.search.filtersButton}
            {activeFilterCount > 0 && (
              <span className="flex h-5 w-5 items-center justify-center rounded-full bg-[#D97706] text-[10px] font-semibold text-white">
                {activeFilterCount}
              </span>
            )}
          </button>
          <SortDropdown
            value={sortBy}
            onChange={setSortBy}
            options={[
              { key: "dateAsc", label: t.tickets.soonestFirst },
              { key: "dateDesc", label: t.tickets.latestFirst },
            ]}
          />
        </div>
      </div>

      <p className="mt-4 text-xs text-[#675c44]">{countText(t.search.resultsCountAll, loaded ? filtered.length : seed.poolSize)}</p>

      <div className="mt-2 grid grid-cols-2 gap-3 sm:grid-cols-3 sm:gap-4 lg:grid-cols-4 xl:grid-cols-5">
        {filtered.slice(0, visible).map((ticket, i) => (
          <TicketCard key={ticket.id} ticket={ticket} priority={i < 4} />
        ))}
      </div>

      {visible < filtered.length && (
        <div className="mt-6 flex justify-center">
          <button
            onClick={() => setVisible((v) => v + PAGE_SIZE)}
            className="vintage-plaque rounded-xl px-5 py-2.5 text-sm font-semibold"
          >
            {t.search.loadMore}
          </button>
        </div>
      )}

      <FilterSheet
        open={filtersOpen}
        onClose={() => setFiltersOpen(false)}
        activeCount={activeFilterCount}
        onClear={clearAllFilters}
      >
        {/* Mismo formato de chips que Marca/Talla/Color en guantes/
            pelotas/ropa en TODOS los filtros -- pedido explícito del
            usuario ("hacelo así", con captura de esos chips), única
            excepción la fecha (calendario real, ver más abajo). Club
            (~cientos de equipos) y Estadio (228) quedan como fila de
            chips scrolleable igual que Marca -- más largas de recorrer
            que Liga, pero mismo criterio de consistencia visual que el
            usuario pidió por sobre la compacidad. Siempre alfabético
            (pedido explícito). */}
        <div className="flex flex-col gap-1.5">
          <span className="text-xs text-[#675c44]">{t.tickets.clubLabel}:</span>
          <ScrollArrowRow className="-mx-5 gap-2 px-5">
            <Chip active={clubFilter === ""} onClick={() => { setClubFilter(""); setVisible(PAGE_SIZE); }} className="flex-shrink-0 whitespace-nowrap">
              {t.search.allCategories}
            </Chip>
            {clubs.map((c) => (
              <Chip key={c} active={clubFilter === c} onClick={() => { setClubFilter(c); setVisible(PAGE_SIZE); }} className="flex-shrink-0 whitespace-nowrap">
                {c}
              </Chip>
            ))}
          </ScrollArrowRow>
        </div>

        <div className="flex flex-col gap-1.5">
          <span className="text-xs text-[#675c44]">{t.tickets.cityLabel}:</span>
          <ScrollArrowRow className="-mx-5 gap-2 px-5">
            <Chip active={cityFilter === ""} onClick={() => { setCityFilter(""); setVisible(PAGE_SIZE); }} className="flex-shrink-0 whitespace-nowrap">
              {t.search.allCategories}
            </Chip>
            {cities.map((c) => (
              <Chip key={c} active={cityFilter === c} onClick={() => { setCityFilter(c); setVisible(PAGE_SIZE); }} className="flex-shrink-0 whitespace-nowrap">
                {c}
              </Chip>
            ))}
          </ScrollArrowRow>
        </div>

        <div className="flex flex-col gap-1.5">
          <span className="text-xs text-[#675c44]">{t.tickets.venueLabel}:</span>
          <ScrollArrowRow className="-mx-5 gap-2 px-5">
            <Chip active={venueFilter === ""} onClick={() => { setVenueFilter(""); setVisible(PAGE_SIZE); }} className="flex-shrink-0 whitespace-nowrap">
              {t.search.allCategories}
            </Chip>
            {venues.map((v) => (
              <Chip key={v} active={venueFilter === v} onClick={() => { setVenueFilter(v); setVisible(PAGE_SIZE); }} className="flex-shrink-0 whitespace-nowrap">
                {v}
              </Chip>
            ))}
          </ScrollArrowRow>
        </div>

        {!forcedCompetition && (
        <div className="flex flex-col gap-1.5">
          <span className="text-xs text-[#675c44]">{t.tickets.leagueLabel}:</span>
          <ScrollArrowRow className="-mx-5 gap-2 px-5">
            <Chip active={leagueFilter === ""} onClick={() => { setLeagueFilter(""); setVisible(PAGE_SIZE); }} className="flex-shrink-0 whitespace-nowrap">
              {t.search.allCategories}
            </Chip>
            {leagues.map((l) => (
              <Chip key={l} active={leagueFilter === l} onClick={() => { setLeagueFilter(l); setVisible(PAGE_SIZE); }} className="flex-shrink-0 whitespace-nowrap">
                {l}
              </Chip>
            ))}
          </ScrollArrowRow>
        </div>
        )}

        {/* Fecha: única excepción al formato de chips -- rango real con
            dos <input type="date"> (calendario nativo del navegador/SO
            al tocarlos), pedido explícito del usuario: "el de fecha
            tiene que ser un calendario, para elegir desde qué hasta qué
            fecha". */}
        <div className="flex flex-col gap-1.5">
          <span className="text-xs text-[#675c44]">{t.tickets.dateLabel}:</span>
          <div className="grid grid-cols-2 gap-2">
            <div className="flex flex-col gap-1">
              <span className="text-[10px] text-[#9a9a94]">{t.tickets.dateFromLabel}</span>
              <input
                type="date"
                value={dateFrom}
                max={dateTo || undefined}
                onChange={(e) => { setDateFrom(e.target.value); setVisible(PAGE_SIZE); }}
                aria-label={t.tickets.dateFromLabel}
                className="w-full rounded-2xl border border-[#C9A24B]/30 bg-[#FFFDF8] px-4 py-3 text-sm text-[#1a1a1a] outline-none transition focus:border-[#1B3B2B]/40 focus:bg-white focus:ring-2 focus:ring-[#1B3B2B]/10"
              />
            </div>
            <div className="flex flex-col gap-1">
              <span className="text-[10px] text-[#9a9a94]">{t.tickets.dateToLabel}</span>
              <input
                type="date"
                value={dateTo}
                min={dateFrom || undefined}
                onChange={(e) => { setDateTo(e.target.value); setVisible(PAGE_SIZE); }}
                aria-label={t.tickets.dateToLabel}
                className="w-full rounded-2xl border border-[#C9A24B]/30 bg-[#FFFDF8] px-4 py-3 text-sm text-[#1a1a1a] outline-none transition focus:border-[#1B3B2B]/40 focus:bg-white focus:ring-2 focus:ring-[#1B3B2B]/10"
              />
            </div>
          </div>
        </div>
      </FilterSheet>
    </div>
  );
}
