"use client";

import { localizeGearModel } from "@/lib/gearText";
import { storeDisplayName } from "@/lib/retailerFamily";
import Image from "next/image";
import { useState } from "react";
import BackToCatalogLink from "@/components/BackToCatalogLink";
import { BootProduct, BootOffer } from "@/data/boots";
import { approxPriceLabel, formatOfferMoney, bootOfferTotalInEUR, shippingNotMeasured, shippingUnknown, localizeShipping } from "@/lib/offerMoney";
import { trackOfferClick } from "@/lib/analytics";
import { goHref } from "@/lib/go";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { useCountry } from "@/lib/country/CountryContext";
import { offerShipsTo } from "@/lib/productMeta";
import { rankOffers } from "@/lib/offerOrder";
import ApproxPrice from "@/components/ApproxPrice";
import { useFavorites } from "@/lib/favorites/FavoritesContext";
import { useCompare } from "@/lib/compare/CompareContext";
import { getDisplaySrc, upsizeBootDetailPhoto } from "@/lib/images";
import StickyBestOfferBar from "@/components/StickyBestOfferBar";
import PriceArchiveLine from "@/components/PriceArchiveLine";
import { savingsVsMedian } from "@/lib/offerStats";
import type { OfferPriceStats } from "@/lib/priceArchive";

import { retailerCountText } from "@/lib/retailerFamily";
import BestOfferBox, { proofLine } from "@/components/BestOfferBox";
import ReturnCapture from "@/components/ReturnCapture";
import { CONV } from "@/lib/convStrings";
import { useSearchFilter } from "@/lib/search/SearchFilterContext";
import { offersWithSize } from "@/lib/sizeScope";
import NoCommissionTag from "@/components/NoCommissionTag";

