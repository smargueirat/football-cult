"use client";

import Link from "@/lib/i18n/LocaleLink";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { useCompare } from "@/lib/compare/CompareContext";
import { useCountry } from "@/lib/country/CountryContext";
import { displayTitleForCountry, teamNames, kitTypeName } from "@/lib/productMeta";
import { useItems } from "@/lib/useItems";

// Separado de CompareBar.tsx a propósito -- ver el comentario largo ahí.
// Este archivo (y sólo este) tiene el import real de products.ts, así
// que sólo se carga cuando alguien realmente puso algo a comparar.
//
// Un entry puede ser una camiseta o una bota -- mismo comportamiento
// pedido explícitamente por el usuario. Se resuelve contra el catálogo
// que corresponda.
export default function CompareBarContent() {
  const { locale, t } = useLanguage();
  const { countryCode } = useCountry();
  const { compareList, toggleCompare, clearCompare } = useCompare();

  const items = useItems(compareList.map((e) => e.productId));
  const entries = compareList
    .map((entry) => (items?.[entry.productId] ? { entry, ...items[entry.productId] } : null))
    .filter((e): e is NonNullable<typeof e> => e !== null);

  return (
    <div
      // Encima de la barra de compra del celular (--offer-h) y del aviso de cookies.
      style={{ bottom: "calc(var(--consent-h, 0px) + var(--offer-h, 0px))" }}
      className="fixed inset-x-0 z-40 flex justify-center px-4 pb-4 pt-2 max-sm:pb-2"
    >
      <div className="vintage-card flex w-full max-w-xl items-center gap-3 rounded-2xl p-3">
        <span className="font-tagline hidden shrink-0 text-xs not-italic text-[#5b5442] sm:block">
          {t.compare.barTitle}
        </span>
        <div className="flex flex-1 items-center gap-2 overflow-x-auto [scrollbar-width:none] [&::-webkit-scrollbar]:hidden">
          {entries.map((item) => {
            const displayName =
              item.kind === "boot"
                ? item.boot.model
                : item.kind === "glove"
                  ? item.glove.model
                  : item.kind === "ball"
                    ? item.ball.model
                    : item.kind === "apparel"
                      ? item.apparel.model
                      : item.kind === "ticket"
                        ? item.ticket.event
                        : displayTitleForCountry(item.product, countryCode, locale) ??
                        `${teamNames[item.product.teamKey][locale]} ${kitTypeName(item.product, locale)}`;
            return (
            <span
              key={`${item.entry.productId}-${item.entry.store}`}
              className="flex shrink-0 items-center gap-1.5 rounded-full border border-[#C9A24B]/30 bg-white/70 px-3 py-1.5 text-xs text-[#3a3a36]"
            >
              <span className="flex max-w-[14rem] flex-col leading-tight">
                <span className="truncate">{displayName}</span>
                <span className="text-[10px] text-[#9a9a94]">{item.entry.store}</span>
              </span>
              <button
                onClick={() => toggleCompare(item.entry.productId, item.entry.store)}
                aria-label={t.compare.remove}
                className="text-[#675c44] hover:text-[#1a1a1a]"
              >
                ✕
              </button>
            </span>
            );
          })}
        </div>
        <button
          onClick={clearCompare}
          className="hidden shrink-0 text-xs text-[#675c44] hover:text-[#1a1a1a] sm:block"
        >
          {t.compare.clearAll}
        </button>
        <Link
          href="/comparar"
          className="shrink-0 rounded-full bg-[#1B3B2B] px-4 py-2 text-xs font-medium text-[#F3E9C9] transition-colors hover:bg-[#15301f]"
        >
          {t.compare.viewComparison}
        </Link>
      </div>
    </div>
  );
}
