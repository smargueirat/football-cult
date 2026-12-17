"use client";

import { storeDisplayName } from "@/lib/retailerFamily";
import type { Offer } from "@/data/products";
import { formatOfferMoney, localizeShipping, shippingUnknown } from "@/lib/offerMoney";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { useLiveOfferCosts } from "@/lib/useLiveOfferCosts";
import { trackOfferClick } from "@/lib/analytics";
import { goHref } from "@/lib/go";
import NoCommissionTag from "@/components/NoCommissionTag";

export default function CompareOfferRow({
  offer: rawOffer,
  countryCode,
  isBest,
  productId,
}: {
  offer: Offer;
  countryCode: string;
  isBest: boolean;
  productId: string;
}) {
  const { t, locale } = useLanguage();
  const offer = localizeShipping(rawOffer, countryCode);
  const { shipping, importCharges, isLive } = useLiveOfferCosts(offer, countryCode);
  // eBay con envío 0 sin chequeo en vivo, o tienda sin dato para este país:
  // no es gratis, es desconocido.
  const noShipping = !isLive && shippingUnknown(offer, countryCode);
  const total = offer.price + shipping + importCharges;

  return (
    <a
      href={goHref({ kind: "j", productId, url: offer.url, locale, origin: "comparar", isBest })}
      target="_blank"
      onClick={() =>
        trackOfferClick({ productId, isBest, store: offer.store, url: offer.url, price: total, currency: offer.currency })
      }
      rel="noopener noreferrer nofollow sponsored"
      className={`flex flex-col gap-1.5 rounded-xl border p-3 transition-colors ${
        isBest
          ? "border-[#1B3B2B]/40 bg-[#1B3B2B]/[0.06]"
          : "border-[#C9A24B]/20 bg-[#FFFDF8] hover:border-[#C9A24B]/50"
      }`}
    >
      <div className="flex items-center justify-between gap-2">
        <span className="flex flex-wrap items-center gap-2">
          <span className="text-sm font-semibold text-[#1a1a1a]">{storeDisplayName(offer.store)}</span>
          <NoCommissionTag store={offer.store} />
        </span>
        {isBest && (
          <span className="rounded-full bg-[#1B3B2B] px-2 py-0.5 text-[10px] font-semibold text-[#F3E9C9]">
            {t.product.bestPrice}
          </span>
        )}
      </div>
      <div className="flex justify-between text-xs">
        <span className="text-[#675c44]">{t.compare.price}</span>
        <span className="font-medium text-[#1a1a1a]">
          {formatOfferMoney(offer.price, offer.currency, locale)}
        </span>
      </div>
      {/* Solo con dato: eBay en vivo los calcula; del resto no sabemos (FansJerseyHub envía desde fuera de la UE). */}
      {isLive && (
        <div className="flex justify-between text-xs">
          <span className="text-[#675c44]">{t.compare.taxes}</span>
          <span className="font-medium text-[#1a1a1a]">
            {importCharges > 0 ? formatOfferMoney(importCharges, offer.currency, locale) : t.compare.taxesIncluded}
          </span>
        </div>
      )}
      <div className="flex justify-between text-xs">
        <span className="text-[#675c44]">{t.compare.shippingCost}</span>
        <span className="font-medium text-[#1a1a1a]">
          {noShipping
            ? t.compare.shippingToCheck
            : shipping > 0
              ? formatOfferMoney(shipping, offer.currency, locale)
              : t.compare.freeShipping}
        </span>
      </div>
      <div className="mt-0.5 flex justify-between border-t border-[#C9A24B]/15 pt-1.5 text-sm">
        <span className="font-medium text-[#675c44]">{noShipping ? t.detail.from : t.compare.total}</span>
        <span className="font-semibold text-[#B45309]">
          {formatOfferMoney(total, offer.currency, locale)}
        </span>
      </div>
    </a>
  );
}
