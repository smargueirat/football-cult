"use client";

import type { TicketProduct } from "@/data/tickets";
import { formatOfferMoney, ticketOfferTotalInEUR } from "@/lib/offerMoney";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { shortDate } from "@/lib/newStrings";
import CatalogCard, { CardBadge } from "./CatalogCard";

// Tarjeta de entrada: la misma CatalogCard, con fecha y estadio en vez de
// tallas, y la más barata comparada en EUR entre monedas (ticketOfferTotalInEUR).
// Sin botón directo a la tienda: una entrada se elige en la ficha (sector, cantidad).
export default function TicketCard({ ticket, priority = false }: { ticket: TicketProduct; priority?: boolean }) {
  const { locale } = useLanguage();
  const cheapest = ticket.offers.reduce((a, b) => (ticketOfferTotalInEUR(a) <= ticketOfferTotalInEUR(b) ? a : b));
  return (
    <CatalogCard
      href={`/tickets/${ticket.id}`}
      photo={ticket.imageUrl}
      alt={ticket.event}
      priority={priority}
      badges={<CardBadge>{ticket.competition}</CardBadge>}
      price={{ total: formatOfferMoney(cheapest.price, cheapest.currency, locale), from: true, amount: cheapest.price, currency: cheapest.currency }}
      favoriteId={ticket.id}
      compareStore={cheapest.store}
      title={ticket.event}
      info={
        <p className="text-[10px] text-[#675c44] sm:text-xs">
          {shortDate(ticket.date, locale)} · {ticket.venue}
          {ticket.city ? `, ${ticket.city}` : ""}
        </p>
      }
    />
  );
}
