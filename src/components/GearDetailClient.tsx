"use client";

import { storeDisplayName } from "@/lib/retailerFamily";
import Image from "next/image";
import { useState } from "react";
import BackToCatalogLink from "./BackToCatalogLink";
import { approxPriceLabel, formatOfferMoney, offerTotalInEUR, shippingNotMeasured, shippingUnknown, localizeShipping, type OfferCurrencyCode } from "@/lib/offerMoney";
import { trackOfferClick } from "@/lib/analytics";
import { goHref, type GoKind } from "@/lib/go";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { localizeGearModel } from "@/lib/gearText";
import { useCountry } from "@/lib/country/CountryContext";
import { offerShipsTo } from "@/lib/productMeta";
import { rankOffers } from "@/lib/offerOrder";
import { useFavorites } from "@/lib/favorites/FavoritesContext";
import { getDisplaySrc, upsizeBootDetailPhoto } from "@/lib/images";
import PriceArchiveLine from "./PriceArchiveLine";
import { savingsVsMedian } from "@/lib/offerStats";
import type { OfferPriceStats } from "@/lib/priceArchive";
import StickyBestOfferBar from "./StickyBestOfferBar";
import BestOfferBox, { proofLine } from "./BestOfferBox";
import ReturnCapture from "./ReturnCapture";
import { CONV } from "@/lib/convStrings";
import { retailerCountText } from "@/lib/retailerFamily";
import { useSearchFilter } from "@/lib/search/SearchFilterContext";
import { offersWithSize, SIZE_SCOPE, sortedSizes } from "@/lib/sizeScope";
import NoCommissionTag from "@/components/NoCommissionTag";
import OfferRow, { RowBadge, StoreAvatar } from "./OfferRow";

// Ficha de botas y de equipamiento (guantes, pelotas, ropa, entrenamiento):
// foto grande + ofertas + talla real por oferta. Hasta el 2026-12-18 las botas
// tenían su propia copia (BootDetailClient, ~90 % igual); unificadas en la
// convergencia de componentes de la auditoría. Lo que sigue siendo propio de
// botas va marcado con isBoot.
interface GearOffer {
  store: string;
  price: number;
  priceMax?: number;
  shipping: number;
  currency: OfferCurrencyCode;
  url: string;
  imageUrl: string;
  sizes: string[];
  sizePrices?: { size: string; price: number; url: string }[];
}
interface GearProductLike {
  id: string;
  brand: string;
  model: string;
  /** Solo botas: FG, AG, TF... */
  groundType?: string;
  offers: GearOffer[];
}

type Section = "botas" | "guantes" | "pelotas" | "ropa" | "entrenamiento";
const GEAR_KIND: Record<Section, GoKind> = {
  botas: "b",
  guantes: "g",
  pelotas: "p",
  ropa: "a",
  entrenamiento: "e",
};

