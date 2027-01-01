"use client";

import { countText } from "@/lib/i18n/count";
import { useEffect, useMemo, useState } from "react";
import BackToCatalogLink from "./BackToCatalogLink";
import CodeHits from "./CodeHits";
import GearCard from "./GearCard";
import Chip from "./Chip";
import ScrollArrowRow from "./ScrollArrowRow";
import FilterSheet from "./FilterSheet";
import SortDropdown from "./SortDropdown";
import { useCountry } from "@/lib/country/CountryContext";
import { offersForCountry, shipsAnywhere } from "@/lib/productMeta";
import { CONV, splitPlaceholder } from "@/lib/convStrings";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { localizeGearColour, localizeGearModel } from "@/lib/gearText";
import { offerTotalInEUR, type OfferCurrencyCode } from "@/lib/offerMoney";
import { markCatalogVisited } from "@/lib/search/catalogVisit";
import { useSearchFilter } from "@/lib/search/SearchFilterContext";
import { useKeepScroll, useKept, useKeptQuery } from "@/lib/search/backRestore";
import { gearHay, hasWords, splitWords } from "@/lib/search/words";
import { offersWithSize, sortedSizes } from "@/lib/sizeScope";

// Listado de equipamiento: guantes, pelotas, ropa y entrenamiento. Grilla +
// búsqueda + Filtros/Orden con el mismo formato que botas (pedido del
// usuario: "los filtros tienen que tener este formato siempre"). Ropa y
// entrenamiento suman la fila de Tipo (`types`); guantes y pelotas no la
// tienen. Hasta el 2026-12-18 eran dos copias casi idénticas
// (GearListClient y ApparelListClient): unificadas en la convergencia de
// componentes de la auditoría.
export const APPAREL_TYPES = ["shorts", "jacket", "pants", "socks", "sweatshirt", "polo", "set", "tshirt", "shinguards", "bag", "armband", "baselayer"] as const;

interface GearOffer {
  store: string;
  url?: string;
  h?: string;
  price: number;
  priceMax?: number;
  shipping: number;
  currency: OfferCurrencyCode;
  imageUrl?: string;
  sizes: string[];
}
interface GearProductLike {
  id: string;
  img?: string;
  brand: string;
  model: string;
  colour: string;
  type?: string;
  offers: GearOffer[];
}

type SortKey = "relevance" | "priceAsc" | "priceDesc";
const PAGE_SIZE = 24;