// Aviso cuando la ficha viene del catálogo con talla filtrada.
const SIZE_SCOPE: Record<string, { only: string; all: string; back: string }> = {
  es: { only: "Solo tiendas con talla {s}", all: "Ver todas las tiendas", back: "Solo talla {s}" },
  en: { only: "Only stores with size {s}", all: "Show all stores", back: "Only size {s}" },
  pt: { only: "Só lojas com tamanho {s}", all: "Ver todas as lojas", back: "Só tamanho {s}" },
  fr: { only: "Seulement les boutiques avec la pointure {s}", all: "Voir toutes les boutiques", back: "Pointure {s} seulement" },
  it: { only: "Solo negozi con la taglia {s}", all: "Vedi tutti i negozi", back: "Solo taglia {s}" },
};
export default function BootDetailClient({
  boot,
  archiveStats = {},
}: {
  boot: BootProduct;
  /** Mínimo/mediana del archivo durable de precios, por URL de oferta. */
  archiveStats?: Record<string, OfferPriceStats>;
}) {
  const { t, locale } = useLanguage();
  const { isFavorite, toggleFavorite } = useFavorites();
  const { isComparing, toggleCompare, maxReached } = useCompare();
  const { countryCode, country } = useCountry();
  const localOffers = boot.offers.map((o) => localizeShipping(o, countryCode));
  const favorite = isFavorite(boot.id);

  // Las que envían al país primero; dentro, precio total y, solo en empate
  // (±1 %), comisión (offerOrder.ts). Las que no envían van aparte, al final,
  // y nunca son "mejor precio": si ninguna envía, no hay mejor precio.
  const ships = (o: BootOffer) => offerShipsTo(o.store, countryCode);
  // Si se llegó desde el catálogo filtrando talla, "mejor precio" y la lista
  // salen solo de las tiendas que tienen esa talla (antes: filtro 40 y mejor
  // precio en una tienda que solo tenía la 36). Se puede ver el resto.
  const { bootSizeFilter } = useSearchFilter();
  const [showAllSizes, setShowAllSizes] = useState(false);
  const sized = offersWithSize(localOffers, bootSizeFilter);
  const sizeFilterApplies = bootSizeFilter.length > 0 && sized.length > 0;
  const offers = sizeFilterApplies && !showAllSizes ? sized : localOffers;
  const sortedOffers = rankOffers(offers, bootOfferTotalInEUR, ships, (o) => !shippingNotMeasured(o, countryCode));
  const shippable = sortedOffers.filter(ships);
  const elsewhere = sortedOffers.filter((o) => !ships(o));
  const cheapestOffer: BootOffer | undefined = shippable[0];
  const leadOffer = cheapestOffer ?? sortedOffers[0];
  const cheapestTotal = leadOffer.price + leadOffer.shipping;

  // Ahorro frente a la MEDIANA de las tiendas (no la más cara). ProSoccer
  // queda afuera: su envío internacional no figura en el feed y su "total"
  // sería menor al real (igual que cualquier tienda sin envío medido para el
  // país). Con menos de 3 tiendas distintas no se muestra.
  const medianSavings = savingsVsMedian(
    shippable
      .filter((o) => !shippingNotMeasured(o, countryCode))
      .map((o) => ({ store: o.store, total: bootOfferTotalInEUR(o) })),
  );

  // La foto grande arrancaba siempre en offers[0] (la primera tienda del
  // feed, orden arbitrario) mientras que BootCard.tsx en el catálogo usa
  // la oferta más barata -- reportado por el usuario: "la foto del
  // catálogo no corresponde con la foto cuando entrás". Ahora arranca en
  // la misma oferta que la tarjeta (la más barata), así entrar al
  // producto muestra la misma foto que ya se vio en el catálogo.
  //
  // Cuando dos tiendas listan "el mismo modelo" (los 71 originales,
  // cruzados por nombre entre FutbolEmotion y ForumSport) a veces tienen
  // fotos reales distintas -- no es un error de datos, son colorways
  // reales distintos que cada tienda fotografió (confirmado: la URL de
  // FutbolEmotion para este caso dice literalmente "solar-yellow-core-
  // black-lucid-red"). En vez de inventar una noción de "variante de
  // color" separada, se deja elegir la foto real de cada tienda tocando
  // su oferta -- mismo dato que ya se mostraba, solo se lo conecta a la
  // foto grande.
  const [selectedOffer, setSelectedOffer] = useState<BootOffer>(leadOffer);
  const hasDistinctPhotos = new Set(offers.map((o) => o.imageUrl)).size > 1;

  // Selector de talla real: algunas tiendas (ver el comentario largo de
  // sizePrices en boots.ts) cobran distinto según la talla dentro del
  // mismo colorway, cada una con su propio precio y a veces su propio
  // link real. Antes se resolvía mostrando "Desde X" -- esto deja
  // elegir la talla real y ver/linkear su precio exacto en vez de una
  // cifra que solo vale para la más barata.
  const [selectedSize, setSelectedSize] = useState<Record<string, string>>({});
  function cheapestSize(offer: BootOffer) {
    if (!offer.sizePrices || offer.sizePrices.length === 0) return undefined;
    return offer.sizePrices.reduce((a, b) => (a.price <= b.price ? a : b)).size;
  }
  function activeSizePrice(offer: BootOffer) {
    if (!offer.sizePrices || offer.sizePrices.length === 0) return null;
    const sel = selectedSize[offer.store] ?? cheapestSize(offer);
    return offer.sizePrices.find((sp) => sp.size === sel) ?? offer.sizePrices[0];
  }

  function renderRow(offer: BootOffer, i: number) {
    const ships = shippable.includes(offer);
    const isSelected = offer.imageUrl === selectedOffer.imageUrl;
    const sp = activeSizePrice(offer);
    const rowUrl = sp ? sp.url : offer.url;
    const rowPrice = sp ? sp.price : offer.price;
    return (
      // div, no button: ya trae adentro un <a> real (ver oferta) y un
      // <button> real (comparar) -- anidar cualquiera de los dos
      // dentro de un <button> es HTML inválido. El click en la fila
      // (fuera de esos dos controles, que llevan stopPropagation)
      // elige la foto de esta oferta como foto grande.
      <div
        key={offer.url}
        onClick={() => setSelectedOffer(offer)}
        className={`glass-panel relative flex w-full items-center justify-between gap-3 rounded-xl border p-4 text-left transition-colors ${
          hasDistinctPhotos ? "cursor-pointer" : ""
        } ${ships ? "" : "pointer-events-none opacity-40"} ${
          hasDistinctPhotos && isSelected
            ? "border-[#1B3B2B] ring-1 ring-[#1B3B2B]"
            : "border-[#C9A24B]/25"
        }`}
      >
        <div className="flex items-center gap-3">
          {hasDistinctPhotos && (
            <span className="relative h-12 w-12 shrink-0 overflow-hidden rounded-lg border border-[#C9A24B]/30 bg-white">
              <Image src={offer.imageUrl} alt={offer.store} fill unoptimized className="object-contain p-1" />
            </span>
          )}
          <div>
            <div className="flex flex-wrap items-center gap-2">
              <p className="text-sm font-medium text-[#1a1a1a]">
                {storeDisplayName(offer.store)}
                {offer === cheapestOffer && (
                  <span className="ml-2 rounded-full bg-[#1B3B2B] px-2 py-0.5 text-[10px] font-semibold uppercase text-[#F3E9C9]">
                    {t.botas.bestPrice}
                  </span>
                )}
              </p>
              <NoCommissionTag store={offer.store} />
              <button
                type="button"
                onClick={(e) => {
                  e.stopPropagation();
                  toggleCompare(boot.id, offer.store);
                }}
                disabled={!isComparing(boot.id, offer.store) && maxReached}
                title={!isComparing(boot.id, offer.store) && maxReached ? t.compare.maxReached : undefined}
                className={`flex items-center gap-1 rounded-full border px-2 py-0.5 text-[11px] font-medium transition-colors disabled:cursor-not-allowed disabled:opacity-40 ${
                  isComparing(boot.id, offer.store)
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
                {isComparing(boot.id, offer.store) ? t.compare.remove : t.compare.add}
              </button>
            </div>
            {offer.sizes.length > 0 && (
              <p className="text-xs text-[#675c44]">
                {t.botas.sizesEU}: {offer.sizes[0]}–{offer.sizes[offer.sizes.length - 1]}
              </p>
            )}
            {offer.sizePrices && (
              <div className="mt-1 flex flex-wrap gap-1" onClick={(e) => e.stopPropagation()}>
                {offer.sizePrices.map((sizeOpt) => {
                  const isSizeSelected = (selectedSize[offer.store] ?? cheapestSize(offer)) === sizeOpt.size;
                  return (
                    <button
                      key={sizeOpt.size}
                      type="button"
                      onClick={() =>
                        setSelectedSize((prev) => ({ ...prev, [offer.store]: sizeOpt.size }))
                      }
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
              {!sp && offer.priceMax ? `${t.botas.from} ` : ""}
              {formatOfferMoney(rowPrice, offer.currency, locale)}{" "}
              <ApproxPrice amount={rowPrice} currency={offer.currency} />
              {shippingUnknown(offer, countryCode)
                ? // Sin dato de envío de esta tienda para este país (ver
                  // SHIPPING_KNOWN_FOR en offerMoney.ts): decir "envío
                  // gratis" acá sería un dato falso, no una aproximación.
                  ` · ${t.botas.shippingCalculatedAtStore}`
                : offer.shipping > 0
                  ? ` + ${formatOfferMoney(offer.shipping, offer.currency, locale)} ${t.botas.shippingCost}`
                  : ` · ${t.botas.freeShipping}`}
            </p>
          </div>
        </div>
        <a
          href={goHref({ kind: "b", productId: boot.id, url: rowUrl, locale, origin: "ficha", position: i + 1, isBest: offer === cheapestOffer })}
          target="_blank"
          rel="noopener noreferrer nofollow sponsored"
          onClick={(e) => {
            e.stopPropagation();
            trackOfferClick({ productId: boot.id, position: i + 1, isBest: offer === cheapestOffer, store: offer.store, url: rowUrl, price: rowPrice, currency: offer.currency });
          }}
          className="vintage-plaque shrink-0 rounded-xl px-4 py-2 text-sm font-semibold"
        >
          {t.botas.viewOffer}
        </a>
        {!ships && (
          <span className="shadow-vintage-sm pointer-events-none absolute right-3 top-3 z-10 rounded border border-[#675c44]/60 bg-[#fffdf8] px-2 py-0.5 text-[10px] font-bold uppercase tracking-widest text-[#675c44]">
            {t.detail.notAvailableInCountry.replace("{country}", country.name[locale])}
          </span>
        )}
      </div>
    );
  }

  // CTA principal (caja y barra fija): la mejor oferta, en la talla elegida
  // si la tienda cobra distinto por talla.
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
          proof: proofLine(retailerCountText(shippable, t.product), archiveStats[cheapestOffer.url], cheapestOffer.price, CONV[locale].lowestInDays),
          href: goHref({ kind: "b", productId: boot.id, url, locale, origin: "ficha", position: 1, isBest: true }),
          track: () =>
            trackOfferClick({ productId: boot.id, position: 1, isBest: true, store: cheapestOffer.store, url, price, currency: cheapestOffer.currency }),
        };
      })()
    : null;

  return (
    <div className="mx-auto w-full max-w-6xl px-3 pt-8 pb-28 sm:px-6 sm:pb-8">
      <BackToCatalogLink fallbackHref="/botas" />
      <div className="grid grid-cols-1 gap-8 sm:grid-cols-[3fr_2fr]">
        <div>
          <div className="relative aspect-square w-full overflow-hidden rounded-2xl bg-white">
            <Image
              key={selectedOffer.imageUrl}
              src={getDisplaySrc(upsizeBootDetailPhoto(selectedOffer.imageUrl), 1200)}
              alt={boot.model}
              fill
              unoptimized
              className="object-contain p-6"
            />
            <button
              onClick={() => toggleFavorite(boot.id)}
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
          {/* Señal de confianza real junto a la foto (antes espacio vacío)
              -- cantidad real de tiendas para este modelo, sin inventar
              nada más (no hay guía de autenticidad propia para botas ni
              fecha de último refresh cargada acá, a diferencia de
              camisetas -- ver JerseyDetailClient.tsx). */}
          <div className="vintage-card mt-3 flex items-center gap-1.5 rounded-2xl p-4 text-sm font-medium text-[#1B3B2B]">
            {retailerCountText(sortedOffers, t.product)}
          </div>
        </div>
        <div>
          <span className="text-xs uppercase tracking-wide text-[#B8933F]">
            {boot.brand} · {boot.groundType}
          </span>
          <h1 className="font-vintage mt-1 text-2xl text-[#1B3B2B]">{locale === "es" ? boot.model : localizeGearModel(boot.model, boot.brand, locale)}</h1>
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
              {(showAllSizes ? "" : SIZE_SCOPE[locale].only.replace("{s}", bootSizeFilter.join(", ")) + " · ")}
              <button type="button" className="font-semibold underline" onClick={() => setShowAllSizes((v) => !v)}>
                {showAllSizes ? SIZE_SCOPE[locale].back.replace("{s}", bootSizeFilter.join(", ")) : SIZE_SCOPE[locale].all}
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
          <ReturnCapture productId={boot.id} />
        </div>
      </div>

      {/* Barra fija en celular: un toque a la mejor tienda, con tienda y
          total a la vista. En botas la lista de ofertas queda debajo de una
          foto cuadrada de pantalla completa, así que sin esto había que
          scrollear para encontrar dónde comprar. */}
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
