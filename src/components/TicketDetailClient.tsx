"use client";

import Image from "next/image";
import BackToCatalogLink from "./BackToCatalogLink";
import type { TicketProduct, TicketOffer } from "@/data/tickets";
import { formatOfferMoney, ticketOfferTotalInEUR, ticketStoreLabel, ticketSellers, ticketHasRealComparison } from "@/lib/offerMoney";
import ApproxPrice from "@/components/ApproxPrice";
import { trackOfferClick } from "@/lib/analytics";
import { goHref } from "@/lib/go";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { useFavorites } from "@/lib/favorites/FavoritesContext";
import { getDisplaySrc } from "@/lib/images";
import { longDate } from "@/lib/ticketDate";

import { retailerCountText } from "@/lib/retailerFamily";
import OfferRow, { RowBadge, StoreAvatar } from "./OfferRow";
export default function TicketDetailClient({ ticket }: { ticket: TicketProduct }) {
  const { t, locale } = useLanguage();
  const { isFavorite, toggleFavorite } = useFavorites();
  const favorite = isFavorite(ticket.id);

  const sortedOffers = [...ticket.offers].sort(
    (a, b) => ticketOfferTotalInEUR(a) - ticketOfferTotalInEUR(b)
  );
  const cheapest = sortedOffers[0];
  // Comparar solo tiene sentido entre vendedores distintos (UK y US son la misma tienda).
  const compared = ticketHasRealComparison(ticket.offers);

  const dateLabel = longDate(ticket.date, locale);
  const timeLabel = ticket.time.slice(0, 5);

  return (
    <div className="mx-auto w-full max-w-6xl px-3 py-8 sm:px-6">
      <BackToCatalogLink fallbackHref="/tickets" />
      <div className="grid grid-cols-1 gap-8 sm:grid-cols-[3fr_2fr]">
        <div className="relative aspect-square w-full overflow-hidden rounded-2xl bg-white">
          <Image src={getDisplaySrc(ticket.imageUrl, 1200)} alt={ticket.event} fill unoptimized className="object-contain p-6" />
          <button
            onClick={() => toggleFavorite(ticket.id)}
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
        <div>
          <span className="text-xs uppercase tracking-wide text-[#B8933F]">{ticket.competition}</span>
          <h1 className="font-vintage mt-1 text-2xl text-[#1B3B2B]">{ticket.event}</h1>
          <p className="mt-2 text-sm text-[#675c44]">
            {dateLabel} · {timeLabel} · {ticket.venue}{ticket.city ? `, ${ticket.city}` : ""}
          </p>
          <p className="mt-2 text-sm text-[#675c44]">
            {compared ? `${t.botas.bestPrice}: ` : ""}
            {t.botas.from} {formatOfferMoney(cheapest.price, cheapest.currency, locale)}{" "}
            <ApproxPrice amount={cheapest.price} currency={cheapest.currency} className="text-xs" />
          </p>
          {compared ? (
            <p className="mt-1 text-xs text-[#675c44]">{retailerCountText(ticket.offers, t.product)}</p>
          ) : (
            <p className="mt-1 text-xs text-[#675c44]">
              {t.tickets.singleSourceDetail.replace("{store}", ticketSellers(ticket.offers)[0])}
              {ticket.offers.length > 1 ? ` ${t.tickets.sameShopNote}` : ""}
            </p>
          )}

          {/* Mismo corazón de arriba, favoritar ya suscribe a la alerta de
              precio por mail (ver FavoritesContext.tsx y check-prices). */}
          <button
            onClick={() => toggleFavorite(ticket.id)}
            className="mt-2 text-left text-sm text-[#8a6a1f] underline decoration-[#C9A24B] underline-offset-2 hover:text-[#1B3B2B]"
          >
            {favorite ? t.detail.priceAlertCtaOn : t.detail.priceAlertCtaOff}
          </button>

          <div className="mt-3 flex flex-col gap-3">
            {sortedOffers.map((offer: TicketOffer, i) => (
              <OfferRow
                key={offer.url}
                leading={<StoreAvatar store={ticketStoreLabel(offer.store)} />}
                store={ticketStoreLabel(offer.store)}
                compare={{ id: ticket.id, store: offer.store }}
                badges={compared && i === 0 && <RowBadge tone="best">{t.botas.bestPrice}</RowBadge>}
                totalLabel={t.botas.from}
                total={formatOfferMoney(offer.price, offer.currency, locale)}
                amount={offer.price}
                currency={offer.currency}
                highlight={compared && i === 0}
                href={goHref({ kind: "t", productId: ticket.id, url: offer.url, locale, origin: "ficha" })}
                onClick={() => trackOfferClick({ productId: ticket.id, store: offer.store, url: offer.url, price: offer.price, currency: offer.currency })}
                ctaLabel={t.botas.viewOffer}
              />
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
