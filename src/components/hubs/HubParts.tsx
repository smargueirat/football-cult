import Link from "next/link";
import type { ReactNode } from "react";
import type { HubItem } from "@/lib/hubs";
import { HUB } from "@/lib/hubStrings";
import type { HubLocale } from "@/data/teamMeta";
// teamNames/kitTypeName de productMeta, no del barrel @/data/products: importar
// de ahí arrastra el catálogo entero a cualquier página que use estas piezas.
import { displayTitleForCountry, getAgeGroup, teamNames, kitTypeName } from "@/lib/productMeta";
import { formatOfferMoney, offerTotalInEUR } from "@/lib/offerMoney";
import { getDisplaySrc } from "@/lib/images";
import { mainPhoto } from "@/lib/officialStores";
import { COLOR_LABEL_KEY } from "@/lib/colorClassify";
import { productColorKey } from "@/lib/catalogTags";
import { translations } from "@/lib/i18n/translations";

import { countDistinctRetailers } from "@/lib/retailerFamily";
import HubPrice, { type HubOffer } from "@/components/hubs/HubPrice";
import ShipFilter from "@/components/hubs/ShipFilter";
import SeasonalBanner from "@/components/SeasonalBanner";
import { todayIso } from "@/lib/seasonal";
import { shortDate } from "@/lib/newStrings";
// Piezas de servidor de las páginas hub: HTML puro con <a> reales para
// que Google siga los enlaces sin ejecutar JavaScript.

export function Crumbs({ locale, trail }: { locale: HubLocale; trail: { href?: string; label: string }[] }) {
  return (
    <nav aria-label="breadcrumb" className="mb-3 flex flex-wrap items-center gap-1.5 text-sm text-[#675c44]">
      <Link href={`/${locale}`} className="hover:text-[#1B3B2B]">
        {HUB[locale].home}
      </Link>
      {trail.map((c, i) => (
        <span key={i} className="flex items-center gap-1.5">
          <span aria-hidden>›</span>
          {c.href ? (
            <Link href={c.href} className="hover:text-[#1B3B2B]">
              {c.label}
            </Link>
          ) : (
            <span className="font-medium text-[#1B3B2B]">{c.label}</span>
          )}
        </span>
      ))}
    </nav>
  );
}

/** Una oferta por tienda (la más barata): con eso alcanza para elegir por país. */
function hubOffers(offers: HubItem["product"]["offers"]): HubOffer[] {
  const best = new Map<string, HubItem["offer"]>();
  for (const o of offers) {
    const cur = best.get(o.store);
    if (o.inStock && (!cur || offerTotalInEUR(o) < offerTotalInEUR(cur))) best.set(o.store, o);
  }
  return [...best.values()].map((o) => [o.store, o.price, o.shipping, o.currency]);
}

export function HubHeader({ h1, intro, locale }: { h1: string; intro: string; locale?: HubLocale }) {
  return (
    <header className="mb-8">
      <h1 className="font-vintage text-2xl text-[#1B3B2B] sm:text-4xl">{h1}</h1>
      <p className="mt-3 max-w-3xl text-sm leading-relaxed text-[#675c44] sm:text-base">{intro}</p>
      <div className="mt-4 empty:hidden">
        <SeasonalBanner today={todayIso()} />
      </div>
      {locale && <ShipFilter locale={locale} />}
    </header>
  );
}

export function Section({ title, children }: { title: string; children: ReactNode }) {
  return (
    <section className="mb-10">
      <h2 className="font-vintage mb-4 text-xl text-[#1B3B2B] sm:text-2xl">{title}</h2>
      {children}
    </section>
  );
}

