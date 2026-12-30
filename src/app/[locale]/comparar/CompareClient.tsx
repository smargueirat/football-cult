"use client";

import { shownModel } from "@/lib/gearText";
import Link from "@/lib/i18n/LocaleLink";
import type { Offer, Product } from "@/data/products";
import { displayTitleForCountry, kitTypeName, teamNames } from "@/lib/productMeta";
import { offerTotal } from "@/lib/offerMoney";
import { useItems } from "@/lib/useItems";
import type { BootOffer, BootProduct } from "@/data/boots";
import type { GloveOffer, GloveProduct } from "@/data/gloves";
import type { BallOffer, BallProduct } from "@/data/balls";
import type { TicketOffer, TicketProduct } from "@/data/tickets";
import type { ApparelOffer, ApparelProduct } from "@/data/apparel";
import { bootOfferTotalInEUR, offerTotalInEUR, ticketOfferTotalInEUR } from "@/lib/offerMoney";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { useCompare } from "@/lib/compare/CompareContext";
import { useCountry } from "@/lib/country/CountryContext";
import { getDisplaySrc } from "@/lib/images";
import { mainPhoto } from "@/lib/officialStores";
import JerseyIcon from "@/components/JerseyIcon";
import CompareOfferRow from "@/components/CompareOfferRow";
import CompareBootOfferRow from "@/components/CompareBootOfferRow";

type CompareCard =
  | {
      key: string;
      kind: "jersey";
      productId: string;
      store: string;
      product: Product;
      offer: Offer;
      isBest: boolean;
    }
  | {
      key: string;
      kind: "boot";
      productId: string;
      store: string;
      boot: BootProduct;
      offer: BootOffer;
      isBest: boolean;
    }
  | {
      key: string;
      kind: "glove";
      productId: string;
      store: string;
      glove: GloveProduct;
      offer: GloveOffer;
      isBest: boolean;
    }
  | {
      key: string;
      kind: "ball";
      productId: string;
      store: string;
      ball: BallProduct;
      offer: BallOffer;
      isBest: boolean;
    }
  | {
      key: string;
      kind: "ticket";
      productId: string;
      store: string;
      ticket: TicketProduct;
      offer: TicketOffer;
      isBest: boolean;
    }
  | {
      key: string;
      kind: "apparel";
      productId: string;
      store: string;
      apparel: ApparelProduct;
      offer: ApparelOffer;
      isBest: boolean;
    };

