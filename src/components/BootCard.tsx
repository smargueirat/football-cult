"use client";

import type { BootProduct } from "@/data/boots";
import { formatOfferMoney, bootOfferTotalInEUR, previousOfferTotal, shippingNotMeasured, localizeShipping } from "@/lib/offerMoney";
import { rankOffers } from "@/lib/offerOrder";
import { isPriceDropped, shownDropPercent } from "@/lib/priceDrops";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { useCountry } from "@/lib/country/CountryContext";
import { offersForCountry } from "@/lib/productMeta";
import { isKidsBoot } from "@/lib/bootLines";
import { retailerCountText } from "@/lib/retailerFamily";
import { shownModel } from "@/lib/gearText";
import CatalogCard, { CardBadge } from "./CatalogCard";
import BootSkeleton from "./BootSkeleton";

// Tarjeta de bota: solo los datos; el dibujo es CatalogCard (la misma de
// camisetas, pedido del usuario: "que se vean iguales"). colorLabel/colorHex
// llegan de quien ya resolvió el color (SearchExplorer): el mapa pesa ~600 KB.
export default function BootCard({
  boot,
  priority = false,
  colorLabel,
  colorHex,
}: {
  boot: BootProduct;
  priority?: boolean;
  colorLabel?: string;
  colorHex?: string;
}) {
  const { t, locale } = useLanguage();
  const { countryCode } = useCountry();
  const name = shownModel(boot, true, locale);
  // En EUR (Pro Soccer cobra en USD); un envío sin dato no cuenta como 0 €.
  const offers = offersForCountry(boot.offers, countryCode);
  const cheapest = rankOffers(offers.map((o) => localizeShipping(o, countryCode)), bootOfferTotalInEUR, undefined, (o) =>
    !shippingNotMeasured(o, countryCode),
  )[0];
  const total = cheapest.price + cheapest.shipping;
  const dropped = isPriceDropped(cheapest);
  const notMeasured = shippingNotMeasured(cheapest, countryCode);
  const sizes = [...new Set(offers.flatMap((o) => o.sizes))].sort((a, b) => parseFloat(a) - parseFloat(b));
  const sizeRange = sizes.length ? (sizes.length === 1 ? sizes[0] : `${sizes[0]}–${sizes[sizes.length - 1]}`) : "";

  return (
    <CatalogCard
      href={`/botas/${boot.id}`}
      photo={cheapest.imageUrl}
      alt={name}
      skeleton={<BootSkeleton className="absolute inset-0 h-full w-full" />}
      priority={priority}
      badges={
        <>
          <CardBadge>{boot.brand}</CardBadge>
          {/* adidas ES titula igual la de niño y la de adulto. */}
          {isKidsBoot(boot) && <CardBadge>{t.search.ageGroupKids}</CardBadge>}
          {dropped && <CardBadge tone="drop">{t.priceDrop.badge.replace("{n}", String(shownDropPercent(previousOfferTotal(cheapest, total), total)))}</CardBadge>}
        </>
      }
      price={{
        total: formatOfferMoney(total, cheapest.currency, locale),
        before: dropped ? formatOfferMoney(previousOfferTotal(cheapest, total), cheapest.currency, locale) : undefined,
        from: !!cheapest.priceMax,
        amount: total,
        currency: cheapest.currency,
        shippingNote: notMeasured ? t.product.shippingNotIncluded : cheapest.shipping > 0 ? t.product.shippingIncluded : undefined,
      }}
      favoriteId={boot.id}
      compareStore={cheapest.store}
      title={name}
      info={
        <p className="text-[10px] text-[#675c44] sm:text-xs">
          {retailerCountText(offers, t.product)}
          {sizeRange && ` · ${t.product.sizesRange.replace("{range}", sizeRange)}`}
          {colorLabel && (
            <>
              {" · "}
              <span className="mr-0.5 inline-block h-2 w-2 rounded-full border border-black/20 align-middle" style={{ backgroundColor: colorHex }} />
              {colorLabel}
            </>
          )}
        </p>
      }
      go={{ kind: "b", offer: cheapest, total }}
    />
  );
}