export default function GearListClient({
  items,
  pageTitle,
  pageSubtitle,
  types = [],
  typeLabel = (ty) => ty,
  typeFilterLabel = "",
  basePath,
  total,
  relevance = false,
}: {
  items: GearProductLike[];
  pageTitle: string;
  pageSubtitle: string;
  /** Fila de Tipo (ropa, entrenamiento); sin tipos no se muestra. */
  types?: readonly string[];
  typeLabel?: (ty: string) => string;
  typeFilterLabel?: string;
  basePath: "guantes" | "pelotas" | "ropa" | "entrenamiento";
  /** Total real mientras llega el listado completo (useGearList). */
  total?: number;
  /** El listado ya llega ordenado por relevancia (src/lib/gearList.ts): es el orden por defecto. */
  relevance?: boolean;
}) {
  const { t, locale } = useLanguage();
  const { countryCode, country } = useCountry();
  const [query, setQuery] = useKeptQuery();
  const [visible, setVisible] = useKept("n", PAGE_SIZE);
  const [filtersOpen, setFiltersOpen] = useState(false);
  const [sortBy, setSortBy] = useKept<SortKey>("sort", relevance ? "relevance" : "priceAsc");
  const [typeFilter, setTypeFilter] = useKept("type", "");
  const [brandFilter, setBrandFilter] = useKept("brand", "");
  // En el contexto (por sección) para que la ficha sepa con qué talla se llegó.
  const { gearSize, setGearSize } = useSearchFilter();
  const sizeFilter = gearSize[basePath] ?? "";
  const setSizeFilter = (s: string) => setGearSize(basePath, s);
  const [colourFilter, setColourFilter] = useKept("colour", "");

  useEffect(() => {
    markCatalogVisited();
  }, []);

  const activeFilterCount = [typeFilter, brandFilter, sizeFilter, colourFilter].filter(Boolean).length;

  // Hasta que llega el listado completo (useGearList) hay solo las primeras fichas.

  const pending = total != null && items.length < total;
  function clearAllFilters() {
    setTypeFilter("");
    setBrandFilter("");
    setSizeFilter("");
    setColourFilter("");
    setVisible(PAGE_SIZE);
  }

  const scopedByType = useMemo(
    () => (typeFilter ? items.filter((i) => i.type === typeFilter) : items),
    [items, typeFilter],
  );
  const brands = useMemo(
    () => [...new Set(scopedByType.map((i) => i.brand))].sort((a, b) => a.localeCompare(b)),
    [scopedByType],
  );
  const sizes = useMemo(
    () =>
      // Una chip por talla aunque cada tienda la escriba distinto ("XXL"/"2XL").
      sortedSizes(scopedByType.flatMap((i) => i.offers.flatMap((o) => o.sizes))),
    [scopedByType],
  );
  const colours = useMemo(
    () =>
      [...new Set(scopedByType.map((i) => i.colour))]
        .filter((c) => c && c !== "N/D")
        .sort((a, b) => a.localeCompare(b)),
    [scopedByType],
  );

  const filtered = useMemo(() => {
    const words = splitWords(query);
    // Con talla filtrada, cada ficha se queda solo con las tiendas que la
    // tienen: precio, orden y "mejor oferta" salen de ellas (sizeScope.ts).
    const pool = sizeFilter
      ? items.map((i) => ({ ...i, offers: offersWithSize(i.offers, [sizeFilter]) })).filter((i) => i.offers.length > 0)
      : items;
    const base = pool.filter((i) => {
      if (words.length && !hasWords(gearHay(i, localizeGearModel(i.model, i.brand, locale), basePath), words)) return false;
      if (typeFilter && i.type !== typeFilter) return false;
      if (!shipsAnywhere(i.offers, countryCode)) return false;
      if (brandFilter && i.brand !== brandFilter) return false;
      if (colourFilter && i.colour !== colourFilter) return false;
      return true;
    });
    const total = (p: GearProductLike) => Math.min(...offersForCountry(p.offers, countryCode).map(offerTotalInEUR));
    if (sortBy === "relevance") return base; // el orden del array ya es el de relevancia
    return [...base].sort((a, b) => (sortBy === "priceAsc" ? total(a) - total(b) : total(b) - total(a)));
  }, [items, query, typeFilter, brandFilter, sizeFilter, colourFilter, sortBy, countryCode, locale, basePath]);

  useKeepScroll(!pending || filtered.length >= visible);

  function resetPage() {
    setVisible(PAGE_SIZE);
  }

  return (
    <div className="mx-auto w-full max-w-[1800px] px-4 py-6 sm:px-8">
      <BackToCatalogLink />
      <h1 className="font-vintage text-2xl text-[#1B3B2B] sm:text-3xl">{pageTitle}</h1>
      <p className="mt-1 text-sm text-[#675c44]">{pageSubtitle.replace("{n}", String(total ?? items.length))}</p>

      <div className="vintage-card mt-5 flex flex-col gap-4 rounded-3xl p-5 sm:p-6">
        <div className="flex flex-col gap-2">
          <label htmlFor="gear-search" className="font-tagline text-sm not-italic text-[#5b5442]">
            {splitPlaceholder(t.search.placeholderGear).label}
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
              id="gear-search"
              type="text"
              value={query}
              onChange={(e) => {
                setQuery(e.target.value);
                resetPage();
              }}
              placeholder={splitPlaceholder(t.search.placeholderGear).example}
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
              ...(relevance ? [{ key: "relevance" as const, label: t.search.sortRelevance }] : []),
              { key: "priceAsc", label: t.search.sortPriceAsc },
              { key: "priceDesc", label: t.search.sortPriceDesc },
            ]}
          />
        </div>
      </div>

      {filtered.length === 0 && (
        pending ? (
          <div className="mt-4 h-72 w-full animate-pulse rounded-2xl bg-[#C9A24B]/10" />
        ) : (
          <div className="mt-6 flex flex-col items-start gap-3">
            <p className="text-sm text-[#675c44]">
              {query.trim() || activeFilterCount ? CONV[locale].noGearMatch : CONV[locale].sectionNoShip.replace("{country}", country.name[locale])}
            </p>
            <CodeHits query={query} />
            {query.trim() && (
              <button onClick={() => { setQuery(""); resetPage(); }} className="text-sm text-[#1B3B2B] underline underline-offset-4">
                {t.search.clearAria}
              </button>
            )}
          </div>
        )
      )}

      {/* Con filtros puestos y el listado a medio bajar el número no vale: "3 artículos" donde hay 825. */}
      {filtered.length > 0 && <p className="mt-4 min-h-4 text-xs text-[#675c44]">{(!pending || (!query.trim() && !activeFilterCount)) && countText(t.search.resultsCountAll, pending ? total : filtered.length)}</p>}

      <div className="mt-2 grid grid-cols-2 gap-3 sm:grid-cols-3 sm:gap-4 lg:grid-cols-4 xl:grid-cols-5">
        {filtered.slice(0, visible).map((item, i) => (
          <GearCard key={item.id} item={item} basePath={basePath} priority={i < 4} />
        ))}
      </div>

      {(visible < filtered.length || pending) && (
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
        {types.length > 0 && (
        <div className="flex flex-col gap-1.5">
          <span className="text-xs text-[#675c44]">{typeFilterLabel}:</span>
          <ScrollArrowRow className="-mx-5 gap-2 px-5">
            <Chip active={typeFilter === ""} onClick={() => { setTypeFilter(""); resetPage(); }} className="flex-shrink-0 whitespace-nowrap">
              {t.search.allCategories}
            </Chip>
            {types.map((ty) => (
              <Chip key={ty} active={typeFilter === ty} onClick={() => { setTypeFilter(ty); setBrandFilter(""); setSizeFilter(""); setColourFilter(""); resetPage(); }} className="flex-shrink-0 whitespace-nowrap">
                {typeLabel(ty)}
              </Chip>
            ))}
          </ScrollArrowRow>
        </div>
        )}

        <div className="flex flex-col gap-1.5">
          <span className="text-xs text-[#675c44]">{t.search.brandLabel}:</span>
          <ScrollArrowRow className="-mx-5 gap-2 px-5">
            <Chip active={brandFilter === ""} onClick={() => { setBrandFilter(""); resetPage(); }} className="flex-shrink-0 whitespace-nowrap">
              {t.search.allCategories}
            </Chip>
            {brands.map((b) => (
              <Chip key={b} active={brandFilter === b} onClick={() => { setBrandFilter(b); resetPage(); }} className="flex-shrink-0 whitespace-nowrap">
                {b}
              </Chip>
            ))}
          </ScrollArrowRow>
        </div>

        <div className="flex flex-col gap-1.5">
          <span className="text-xs text-[#675c44]">{t.search.sizeLabel}:</span>
          <ScrollArrowRow className="-mx-5 gap-2 px-5">
            <Chip active={sizeFilter === ""} onClick={() => { setSizeFilter(""); resetPage(); }} className="flex-shrink-0 whitespace-nowrap">
              {t.search.allCategories}
            </Chip>
            {sizes.map((s) => (
              <Chip key={s} active={sizeFilter === s} onClick={() => { setSizeFilter(s); resetPage(); }} className="flex-shrink-0 whitespace-nowrap">
                {s}
              </Chip>
            ))}
          </ScrollArrowRow>
        </div>

        <div className="flex flex-col gap-1.5">
          <span className="text-xs text-[#675c44]">{t.search.colorLabel}:</span>
          <ScrollArrowRow className="-mx-5 gap-2 px-5">
            <Chip active={colourFilter === ""} onClick={() => { setColourFilter(""); resetPage(); }} className="flex-shrink-0 whitespace-nowrap">
              {t.search.allCategories}
            </Chip>
            {colours.map((c) => (
              <Chip key={c} active={colourFilter === c} onClick={() => { setColourFilter(c); resetPage(); }} className="flex-shrink-0 whitespace-nowrap">
                {localizeGearColour(c, locale)}
              </Chip>
            ))}
          </ScrollArrowRow>
        </div>
      </FilterSheet>
    </div>
  );
}