export default function GearDetailClient({
  item,
  basePath,
  sizeLabel,
  archiveStats = {},
}: {
  item: GearProductLike;
  basePath: Section;
  sizeLabel: string;
  /** Mínimo/mediana del archivo durable de precios, por URL de oferta. */
  archiveStats?: Record<string, OfferPriceStats>;
}) {
  const { t, locale } = useLanguage();
  const { isFavorite, toggleFavorite } = useFavorites();
  const { countryCode, country } = useCountry();
  const localOffers = item.offers.map((o) => localizeShipping(o, countryCode));
  const favorite = isFavorite(item.id);

  // Las que envían al país primero; dentro, precio total y, solo en empate
  // (±1 %), comisión (offerOrder.ts). Las que no envían van aparte, al final,
  // y nunca son "mejor precio": si ninguna envía, no hay mejor precio.
  const ships = (o: GearOffer) => offerShipsTo(o.store, countryCode);
  // Con talla filtrada en el listado, "mejor precio" y la lista salen solo
  // de las tiendas que la tienen, a su precio de esa talla (sizeScope.ts).
  const isBoot = basePath === "botas";
  const { gearSize, bootSizeFilter } = useSearchFilter();
  // Botas filtran varias tallas a la vez; el equipamiento, una.
  const sizes = basePath === "botas" ? bootSizeFilter : gearSize[basePath] ? [gearSize[basePath]!] : [];
  const sizeFilter = sizes.join(", ");
  const [showAllSizes, setShowAllSizes] = useState(false);
  const sized = sizes.length ? offersWithSize(localOffers, sizes) : [];
  const sizeFilterApplies = sized.length > 0;
  const offers = sizeFilterApplies && !showAllSizes ? sized : localOffers;
  const sortedOffers = rankOffers(offers, offerTotalInEUR, ships, (o) => !shippingNotMeasured(o, countryCode));
  const shippable = sortedOffers.filter(ships);
  const elsewhere = sortedOffers.filter((o) => !ships(o));
  const cheapestOffer: GearOffer | undefined = shippable[0];
  const leadOffer = cheapestOffer ?? sortedOffers[0];

  // Ahorro frente a la MEDIANA de las tiendas (no la más cara). Las que no
  // tienen envío medido para el país quedan afuera (su total sería menor al
  // real). Con menos de 3 tiendas distintas no se muestra.
  const medianSavings = savingsVsMedian(
    shippable.filter((o) => !shippingNotMeasured(o, countryCode)).map((o) => ({ store: o.store, total: offerTotalInEUR(o) })),
  );
  // Botas en /es: el nombre real de la tienda (ya está en español).
  const name = isBoot && locale === "es" ? item.model : localizeGearModel(item.model, item.brand, locale);

  const [selectedOffer, setSelectedOffer] = useState<GearOffer>(leadOffer);
  const hasDistinctPhotos = new Set(offers.map((o) => o.imageUrl)).size > 1;

  const [selectedSize, setSelectedSize] = useState<Record<string, string>>({});
  function cheapestSize(offer: GearOffer) {
    if (!offer.sizePrices || offer.sizePrices.length === 0) return undefined;
    return offer.sizePrices.reduce((a, b) => (a.price <= b.price ? a : b)).size;
  }
  function activeSizePrice(offer: GearOffer) {
    if (!offer.sizePrices || offer.sizePrices.length === 0) return null;
    const sel = selectedSize[offer.store] ?? cheapestSize(offer);
    return offer.sizePrices.find((sp) => sp.size === sel) ?? offer.sizePrices[0];
  }

  function renderRow(offer: GearOffer, i: number) {
    const ships = shippable.includes(offer);
    const isSelected = offer.imageUrl === selectedOffer.imageUrl;
    const sp = activeSizePrice(offer);
    const rowUrl = sp ? sp.url : offer.url;
    const rowPrice = sp ? sp.price : offer.price;
    const total = rowPrice + offer.shipping;
    const isBest = offer === cheapestOffer;
    return (
      <OfferRow
        key={offer.url}
        leading={
          hasDistinctPhotos ? (
            <span className="relative h-12 w-12 shrink-0 overflow-hidden rounded-lg border border-[#C9A24B]/30 bg-white">
              <Image src={offer.imageUrl} alt={offer.store} fill unoptimized className="object-contain p-1" />
            </span>
          ) : (
            <StoreAvatar store={offer.store} />
          )
        }
        store={storeDisplayName(offer.store)}
        tags={<NoCommissionTag store={offer.store} />}
        compare={{ id: item.id, store: offer.store }}
        badges={isBest && <RowBadge tone="best">{t.detail.bestPriceBadge}</RowBadge>}
        details={
          <>
            {offer.sizes.length > 0 && (
              <p className="text-xs text-[#675c44]">
                {sizeLabel}: {((ss) => (ss.length === 1 ? ss[0] : `${ss[0]}–${ss[ss.length - 1]}`))(sortedSizes(offer.sizes))}
              </p>
            )}
            {/* Talla real con su precio (algunas tiendas cobran distinto por talla). */}
            {offer.sizePrices && (
              <div className="mt-1 flex flex-wrap gap-1" onClick={(e) => e.stopPropagation()}>
                {offer.sizePrices.map((sizeOpt) => {
                  const isSizeSelected = (selectedSize[offer.store] ?? cheapestSize(offer)) === sizeOpt.size;
                  return (
                    <button
                      key={sizeOpt.size}
                      type="button"
                      aria-pressed={isSizeSelected}
                      onClick={() => setSelectedSize((prev) => ({ ...prev, [offer.store]: sizeOpt.size }))}
                      className={`rounded border px-1.5 py-0.5 text-[10px] font-medium transition-colors ${
                        isSizeSelected
                          ? "border-[#1B3B2B] bg-[#1B3B2B] text-[#F3E9C9]"
                          : "border-[#C9A24B]/40 bg-white/60 text-[#675c44] hover:border-[#1B3B2B]/40"
                      }`}
                    >
                      {sizeOpt.size}
                    </button>
                  );
                })}
              </div>
            )}
            <p className="text-xs text-[#675c44]">
              {formatOfferMoney(rowPrice, offer.currency, locale)}
              {shippingUnknown(offer, countryCode)
                ? ` · ${t.botas.shippingCalculatedAtStore}`
                : offer.shipping > 0
                  ? ` + ${formatOfferMoney(offer.shipping, offer.currency, locale)} ${t.botas.shippingCost}`
                  : ` · ${t.botas.freeShipping}`}
            </p>
          </>
        }
        totalLabel={(!sp && offer.priceMax) || shippingUnknown(offer, countryCode) ? t.botas.from : t.detail.total}
        total={formatOfferMoney(total, offer.currency, locale)}
        amount={total}
        currency={offer.currency}
        highlight={isBest}
        href={goHref({ kind: GEAR_KIND[basePath], productId: item.id, url: rowUrl, locale, origin: "ficha", position: i + 1, isBest })}
        onClick={() =>
          trackOfferClick({ productId: item.id, position: i + 1, isBest, store: offer.store, url: rowUrl, price: rowPrice, currency: offer.currency })
        }
        ctaLabel={t.botas.viewOffer}
        dimmed={!ships}
        stamp={ships ? undefined : t.detail.notAvailableInCountry.replace("{country}", country.name[locale])}
        selected={hasDistinctPhotos && isSelected}
        onSelect={hasDistinctPhotos ? () => setSelectedOffer(offer) : undefined}
      />
    );
  }

  const bar = cheapestOffer
    ? (() => {
        const sp = activeSizePrice(cheapestOffer);
        const url = sp ? sp.url : cheapestOffer.url;
        const price = sp ? sp.price : cheapestOffer.price;
        const total = price + cheapestOffer.shipping;
        const from = (!sp && !!cheapestOffer.priceMax) || shippingUnknown(cheapestOffer, countryCode);
        return {
          label: from ? t.botas.from : CONV[locale].totalWithShipping,
          total: formatOfferMoney(total, cheapestOffer.currency, locale),
          approx: approxPriceLabel(total, cheapestOffer.currency, country.currency, locale),
          goLabel: CONV[locale].goStore.replace("{store}", storeDisplayName(cheapestOffer.store)),
          proof: proofLine(retailerCountText(shippable, t.product), archiveStats[cheapestOffer.url], price, CONV[locale].lowestInDays),
          href: goHref({ kind: GEAR_KIND[basePath], productId: item.id, url, locale, origin: "ficha", position: 1, isBest: true }),
          track: () =>
            trackOfferClick({ productId: item.id, position: 1, isBest: true, store: cheapestOffer.store, url, price, currency: cheapestOffer.currency }),
        };
      })()
    : null;

  return (
    <div className="mx-auto w-full max-w-6xl px-3 pt-8 pb-28 sm:px-6 sm:pb-8">
      <BackToCatalogLink fallbackHref={`/${basePath}`} />
      <div className="grid grid-cols-1 gap-8 sm:grid-cols-[3fr_2fr]">
        <div>
        <div className="relative aspect-square w-full overflow-hidden rounded-2xl bg-white">
          <Image
            key={selectedOffer.imageUrl}
            src={getDisplaySrc(upsizeBootDetailPhoto(selectedOffer.imageUrl), 1200)}
            alt={name}
            fill
            unoptimized
            className="object-contain p-6"
          />
          <button
            onClick={() => toggleFavorite(item.id)}
            aria-label={t.nav.favorites}
            className="shadow-vintage-sm absolute right-3 top-3 z-10 flex h-11 w-11 items-center justify-center rounded-full bg-white/80 text-[#B45309] backdrop-blur-md transition-transform hover:scale-110"
          >
            <svg
              className="h-4 w-4"
              viewBox="0 0 24 24"
              fill={favorite ? "currentColor" : "none"}
              stroke="currentColor"
              strokeWidth="2"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                d="M4.318 6.318a4.5 4.5 0 016.364 0L12 7.636l1.318-1.318a4.5 4.5 0 116.364 6.364L12 21l-7.682-8.318a4.5 4.5 0 010-6.364z"
              />
            </svg>
          </button>
        </div>
          {/* Señal de confianza real junto a la foto: cuántas tiendas distintas. */}
          {shippable.length > 0 && (
            <div className="vintage-card mt-3 flex items-center gap-1.5 rounded-2xl p-4 text-sm font-medium text-[#1B3B2B]">
              {retailerCountText(shippable, t.product)}
            </div>
          )}
        </div>
        <div>
          <span className="text-xs uppercase tracking-wide text-[#B8933F]">
            {item.brand}
            {item.groundType ? ` · ${item.groundType}` : ""}
          </span>
          <h1 className="font-vintage mt-1 text-2xl text-[#1B3B2B]">{name}</h1>
          {bar && cheapestOffer ? (
            <BestOfferBox
              className="mt-3 flex items-center"
              label={bar.label}
              total={bar.total}
              approx={bar.approx}
              store={storeDisplayName(cheapestOffer.store)}
              proof={bar.proof}
              goLabel={bar.goLabel}
              href={bar.href}
              onClick={bar.track}
            />
          ) : (
            <p className="mt-2 text-sm text-[#675c44]">{t.countryPanel.notAvailable}</p>
          )}

          {medianSavings && medianSavings.abs >= 1 && (
            <p className="mt-2 inline-flex rounded-lg bg-[#1B3B2B]/10 px-3 py-1.5 text-sm font-medium text-[#1B3B2B]">
              {t.detail.savingsVsMedian
                .replace("{n}", String(medianSavings.stores))
                .replace("{amount}", formatOfferMoney(medianSavings.abs, "EUR", locale))
                .replace("{pct}", String(medianSavings.pct))}
            </p>
          )}
          <PriceArchiveLine stats={cheapestOffer ? (archiveStats[cheapestOffer.url] ?? null) : null} />

          {hasDistinctPhotos && (
            <p className="mt-4 text-xs text-[#675c44]">{t.botas.differentPhotosNote}</p>
          )}

          {sizeFilterApplies && (
            <p className="mt-4 text-xs text-[#675c44]">
              {(showAllSizes ? "" : SIZE_SCOPE[locale].only.replace("{s}", sizeFilter) + " · ")}
              <button type="button" className="font-semibold underline" onClick={() => setShowAllSizes((v) => !v)}>
                {showAllSizes ? SIZE_SCOPE[locale].back.replace("{s}", sizeFilter) : SIZE_SCOPE[locale].all}
              </button>
            </p>
          )}

          <div className="mt-3 flex flex-col gap-3">
            {shippable.map(renderRow)}
            {elsewhere.length > 0 && (
              <details className="rounded-xl border border-[#C9A24B]/25 bg-white/40 p-3">
                <summary className="cursor-pointer text-xs font-semibold uppercase tracking-wide text-[#675c44]">
                  {t.detail.notAvailableInCountry.replace("{country}", country.name[locale])} ({elsewhere.length})
                </summary>
                <div className="mt-3 flex flex-col gap-3">
                  {elsewhere.map((o, i) => renderRow(o, shippable.length + i))}
                </div>
              </details>
            )}
          </div>
          <ReturnCapture productId={item.id} />
        </div>
      </div>

      {/* Barra fija en celular: un toque a la mejor tienda (tienda + total),
          igual que en botas. */}
      {bar && cheapestOffer && (
        <StickyBestOfferBar
          hideFrom="sm"
          store={storeDisplayName(cheapestOffer.store)}
          total={bar.total}
          approx={bar.approx}
          fromLabel={bar.label}
          proof={bar.proof}
          goLabel={bar.goLabel}
          href={bar.href}
          onClick={bar.track}
        />
      )}
    </div>
  );
}
