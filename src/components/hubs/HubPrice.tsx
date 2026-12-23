"use client";

import { useEffect, useState } from "react";
import type { CountryCode } from "@/data/countries";
import ApproxPrice from "@/components/ApproxPrice";
import { useCountry } from "@/lib/country/CountryContext";
import { CONV } from "@/lib/convStrings";
import { HUB } from "@/lib/hubStrings";
import type { HubLocale } from "@/data/teamMeta";
import { translations } from "@/lib/i18n/translations";
import { formatOfferMoney, localizeShipping, offerTotalInEUR, shippingNotMeasured, shippingUnknown, type OfferCurrencyCode } from "@/lib/offerMoney";
import { rankOffers } from "@/lib/offerOrder";
import { isReplica } from "@/lib/officialStores";
import { offerShipsTo } from "@/lib/productMeta";
import { countDistinctRetailers } from "@/lib/retailerFamily";

/** Tienda, precio, envío, moneda: lo mínimo para elegir la mejor en el navegador. */
export type HubOffer = [store: string, price: number, shipping: number, currency: OfferCurrencyCode];

// "Desde X · N tiendas" de las tarjetas de equipo/liga/temporada. El HTML del
// servidor lleva la mejor de Europa (es lo que indexa Google); con otro país
// elegido se recalcula acá. Sin esto, desde Argentina la página de Boca decía
// "Desde 74,99 GBP" o "89.990 CLP" de tiendas que no envían (2026-12-23).
export default function HubPrice({ locale, offers, base }: { locale: HubLocale; offers: HubOffer[]; base: { store: string; total: number; currency: OfferCurrencyCode; stores: number } }) {
  const { countryCode, country } = useCountry();
  const [mounted, setMounted] = useState(false);
  // eslint-disable-next-line react-hooks/set-state-in-effect
  useEffect(() => setMounted(true), []);
  const s = HUB[locale];
  let shown: typeof base | null = base;
  if (mounted && countryCode !== "ES") shown = pick(offers, countryCode);
  if (!shown) return <span className="mt-auto text-xs text-[#675c44]">{CONV[locale].cardNoShip.replace("{country}", country.name[locale])}</span>;
  return (
    <span className="mt-auto text-xs text-[#675c44]">
      {s.from} {formatOfferMoney(shown.total, shown.currency, locale)} <ApproxPrice amount={shown.total} currency={shown.currency} className="whitespace-nowrap text-[11px]" /> · {s.stores(shown.stores)}
      {isReplica(shown.store) && <span className="block text-[10px] font-semibold uppercase tracking-wide text-[#B45309]">{translations[locale].detail.replicaBadge}</span>}
    </span>
  );
}

function pick(offers: HubOffer[], country: CountryCode) {
  const ships = offers
    .filter(([store]) => offerShipsTo(store, country))
    .map(([store, price, shipping, currency]) => localizeShipping({ store, price, shipping, currency }, country));
  const best = rankOffers(ships, offerTotalInEUR, undefined, (o) => !shippingNotMeasured(o, country))[0];
  if (!best) return null;
  const total = best.price + (shippingUnknown(best, country) ? 0 : best.shipping);
  return { store: best.store, total, currency: best.currency, stores: countDistinctRetailers(ships) };
}