export function JerseyGrid({ items, locale, showTeam, badges }: { items: HubItem[]; locale: HubLocale; showTeam?: boolean; badges?: Record<string, string> }) {
  const s = HUB[locale];
  const short = (product: HubItem["product"]) =>
    `${showTeam ? `${teamNames[product.teamKey][locale]} · ` : ""}${kitTypeName(product, locale)} ${product.season}`;
  // Siete "Entrenamiento 2026/27" iguales en /equipo (auditoría 2026-12-17):
  // si la etiqueta corta se repite, va el título real de la tienda (limpio).
  // No jerseyName de seoMeta: arrastra todos los catálogos y el historial de
  // precios a las 38 páginas que usan estas piezas.
  const count = (keys: string[]) => keys.reduce((m, k) => m.set(k, (m.get(k) ?? 0) + 1), new Map<string, number>());
  const seen = count(items.map(({ product }) => short(product)));
  const labelOf = (product: HubItem["product"]) =>
    (seen.get(short(product))! > 1 && displayTitleForCountry(product, "ES", locale)) || short(product);
  // Mismo título y distinto color (dos de entrenamiento iguales en todo menos el color): se le suma el color.
  const seenTitle = count(items.map(({ product }) => labelOf(product)));
  const colorOf = (product: HubItem["product"]) => translations[locale].search[COLOR_LABEL_KEY[productColorKey(product)]];
  return (
    <ul className="grid grid-cols-2 gap-3 sm:grid-cols-3 sm:gap-4 lg:grid-cols-4 xl:grid-cols-6">
      {items.map(({ product, offer }) => {
        const age = getAgeGroup(product);
        const team = teamNames[product.teamKey][locale];
        const label = seenTitle.get(labelOf(product))! > 1 ? `${labelOf(product)} · ${colorOf(product)}` : labelOf(product);
        const photo = mainPhoto(offer, product.offers);
        const stores = countDistinctRetailers(product.offers.filter((o) => o.inStock));
        return (
          <li key={product.id} data-store={badges ? offer.store : undefined}>
            <Link
              href={`/${locale}/camiseta/${product.id}`}
              className="group flex h-full flex-col overflow-hidden rounded-2xl border border-[#C9A24B]/35 bg-gradient-to-b from-[#fffdf8] to-[#f6efdd] shadow-sm transition-transform hover:-translate-y-0.5"
            >
              <div className="relative aspect-[4/5] overflow-hidden bg-[#fffdf8] p-2">
                {photo && (
                  // eslint-disable-next-line @next/next/no-img-element
                  <img
                    src={getDisplaySrc(photo, 400)}
                    alt={`${team} ${kitTypeName(product, locale)} ${product.season}`}
                    loading="lazy"
                    decoding="async"
                    className="h-full w-full object-contain"
                  />
                )}
                {badges?.[product.id] && (
                  <span className="absolute right-2 top-2 rounded bg-[#B45309] px-2 py-0.5 text-[10px] font-bold text-white">{badges[product.id]}</span>
                )}
                {age !== "men" && (
                  <span className="vintage-plaque absolute left-2 top-2 rounded px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wider">
                    {age === "kids" ? s.kids : s.women}
                  </span>
                )}
              </div>
              <div className="flex flex-1 flex-col gap-1 p-3">
                <span className="text-sm font-medium leading-snug text-[#1B3B2B]">{label}</span>
                {/* Con chapa de bajada el precio es el de ESA oferta: no se recalcula por país, se filtra (ShipFilter). */}
                {badges ? (
                  <span className="mt-auto text-xs text-[#675c44]">
                    {s.from} {formatOfferMoney(offer.price + offer.shipping, offer.currency, locale)} · {s.stores(stores)}
                  </span>
                ) : (
                  <HubPrice
                    locale={locale}
                    base={{ store: offer.store, total: offer.price + offer.shipping, currency: offer.currency, stores }}
                    offers={hubOffers(product.offers)}
                  />
                )}
              </div>
            </Link>
          </li>
        );
      })}
    </ul>
  );
}

export interface TeamLink {
  href: string;
  name: string;
  count: number;
  price?: string;
  /** Emoji de bandera (solo países, ver COUNTRY_FLAGS en teamMeta.ts). Ligas/equipos no llevan: no hay escudo con licencia en el repo. */
  flag?: string;
}

