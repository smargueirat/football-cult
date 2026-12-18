"use client";

import type { ReactNode } from "react";
import ApproxPrice from "./ApproxPrice";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { useCompare } from "@/lib/compare/CompareContext";
import type { OfferCurrencyCode } from "@/lib/offerMoney";

// La fila de oferta de TODAS las fichas (camisetas, botas, equipamiento y
// entradas; auditoría 12-17, "1 ficha"): quién la vende, qué es, cuánto
// cuesta en total y el botón a la tienda. Cada ficha solo decide qué va en
// cada hueco (chapas, líneas de detalle).
export default function OfferRow({
  leading,
  store,
  tags,
  compare,
  badges,
  details,
  totalLabel,
  total,
  amount,
  currency,
  highlight = false,
  href,
  onClick,
  ctaLabel,
  dimmed = false,
  stamp,
  selected = false,
  onSelect,
}: {
  /** Círculo con la inicial de la tienda o miniatura de su foto. */
  leading: ReactNode;
  store: string;
  /** Chapas junto al nombre (sin comisión, versión, época...). */
  tags?: ReactNode;
  compare?: { id: string; store: string };
  /** Fila de altura fija bajo el nombre (mejor precio, réplica...). */
  badges?: ReactNode;
  details?: ReactNode;
  totalLabel: string;
  total: string;
  amount: number;
  currency: OfferCurrencyCode;
  highlight?: boolean;
  href: string;
  onClick: () => void;
  ctaLabel: string;
  /** Atenuada: sin la talla elegida o sin envío al país. */
  dimmed?: boolean;
  /** Sello en la esquina ("No disponible en España"). */
  stamp?: string;
  /** Botas/equipamiento: tocar la fila muestra la foto de esa tienda. */
  selected?: boolean;
  onSelect?: () => void;
}) {
  const { t } = useLanguage();
  const { isComparing, toggleCompare, maxReached } = useCompare();
  const comparing = compare ? isComparing(compare.id, compare.store) : false;
  return (
    // div, no button: adentro hay un <a> y un <button> reales.
    <div
      onClick={onSelect}
      className={`vintage-card relative overflow-hidden rounded-2xl transition-opacity duration-300 ${onSelect ? "cursor-pointer" : ""} ${
        selected ? "border-[#1B3B2B] ring-1 ring-[#1B3B2B]" : highlight ? "border-[#B8923F]/70 ring-1 ring-[#C9A24B]/30" : ""
      }`}
    >
      <div className={`flex flex-col gap-3 p-4 sm:flex-row sm:items-center sm:justify-between ${dimmed ? "pointer-events-none opacity-40" : ""}`}>
        <div className="flex items-center gap-3">
          {leading}
          <div>
            <div className="flex flex-wrap items-center gap-2">
              <p className="font-card-title text-base tracking-wide text-[#1B3B2B]">{store}</p>
              {tags}
              {compare && (
                <button
                  type="button"
                  onClick={(e) => {
                    e.stopPropagation();
                    toggleCompare(compare.id, compare.store);
                  }}
                  disabled={!comparing && maxReached}
                  title={!comparing && maxReached ? t.compare.maxReached : undefined}
                  className={`flex items-center gap-1 rounded-full border px-2 py-0.5 text-[11px] font-medium transition-colors disabled:cursor-not-allowed disabled:opacity-40 ${
                    comparing
                      ? "border-[#1B3B2B] bg-[#1B3B2B] text-[#F3E9C9]"
                      : "border-[#C9A24B]/40 bg-white/60 text-[#675c44] hover:border-[#1B3B2B]/40 hover:text-[#1a1a1a]"
                  }`}
                >
                  <svg className="h-3 w-3 flex-shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M9 17V7m0 10a2 2 0 01-2 2H5a2 2 0 01-2-2V7a2 2 0 012-2h2a2 2 0 012 2m0 10a2 2 0 002 2h2a2 2 0 002-2V7a2 2 0 00-2-2h-2a2 2 0 00-2 2"
                    />
                  </svg>
                  {comparing ? t.compare.remove : t.compare.add}
                </button>
              )}
            </div>
            {/* Altura reservada: todas las filas guardan el mismo ritmo, tengan o no chapa. */}
            <div className="flex min-h-[20px] flex-wrap items-center gap-1.5">{badges}</div>
            {details}
          </div>
        </div>

        <div className="flex items-center justify-between gap-4 sm:justify-end">
          <div className="text-right">
            <p className="text-[10px] uppercase tracking-wide text-[#a8926a]">{totalLabel}</p>
            <p className={`text-lg font-semibold ${highlight ? "text-[#B45309]" : "text-[#3a3a36]"}`}>{total}</p>
            <ApproxPrice amount={amount} currency={currency} />
          </div>
          <a
            href={href}
            target="_blank"
            rel="noopener noreferrer nofollow sponsored"
            onClick={(e) => {
              e.stopPropagation();
              onClick();
            }}
            className="group/btn flex min-h-11 items-center justify-center gap-1 whitespace-nowrap rounded-full bg-[#1B3B2B] px-3.5 py-2 text-sm font-medium leading-none text-[#F3E9C9] transition-colors hover:bg-[#15301f]"
          >
            {ctaLabel}
            <svg className="h-3.5 w-3.5 flex-shrink-0 transition-transform group-hover/btn:translate-x-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
            </svg>
          </a>
        </div>
      </div>

      {stamp && (
        <span className="shadow-vintage-sm pointer-events-none absolute right-3 top-3 z-10 rounded border border-[#675c44]/60 bg-[#fffdf8] px-2 py-0.5 text-[10px] font-bold uppercase tracking-widest text-[#675c44]">
          {stamp}
        </span>
      )}
    </div>
  );
}

const AVATAR_COLORS = ["#1F6F4C", "#B45309", "#2563EB", "#7C3AED", "#DB2777", "#0891B2"];

/** Círculo con la inicial de la tienda; el color sale del nombre (estable). */
export function StoreAvatar({ store }: { store: string }) {
  const color = AVATAR_COLORS[[...store].reduce((acc, c) => acc + c.charCodeAt(0), 0) % AVATAR_COLORS.length];
  return (
    <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full text-sm font-semibold text-white" style={{ backgroundColor: color }}>
      {store.charAt(0)}
    </span>
  );
}

/** Chapa de la fila de badges. */
export function RowBadge({ children, tone, title }: { children: ReactNode; tone: "best" | "official" | "replica" | "market" | "plain"; title?: string }) {
  const cls = {
    best: "bg-[#B45309] text-white",
    official: "bg-[#1B3B2B] text-[#F3E9C9]",
    replica: "bg-[#B45309]/15 text-[#B45309]",
    market: "border border-[#675c44]/40 text-[#5b5442]",
    plain: "border border-[#C9A24B]/50 bg-white text-[#675c44]",
  }[tone];
  return <span title={title} className={`rounded-full px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide ${cls}`}>{children}</span>;
}
