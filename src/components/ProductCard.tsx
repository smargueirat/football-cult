"use client";

import { useMemo, useRef } from "react";
import type { Product } from "@/data/products";
import {
  availableSizesForCountry,
  displayTitleForCountry,
  getAgeGroup,
  isPriceDropped,
  isVintageRetro,
  kitTypeName,
  offerShipsTo,
  teamNames,
} from "@/lib/productMeta";
import { formatOfferMoney, offerTotalInEUR, previousOfferTotal } from "@/lib/offerMoney";
import { isComparableStore, mainPhoto } from "@/lib/officialStores";
import { offerVersion, variantKey, versionApplies } from "@/lib/jerseyVersion";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { useCountry } from "@/lib/country/CountryContext";
import { useBestOfferForCountry } from "@/lib/useBestOfferForCountry";
import { useInView } from "@/lib/useInView";
import { bestPerRetailer, countDistinctRetailers, retailerCountText } from "@/lib/retailerFamily";
import { shownDropPercent } from "@/lib/priceDrops";
import CatalogCard, { CardBadge } from "./CatalogCard";
import JerseyIcon from "./JerseyIcon";
import JerseySkeleton from "./JerseySkeleton";

// Tarjeta de camiseta: solo los datos; el dibujo es CatalogCard. Hasta el
// 2026-12-18 había dos (ProductCard y la "experimental" ProductCard3D, que era
// la de los listados) con el mismo marcado copiado.
export default function ProductCard({ product, priority = false }: { product: Product; priority?: boolean }) {
  const { locale, t } = useLanguage();
  const { countryCode } = useCountry();
  // useInView: sin esto las tarjetas fuera de pantalla piden a eBay el envío
  // real apenas montan (ver useBestOfferForCountry.ts).
  const cardRef = useRef<HTMLAnchorElement>(null);
  const inView = useInView(cardRef);
  const { offer: best, total, shippingUnknown: noShipping } = useBestOfferForCountry(product, countryCode, inView);
  const liveOffers = product.offers.filter((o) => o.inStock && offerShipsTo(o.store, countryCode));
  // Ahorro: entre la más barata y la más cara de la MISMA variante (versión y
  // manga), solo minoristas oficiales, una cifra por tienda -- el mismo
  // filtro que la ficha. Sin 2 tiendas comparables no se promete nada.
  const saving = useMemo(() => {
    const usable = liveOffers.filter((o) => isComparableStore(o.store));
    const groups = new Map<string, typeof usable>();
    for (const o of usable) {
      const k = variantKey(o, isVintageRetro(product));
      groups.set(k, [...(groups.get(k) ?? []), o]);
    }
    const main = [...groups.values()].sort((a, b) => countDistinctRetailers(b) - countDistinctRetailers(a))[0];
    if (!main || countDistinctRetailers(main) < 2) return null;
    const totals = bestPerRetailer(main, (a, b) => offerTotalInEUR(a) < offerTotalInEUR(b))
      .map((o) => offerTotalInEUR(o))
      .sort((a, b) => a - b);
    const lo = totals[0];
    const hi = totals[totals.length - 1];
    if (hi <= 0 || hi - lo < 1) return null;
    return { stores: countDistinctRetailers(main), pct: Math.round(((hi - lo) / hi) * 100) };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [product, countryCode]);
  const sizes = availableSizesForCountry(product, countryCode);
  const sizeRange = sizes.length ? (sizes.length === 1 ? sizes[0] : `${sizes[0]}–${sizes[sizes.length - 1]}`) : "";
  const ageGroup = getAgeGroup(product);
  const name = displayTitleForCountry(product, countryCode, locale) ?? `${teamNames[product.teamKey][locale]} ${kitTypeName(product, locale)}`;
  const dropped = best && isPriceDropped(best);

  return (
    <CatalogCard
      linkRef={cardRef}
      href={`/camiseta/${product.id}`}
      photo={mainPhoto(best, product.offers)}
      alt={name}
      background={`linear-gradient(135deg, #fffdf8, ${product.colorHex}33, ${product.colorHexSecondary}22)`}
      skeleton={<JerseySkeleton className="absolute inset-0 h-full w-full" />}
      placeholder={
        <JerseyIcon className="h-2/3 w-2/3 drop-shadow-sm" primary={product.colorHex} secondary={product.colorHexSecondary} pattern={product.jerseyPattern} />
      }
      priority={priority}
      badges={
        <>
          <CardBadge>{product.season}</CardBadge>
          {ageGroup === "kids" && <CardBadge tone="kids">{t.search.ageGroupKids}</CardBadge>}
          {ageGroup === "women" && <CardBadge tone="women">{t.search.ageGroupWomen}</CardBadge>}
          {/* El precio de la tarjeta es de la versión jugador: que se sepa. */}
          {best && versionApplies(product) && offerVersion(best) === "player" && <CardBadge tone="player">{t.detail.versionPlayer}</CardBadge>}
          {dropped && <CardBadge tone="drop">{t.priceDrop.badge.replace("{n}", String(shownDropPercent(previousOfferTotal(best, total), total)))}</CardBadge>}
        </>
      }
      price={
        best && {
          total: formatOfferMoney(total, best.currency, locale),
          before: dropped ? formatOfferMoney(previousOfferTotal(best, total), best.currency, locale) : undefined,
          amount: total,
          currency: best.currency,
          shippingNote: noShipping ? t.product.shippingNotIncluded : total > best.price ? t.product.shippingIncluded : undefined,
        }
      }
      favoriteId={product.id}
      compareStore={best?.store}
      title={name}
      info={
        best ? (
          <>
            {saving && (
              <div className="mt-1 flex flex-wrap items-center gap-1.5">
                <span className="font-card-title rounded-full border border-[#1B3B2B]/30 bg-[#1B3B2B]/10 px-2 py-0.5 text-[10px] tracking-wide text-[#1B3B2B] sm:text-[11px]">
                  {t.product.cardCompare.replace("{n}", String(saving.stores))}
                </span>
                {saving.pct >= 5 && (
                  <span className="font-card-title rounded-full bg-[#1B3B2B] px-2 py-0.5 text-[10px] tracking-wide text-[#F3E9C9] sm:text-[11px]">
                    {t.product.cardSaving.replace("{pct}", String(saving.pct))}
                  </span>
                )}
              </div>
            )}
            <p className="mt-1 text-[10px] text-[#675c44] sm:text-xs">
              {[!saving && retailerCountText(liveOffers, t.product), sizeRange && t.product.sizesRange.replace("{range}", sizeRange)].filter(Boolean).join(" · ")}
            </p>
          </>
        ) : (
          <p className="text-[10px] text-[#675c44] sm:text-xs">{t.countryPanel.notAvailable}</p>
        )
      }
      go={best && { kind: "j", offer: best, total }}
    />
  );
}