export function TeamLinks({ items, locale, countLabel }: { items: TeamLink[]; locale: HubLocale; countLabel?: (n: number) => string }) {
  const s = HUB[locale];
  return (
    <ul className="grid grid-cols-1 gap-2 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
      {items.map((t) => (
        <li key={t.href}>
          <Link
            href={t.href}
            className="flex items-center justify-between gap-3 rounded-xl border border-[#C9A24B]/35 bg-[#fffdf8] px-4 py-3 text-sm text-[#1B3B2B] transition-colors hover:border-[#C9A24B] hover:bg-[#f6efdd]"
          >
            <span className="font-medium">{t.name}</span>
            <span className="shrink-0 text-xs text-[#675c44]">
              {(countLabel ?? s.jerseysCount)(t.count)}
              {t.price ? ` · ${s.from} ${t.price}` : ""}
            </span>
          </Link>
        </li>
      ))}
    </ul>
  );
}

// Misma data que TeamLinks pero como tarjetas (usa .vintage-card, el
// mismo patrón de borde/sombra/hover-lift que el resto del sitio) en vez
// de filas de lista plana. Componente hermano a propósito: TeamLinks se
// reusa en otras hub pages y no debe tocarse acá.
export function LinkChips({ items, locale, countLabel }: { items: TeamLink[]; locale: HubLocale; countLabel?: (n: number) => string }) {
  const s = HUB[locale];
  return (
    <ul className="grid grid-cols-2 gap-2.5 sm:grid-cols-3 sm:gap-3 lg:grid-cols-4 xl:grid-cols-5">
      {items.map((t) => (
        <li key={t.href}>
          <Link href={t.href} className="vintage-card flex h-full flex-col justify-between gap-2 rounded-2xl px-4 py-3.5">
            <span className="font-vintage text-sm leading-snug text-[#1B3B2B]">
              {t.flag ? <span aria-hidden="true">{t.flag} </span> : null}
              {t.name}
            </span>
            <div className="vintage-divider" />
            <span className="text-xs text-[#675c44]">
              {(countLabel ?? s.jerseysCount)(t.count)}
              {t.price ? ` · ${s.from} ${t.price}` : ""}
            </span>
          </Link>
        </li>
      ))}
    </ul>
  );
}

export interface MatchLink {
  href: string;
  event: string;
  date: string; // "YYYY-MM-DD"
  price: string;
}

/** Próximos partidos con entradas (D4, 2026-12-11): fichas y hubs de
 *  equipo/liga. Filas con el mismo aspecto que TeamLinks; nada si no hay partidos. */
export function NextMatches({ title, items, all, locale }: { title: string; items: MatchLink[]; all?: { href: string; label: string }; locale: HubLocale }) {
  if (!items.length) return null;
  return (
    <Section title={title}>
      <ul className="grid grid-cols-1 gap-2 sm:grid-cols-2 lg:grid-cols-3">
        {items.map((m) => (
          <li key={m.href}>
            <Link
              href={m.href}
              className="flex items-center justify-between gap-3 rounded-xl border border-[#C9A24B]/35 bg-[#fffdf8] px-4 py-3 text-sm text-[#1B3B2B] transition-colors hover:border-[#C9A24B] hover:bg-[#f6efdd]"
            >
              <span className="font-medium">{m.event}</span>
              <span className="shrink-0 text-xs text-[#675c44]">
                {shortDate(m.date, locale)} · {HUB[locale].from} {m.price}
              </span>
            </Link>
          </li>
        ))}
      </ul>
      {all && (
        <p className="mt-3 text-sm">
          <Link className="font-medium text-[#1B3B2B] underline decoration-[#C9A24B] underline-offset-2" href={all.href}>
            {all.label} →
          </Link>
        </p>
      )}
    </Section>
  );
}

/** Preguntas y respuestas visibles (sin FAQPage: Google ya no lo muestra a
 *  sitios como este; lo que vale es el texto citable). */
export function QaList({ items }: { items: { q: string; a: string }[] }) {
  return (
    <dl className="space-y-4">
      {items.map((x) => (
        <div key={x.q}>
          <dt className="font-semibold text-[#1B3B2B]">{x.q}</dt>
          <dd className="mt-1 text-sm leading-relaxed text-[#3a3a36] sm:text-base">{x.a}</dd>
        </div>
      ))}
    </dl>
  );
}

export function JsonLd({ data }: { data: unknown }) {
  return (
    <script
      type="application/ld+json"
      // eslint-disable-next-line react/no-danger
      dangerouslySetInnerHTML={{ __html: JSON.stringify(data) }}
    />
  );
}
