"use client";

import { formatOfferMoney, offerTotalInEUR, shippingNotMeasured, localizeShipping, type OfferCurrencyCode } from "@/lib/offerMoney";
import { rankOffers } from "@/lib/offerOrder";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { localizeGearModel } from "@/lib/gearText";
import { useCountry } from "@/lib/country/CountryContext";
import { offersForCountry } from "@/lib/productMeta";
import { retailerCountText } from "@/lib/retailerFamily";
import { sortedSizes } from "@/lib/sizeScope";
import CatalogCard, { CardBadge } from "./CatalogCard";

// Tarjeta de guantes, pelotas, ropa y entrenamiento: solo los datos; el
// dibujo es CatalogCard, la misma de camisetas y botas.
interface GearOffer {
  store: string;
  /** Listados: en vez de url llega h (hash de /go/) e item.img (src/lib/gearList.ts). */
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
  offers: GearOffer[];
}

const GEAR_GO = { guantes: "g", pelotas: "p", ropa: "a", entrenamiento: "e" } as const;

export default function GearCard({
  item,
  basePath,
  priority = false,
}: {
  item: GearProductLike;
  basePath: "guantes" | "pelotas" | "ropa" | "entrenamiento";
  priority?: boolean;
}) {
  const { t, locale } = useLanguage();
  const { countryCode } = useCountry();
  // Un envío sin dato para este país no cuenta como 0 € (offerOrder.ts).
  const offers = offersForCountry(item.offers, countryCode);
  const cheapest = rankOffers(offers.map((o) => localizeShipping(o, countryCode)), offerTotalInEUR, undefined, (o) =>
    !shippingNotMeasured(o, countryCode),
  )[0];
  const total = cheapest.price + cheapest.shipping;
  const notMeasured = shippingNotMeasured(cheapest, countryCode);
  const sizes = sortedSizes(offers.flatMap((o) => o.sizes));
  const sizeRange = sizes.length ? (sizes.length === 1 ? sizes[0] : `${sizes[0]}–${sizes[sizes.length - 1]}`) : "";
  const name = localizeGearModel(item.model, item.brand, locale);

  return (
    <CatalogCard
      href={`/${basePath}/${item.id}`}
      photo={cheapest.imageUrl ?? item.img}
      alt={name}
      priority={priority}
      badges={<CardBadge>{item.brand}</CardBadge>}
      price={{
        total: formatOfferMoney(total, cheapest.currency, locale),
        from: !!cheapest.priceMax,
        amount: total,
        currency: cheapest.currency,
        shippingNote: notMeasured ? t.product.shippingNotIncluded : cheapest.shipping > 0 ? t.product.shippingIncluded : undefined,
      }}
      favoriteId={item.id}
      compareStore={cheapest.store}
      title={name}
      info={
        <p className="text-[10px] text-[#675c44] sm:text-xs">
          {retailerCountText(offers, t.product)}
          {sizeRange && ` · ${sizeRange}`}
        </p>
      }
      go={{ kind: GEAR_GO[basePath], offer: cheapest, total }}
    />
  );
}