export default function CompareClient() {
  const { locale, t } = useLanguage();
  const { countryCode } = useCountry();
  const { compareList, toggleCompare, clearCompare } = useCompare();

  // Cada entrada de compareList es un vendedor puntual de un producto
  // puntual (camiseta o bota -- no "el producto en general") -- así se
  // puede comparar entre distintos proveedores del MISMO producto, no
  // solo entre productos distintos. Si dos o más entradas comparten
  // producto, marcamos la más barata de ese grupo como "mejor precio".
  const items = useItems(compareList.map((e) => e.productId));
  const cards: CompareCard[] = compareList
    .map((entry): CompareCard | null => {
      const item = items?.[entry.productId];
      if (!item) return null;
      const base = { key: `${entry.productId}-${entry.store}`, productId: entry.productId, store: entry.store, isBest: false };
      // La oferta de ESA tienda; si ya no está, la entrada no se muestra.
      switch (item.kind) {
        case "jersey": {
          const offer = item.product.offers.find((o) => o.store === entry.store);
          return offer ? { ...base, kind: "jersey", product: item.product, offer } : null;
        }
        case "boot": {
          const offer = item.boot.offers.find((o) => o.store === entry.store);
          return offer ? { ...base, kind: "boot", boot: item.boot, offer } : null;
        }
        case "glove": {
          const offer = item.glove.offers.find((o) => o.store === entry.store);
          return offer ? { ...base, kind: "glove", glove: item.glove, offer } : null;
        }
        case "ball": {
          const offer = item.ball.offers.find((o) => o.store === entry.store);
          return offer ? { ...base, kind: "ball", ball: item.ball, offer } : null;
        }
        case "ticket": {
          const offer = item.ticket.offers.find((o) => o.store === entry.store);
          return offer ? { ...base, kind: "ticket", ticket: item.ticket, offer } : null;
        }
        case "apparel": {
          const offer = item.apparel.offers.find((o) => o.store === entry.store);
          return offer ? { ...base, kind: "apparel", apparel: item.apparel, offer } : null;
        }
      }
    })
    .filter((c): c is CompareCard => c !== null);

  const byProduct = new Map<string, CompareCard[]>();
  for (const c of cards) {
    const list = byProduct.get(c.productId);
    if (list) list.push(c);
    else byProduct.set(c.productId, [c]);
  }
  for (const list of byProduct.values()) {
    if (list.length < 2) continue;
    const total = (c: CompareCard) =>
      c.kind === "jersey"
        ? offerTotal(c.offer)
        : c.kind === "boot"
          ? bootOfferTotalInEUR(c.offer)
          : c.kind === "ticket"
            ? ticketOfferTotalInEUR(c.offer)
            : offerTotalInEUR(c.offer);
    const cheapest = list.reduce((a, b) => (total(a) <= total(b) ? a : b));
    cheapest.isBest = true;
  }

  return (
    <div className="mx-auto w-full max-w-6xl flex-1 px-6 py-10">
      <div className="mb-6 flex items-center justify-between">
        <h1 className="font-card-title text-3xl text-[#1a1a1a] sm:text-4xl">
          {t.compare.pageTitle}
        </h1>
        {cards.length > 0 && (
          <button
            onClick={clearCompare}
            className="text-sm text-[#675c44] hover:text-[#1a1a1a]"
          >
            {t.compare.clearAll}
          </button>
        )}
      </div>

      {compareList.length > 0 && items === null ? null : cards.length === 0 ? (
        <div className="glass-panel flex flex-col items-center gap-4 rounded-3xl border border-[#C9A24B]/25 p-10 text-center">
          <p className="text-[#675c44]">{t.compare.empty}</p>
          <Link
            href="/"
            className="rounded-full bg-[#1F6F4C] px-5 py-2.5 text-sm font-medium text-white transition-colors hover:bg-[#18573c]"
          >
            {t.favoritesPage.browse}
          </Link>
        </div>
      ) : (
        <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-3">
          {cards.map((card) => {
            const { key, productId, store, isBest } = card;

            if (card.kind === "boot") {
              const { boot, offer } = card;
              const photo = offer.imageUrl;
              return (
                <div key={key} className="vintage-card flex flex-col overflow-hidden rounded-2xl">
                  <div
                    className="relative flex aspect-square items-center justify-center overflow-hidden p-8"
                    style={{ background: "linear-gradient(135deg, #fffdf8, #C9A24B22, #1B3B2B11)" }}
                  >
                    <img
                      src={getDisplaySrc(photo, 700)}
                      srcSet={`${getDisplaySrc(photo, 350)} 350w, ${getDisplaySrc(photo, 600)} 600w, ${getDisplaySrc(photo, 900)} 900w`}
                      sizes="(max-width: 640px) 90vw, 30vw"
                      alt={shownModel(boot, true, locale)}
                      loading="lazy"
                      className="absolute inset-0 h-full w-full object-contain"
                    />
                    <button
                      onClick={() => toggleCompare(productId, store)}
                      aria-label={t.compare.remove}
                      className="absolute right-2 top-2 flex h-11 w-11 items-center justify-center rounded-full bg-white/80 text-[#675c44] hover:text-[#1a1a1a]"
                    >
                      ✕
                    </button>
                  </div>
                  <div className="vintage-divider" />
                  <div className="flex flex-col gap-3 p-4">
                    <h2 className="font-card-title text-lg text-[#1a1a1a]">{shownModel(boot, true, locale)}</h2>
                    <CompareBootOfferRow offer={offer} isBest={isBest} kind="b" productId={productId} />
                    <Link
                      href={`/botas/${productId}`}
                      className="mt-1 flex items-center justify-center rounded-full bg-[#1B3B2B] py-2 text-sm font-medium text-[#F3E9C9] transition-colors hover:bg-[#15301f]"
                    >
                      {t.compare.viewProduct}
                    </Link>
                  </div>
                </div>
              );
            }

            if (card.kind === "glove" || card.kind === "ball" || card.kind === "apparel") {
              const gearItem = card.kind === "glove" ? card.glove : card.kind === "ball" ? card.ball : card.apparel;
              const basePath = card.kind === "glove" ? "guantes" : card.kind === "ball" ? "pelotas" : "ropa";
              const { offer } = card;
              const photo = offer.imageUrl;
              return (
                <div key={key} className="vintage-card flex flex-col overflow-hidden rounded-2xl">
                  <div
                    className="relative flex aspect-square items-center justify-center overflow-hidden p-8"
                    style={{ background: "linear-gradient(135deg, #fffdf8, #C9A24B22, #1B3B2B11)" }}
                  >
                    <img
                      src={getDisplaySrc(photo, 700)}
                      srcSet={`${getDisplaySrc(photo, 350)} 350w, ${getDisplaySrc(photo, 600)} 600w, ${getDisplaySrc(photo, 900)} 900w`}
                      sizes="(max-width: 640px) 90vw, 30vw"
                      alt={shownModel(gearItem, false, locale)}
                      loading="lazy"
                      className="absolute inset-0 h-full w-full object-contain"
                    />
                    <button
                      onClick={() => toggleCompare(productId, store)}
                      aria-label={t.compare.remove}
                      className="absolute right-2 top-2 flex h-11 w-11 items-center justify-center rounded-full bg-white/80 text-[#675c44] hover:text-[#1a1a1a]"
                    >
                      ✕
                    </button>
                  </div>
                  <div className="vintage-divider" />
                  <div className="flex flex-col gap-3 p-4">
                    <h2 className="font-card-title text-lg text-[#1a1a1a]">{shownModel(gearItem, false, locale)}</h2>
                    <CompareBootOfferRow offer={offer} isBest={isBest} kind={card.kind === "glove" ? "g" : card.kind === "ball" ? "p" : "a"} productId={productId} />
                    <Link
                      href={`/${basePath}/${productId}`}
                      className="mt-1 flex items-center justify-center rounded-full bg-[#1B3B2B] py-2 text-sm font-medium text-[#F3E9C9] transition-colors hover:bg-[#15301f]"
                    >
                      {t.compare.viewProduct}
                    </Link>
                  </div>
                </div>
              );
            }

            if (card.kind === "ticket") {
              const { ticket, offer } = card;
              const photo = ticket.imageUrl;
              return (
                <div key={key} className="vintage-card flex flex-col overflow-hidden rounded-2xl">
                  <div
                    className="relative flex aspect-square items-center justify-center overflow-hidden p-8"
                    style={{ background: "linear-gradient(135deg, #fffdf8, #C9A24B22, #1B3B2B11)" }}
                  >
                    <img
                      src={getDisplaySrc(photo, 700)}
                      alt={ticket.event}
                      loading="lazy"
                      className="absolute inset-0 h-full w-full object-contain"
                    />
                    <button
                      onClick={() => toggleCompare(productId, store)}
                      aria-label={t.compare.remove}
                      className="absolute right-2 top-2 flex h-11 w-11 items-center justify-center rounded-full bg-white/80 text-[#675c44] hover:text-[#1a1a1a]"
                    >
                      ✕
                    </button>
                  </div>
                  <div className="vintage-divider" />
                  <div className="flex flex-col gap-3 p-4">
                    <h2 className="font-card-title text-lg text-[#1a1a1a]">{ticket.event}</h2>
                    <p className="text-xs text-[#675c44]">
                      {isBest && (
                        <span className="mr-2 rounded-full bg-[#1B3B2B] px-2 py-0.5 text-[10px] font-semibold uppercase text-[#F3E9C9]">
                          {t.botas.bestPrice}
                        </span>
                      )}
                      {offer.store}: {offer.price} {offer.currency}
                    </p>
                    <Link
                      href={`/tickets/${productId}`}
                      className="mt-1 flex items-center justify-center rounded-full bg-[#1B3B2B] py-2 text-sm font-medium text-[#F3E9C9] transition-colors hover:bg-[#15301f]"
                    >
                      {t.compare.viewProduct}
                    </Link>
                  </div>
                </div>
              );
            }

            const { product, offer } = card;
            const team = teamNames[product.teamKey][locale];
            const type = kitTypeName(product, locale);
            const photo = mainPhoto(offer, product.offers);
            const displayName =
              displayTitleForCountry(product, countryCode, locale) ?? `${team} ${type}`;

            return (
              <div key={key} className="vintage-card flex flex-col overflow-hidden rounded-2xl">
                <div
                  className="relative flex aspect-square items-center justify-center overflow-hidden p-8"
                  style={{
                    background: `linear-gradient(135deg, #fffdf8, ${product.colorHex}33, ${product.colorHexSecondary}22)`,
                  }}
                >
                  {photo ? (
                    <img
                      src={getDisplaySrc(photo, 700)}
                      srcSet={`${getDisplaySrc(photo, 350)} 350w, ${getDisplaySrc(photo, 600)} 600w, ${getDisplaySrc(photo, 900)} 900w`}
                      sizes="(max-width: 640px) 90vw, 30vw"
                      alt={displayName}
                      loading="lazy"
                      className="absolute inset-0 h-full w-full object-contain"
                    />
                  ) : (
                    <JerseyIcon
                      className="h-2/3 w-2/3"
                      primary={product.colorHex}
                      secondary={product.colorHexSecondary}
                      pattern={product.jerseyPattern}
                    />
                  )}
                  <button
                    onClick={() => toggleCompare(productId, store)}
                    aria-label={t.compare.remove}
                    className="absolute right-2 top-2 flex h-11 w-11 items-center justify-center rounded-full bg-white/80 text-[#675c44] hover:text-[#1a1a1a]"
                  >
                    ✕
                  </button>
                </div>
                <div className="vintage-divider" />
                <div className="flex flex-col gap-3 p-4">
                  <h2 className="font-card-title text-lg text-[#1a1a1a]">
                    {displayName}
                  </h2>
                  <CompareOfferRow offer={offer} countryCode={countryCode} isBest={isBest} productId={productId} />
                  <Link
                    href={`/camiseta/${productId}`}
                    className="mt-1 flex items-center justify-center rounded-full bg-[#1B3B2B] py-2 text-sm font-medium text-[#F3E9C9] transition-colors hover:bg-[#15301f]"
                  >
                    {t.compare.viewProduct}
                  </Link>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
