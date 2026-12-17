import type { OfferPriceStats } from "@/lib/priceArchive";
import NoCommissionTag from "@/components/NoCommissionTag";

/** Prueba social que se puede comprobar: tiendas comparadas y, solo si el
 *  precio de hoy ES el mínimo de nuestro archivo (14+ días, con cambios),
 *  "Precio más bajo en N días". */
export function proofLine(stores: string, stats: OfferPriceStats | null | undefined, price: number, lowestTpl: string): string {
  const low = stats && stats.distinct > 1 && stats.current === stats.min && price === stats.current;
  return [stores, low ? lowestTpl.replace("{days}", String(stats.coverageDays)) : ""].filter(Boolean).join(" · ");
}

// CTA principal de la ficha en pantallas donde no está la barra fija:
// total (con envío cuando está medido), tienda, prueba social y botón.
// Sin estado ni efectos: sirve en server y client components.
export default function BestOfferBox({
  label,
  total,
  approx,
  store,
  badge,
  proof,
  goLabel,
  href,
  onClick,
  alt,
  className = "",
}: {
  label: string;
  total: string;
  approx?: string | null;
  store: string;
  /** Chapa junto a la tienda ("Réplica (no oficial)"). */
  badge?: string;
  /** "Comparando 5 tiendas · Precio más bajo en 30 días" (solo lo que es verdad). */
  proof?: string;
  goLabel: string;
  href: string;
  onClick?: () => void;
  /** Segunda salida cuando la destacada es una réplica: la oficial más barata. */
  alt?: { text: string; href: string; onClick?: () => void };
  /** Display y alineación, p. ej. "mt-3 flex items-center". */
  className?: string;
}) {
  return (
    <div
      data-testid="best-offer-box"
      className={`justify-between gap-4 rounded-2xl border border-[#B8923F]/60 bg-white/70 p-4 ring-1 ring-[#C9A24B]/30 ${className}`}
    >
      <div className="min-w-0">
        <p className="text-[11px] uppercase tracking-wide text-[#675c44]">{label}</p>
        <p className="text-2xl font-semibold leading-tight text-[#B45309]">
          {total}
          {approx && <span className="ml-2 text-sm font-normal text-[#675c44]">{approx}</span>}
        </p>
        <p className="text-sm text-[#675c44]">
          {store} <NoCommissionTag store={store} />
          {badge && (
            <span className="ml-2 rounded-full bg-[#B45309]/15 px-2 py-0.5 align-middle text-[10px] font-semibold uppercase tracking-wide text-[#B45309]">
              {badge}
            </span>
          )}
        </p>
        {proof && <p className="mt-0.5 text-xs font-medium text-[#1B3B2B]">{proof}</p>}
        {alt && (
          <a href={alt.href} target="_blank" rel="noopener noreferrer nofollow sponsored" onClick={alt.onClick} className="mt-1 inline-block text-xs font-semibold text-[#1B3B2B] underline underline-offset-2">
            {alt.text} →
          </a>
        )}
      </div>
      <a
        href={href}
        target="_blank"
        rel="noopener noreferrer nofollow sponsored"
        onClick={onClick}
        className="flex min-h-11 shrink-0 items-center justify-center gap-1.5 rounded-full bg-[#1B3B2B] px-5 py-2.5 text-sm font-medium text-[#F3E9C9] transition-colors hover:bg-[#15301f]"
      >
        {goLabel}
        <span aria-hidden>→</span>
      </a>
    </div>
  );
}
