"use client";

import { storeDisplayName } from "@/lib/retailerFamily";
import type { Locale } from "@/lib/i18n/translations";
import Link from "@/lib/i18n/LocaleLink";
import BackToCatalogLink from "./BackToCatalogLink";
import { HUB } from "@/lib/hubStrings";
import { useEffect, useMemo, useState } from "react";
import { addRecentlyViewed } from "@/lib/recentlyViewed";
import type { Offer, Product, Size } from "@/data/products";
import {
  availableSizesForCountry,
  displayTitleForCountry,
  getAgeGroup,
  isVintageRetro,
  kitTypeName,
  offerShipsTo,
  teamNames,
} from "@/lib/productMeta";
import { approxPriceLabel, formatOfferMoney, isEbayStore, offerTotal, offerTotalInEUR, shippingNotMeasured, shippingUnknown, localizeShipping } from "@/lib/offerMoney";
import { trackOfferClick } from "@/lib/analytics";
import { goHref } from "@/lib/go";
import { rankOffers } from "@/lib/offerOrder";
import { useSearchFilter } from "@/lib/search/SearchFilterContext";
import ApproxPrice from "./ApproxPrice";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { translateTitleVocabulary } from "@/lib/i18n/titleGlossary";
import { offerEra, offerVersion, splitByVersion, variantKey, versionApplies, type JerseyVersion } from "@/lib/jerseyVersion";
import { isComparableStore, isMarketplace, isReplica, photoOrder, pickOfficial } from "@/lib/officialStores";
import { useCountry } from "@/lib/country/CountryContext";
import { useCompare } from "@/lib/compare/CompareContext";
import { useFavorites } from "@/lib/favorites/FavoritesContext";
import DiscoveryCarousel from "./DiscoveryCarousel";
import HeritageStory from "./HeritageStory";
import JerseyGallery from "./JerseyGallery";
import PriceHistorySparkline from "./PriceHistorySparkline";
import PriceArchiveLine from "./PriceArchiveLine";
import StickyBestOfferBar from "./StickyBestOfferBar";
import BestOfferBox, { proofLine } from "./BestOfferBox";
import DirectDeals from "./DirectDeals";
import ReturnCapture from "./ReturnCapture";
import type { DirectDeal } from "@/lib/directDeals";
import { CONV } from "@/lib/convStrings";
import { savingsVsMedian } from "@/lib/offerStats";
import type { OfferPriceStats } from "@/lib/priceArchive";
import ReportProductModal from "./ReportProductModal";

import { bestPerRetailer, countDistinctRetailers, retailerCountText } from "@/lib/retailerFamily";
import NoCommissionTag from "@/components/NoCommissionTag";
const BADGE_COLORS = ["#1F6F4C", "#B45309", "#2563EB", "#7C3AED", "#DB2777", "#0891B2"];

function badgeColor(store: string) {
  const sum = store.split("").reduce((acc, c) => acc + c.charCodeAt(0), 0);
  return BADGE_COLORS[sum % BADGE_COLORS.length];
}

const KNOWN_CURRENCIES = ["EUR", "USD", "GBP", "BRL", "CLP", "ARS", "MXN", "COP"] as const;
type KnownCurrency = (typeof KNOWN_CURRENCIES)[number];

// eBay's live shipping endpoint can in principle return a currency for
// a destination we don't otherwise handle (formatOfferMoney only knows
// our 4 supported offer currencies) -- fall back to a plain "amount
// CODE" string instead of a type-unsafe cast, for the rare country
// where that happens.
function formatMaybeKnownMoney(amount: number, currency: string, locale: Locale): string {
  if ((KNOWN_CURRENCIES as readonly string[]).includes(currency)) {
    return formatOfferMoney(amount, currency as KnownCurrency, locale);
  }
  return `${amount.toFixed(2)} ${currency}`;
}

// Vibración corta al guardar/sacar de favoritos -- puro progressive
// enhancement: Safari/iOS no implementa la Vibration API para web y
// simplemente no hace nada ahí, sin romper el resto de la interacción.
function triggerHaptic() {
  if (typeof navigator !== "undefined" && "vibrate" in navigator) {
    navigator.vibrate(15);
  }
}

const OFFERS_SECTION_ID = "comparativa-tiendas";

const MY_SIZE_KEY = "fc:jerseySize";

export default function JerseyDetailClient({
  product,
  priceHistory,
  sameTeamProducts,
  manufacturerCode,
  canonicalName,
  archiveStats = {},
  alternatives = [],
}: {
  product: Product;
  priceHistory: Record<string, { date: string; price: number }[]>;
  sameTeamProducts: Product[];
  /** Código del fabricante ("KC3993"), si alguna tienda lo publica. */
  manufacturerCode?: string;
  /** Nombre canónico de la ficha ("France 2018 away shirt", seoMeta
   *  jerseyName): subtítulo bajo el H1, que es el nombre real de la tienda. */
  canonicalName?: string;
  /** Mínimo/mediana del archivo durable de precios, por URL de oferta.
   *  Solo trae las ofertas con historial suficiente (>= 14 días). */
  archiveStats?: Record<string, OfferPriceStats>;
  /** Mismo equipo con stock y botón directo (se muestran si esta está agotada). */
  alternatives?: DirectDeal[];
}) {
  const { locale, t } = useLanguage();
  const { country, countryCode } = useCountry();
  // Envío real al país del visitante donde la tienda publica su tarifa (offerMoney.ts).
  const offers = useMemo(() => product.offers.map((o) => localizeShipping(o, countryCode)), [product.offers, countryCode]);
  const { isComparing, toggleCompare, maxReached } = useCompare();
  const { isFavorite, toggleFavorite } = useFavorites();
  const sizes = availableSizesForCountry(product, countryCode);
  // Llegando del catálogo con talle filtrado, la ficha arranca con ese talle
  // elegido: "mejor precio" sale de una tienda que lo tiene (antes: filtro M
  // y destacada una tienda sin M). Se puede deseleccionar.
  const { sizeFilter } = useSearchFilter();
  const [selectedSize, setSelectedSize] = useState<Size | null>(() => sizeFilter.find((s) => sizes.includes(s)) ?? null);
  // "Mi talla": la última talla elegida en una ficha vale para las demás
  // (después de hidratar: localStorage no existe en el servidor).
  useEffect(() => {
    if (selectedSize) return;
    const mine = localStorage.getItem(MY_SIZE_KEY) as Size | null;
    if (mine && sizes.includes(mine)) setSelectedSize(mine);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [product.id]);
  const pickSize = (size: Size) =>
    setSelectedSize((s) => {
      const next = s === size ? null : size;
      if (next) localStorage.setItem(MY_SIZE_KEY, next);
      else localStorage.removeItem(MY_SIZE_KEY);
      return next;
    });
  const [shareCopied, setShareCopied] = useState(false);
  const [reportOpen, setReportOpen] = useState(false);
  const favorite = isFavorite(product.id);

  const team = teamNames[product.teamKey][locale];
  const type = kitTypeName(product, locale);
  const ageGroup = getAgeGroup(product);

  // eBay no puede calcular el envío sin saber el destino (su propia API
  // devuelve shippingOptions: null si no se lo mandamos) -- el número
  // que ya viene minado en el catálogo es un placeholder, casi siempre
  // 0. Acá se pide en vivo, por oferta de eBay visible en esta página,
  // el costo real (envío + impuestos de importación si corresponde)
  // para el país que el visitante tiene elegido arriba del sitio.
  const [liveEbayCosts, setLiveEbayCosts] = useState<
    Record<string, { shipping: number; currency: string; importCharges: number | null } | null>
  >({});
  // Anuncios de eBay que ya no existen (la API devuelve 404): se ocultan.
  const [goneEbay, setGoneEbay] = useState<ReadonlySet<string>>(new Set());
  useEffect(() => {
    const ebayOffers = offers.filter((o) => isEbayStore(o.store));
    if (ebayOffers.length === 0) return;
    let cancelled = false;
    setLiveEbayCosts({});
    setGoneEbay(new Set());
    ebayOffers.forEach(async (offer) => {
      try {
        const res = await fetch(
          `/api/ebay-shipping?url=${encodeURIComponent(offer.url)}&country=${countryCode}`
        );
        const data = await res.json();
        if (cancelled) return;
        if (data.gone) setGoneEbay((prev) => new Set(prev).add(offer.url));
        setLiveEbayCosts((prev) => ({
          ...prev,
          // null = eBay no pudo calcularlo: el envío sigue desconocido.
          [offer.url]: data.shipping == null ? null : {
            shipping: data.shipping,
            currency: data.currency ?? offer.currency,
            importCharges: data.importCharges ?? null,
          },
        }));
      } catch {
        // sin conexión al endpoint en vivo -- se queda con el placeholder
        // minado, no rompe el resto de la ficha.
      }
    });
    return () => {
      cancelled = true;
    };
  }, [offers, countryCode]);

  // Ordena (y decide "mejor precio") usando el envío real ya cargado
  // arriba cuando está disponible, no el placeholder minado -- si no,
  // una oferta de eBay podía quedar marcada como la más barata mientras
  // en verdad, una vez sumado el envío real a tu país, terminaba
  // costando más que otra tienda.
  const { sortedOffers, totalInEUR } = useMemo(() => {
    function totalInEUR(offer: Offer): number {
      const live = isEbayStore(offer.store) ? liveEbayCosts[offer.url] : null;
      if (live && live.currency === offer.currency) {
        const liveTotal = offer.price + live.shipping + (live.importCharges ?? 0);
        return offerTotalInEUR({ ...offer, price: liveTotal, shipping: 0 });
      }
      return offerTotalInEUR(offer);
    }
    // Las que envían al país van primero; dentro, precio total y, solo en
    // empate (±1 %), comisión (offerOrder.ts).
    const visible = goneEbay.size ? offers.filter((o) => !goneEbay.has(o.url)) : offers;
    return { sortedOffers: rankOffers(visible, totalInEUR, (o) => offerShipsTo(o.store, countryCode), (o) => !shippingNotMeasured(o, countryCode)), totalInEUR };
  }, [offers, liveEbayCosts, goneEbay, countryCode]);

  useEffect(() => {
    addRecentlyViewed(product.id);
  }, [product.id]);

  async function handleShare() {
    const url = window.location.href;
    const title = `${displayName} — Football Cult`;
    if (navigator.share) {
      try {
        await navigator.share({ title, url });
      } catch {
        // el usuario canceló el share sheet, no hacemos nada
      }
      return;
    }
    await navigator.clipboard.writeText(url);
    setShareCopied(true);
    setTimeout(() => setShareCopied(false), 2000);
  }

  function shipsHere(offer: Offer) {
    return offerShipsTo(offer.store, countryCode);
  }

  function matchesSize(offer: Offer) {
    return !selectedSize || offer.sizes.includes(selectedSize);
  }

  // Tiendas DISTINTAS (FootStoreES + FootStoreFR = una), ver retailerFamily.ts.
  const shippableOffers = offers.filter((o) => o.inStock && shipsHere(o));
  const storesLabel =
    retailerCountText(shippableOffers, t.product);
  // La versión de jugador y la de hincha son prendas distintas (las
  // marcas las separan 50-70 EUR), así que el "mejor precio" y el ahorro
  // se calculan SOLO dentro de una de las dos. Se toma la que tiene más
  // tiendas; a igualdad, la de hincha, que es la que busca la mayoría.
  const versions = splitByVersion(sortedOffers as { store: string; title?: string }[]);
  // Cada oferta dice qué versión es donde la distinción existe (pedido del
  // dueño 2026-12-18: "que se sepa cuál es cada una").
  const showVersion = versionApplies(product) || versions.mixed;
  const versionName = (v: JerseyVersion) => (v === "player" ? t.detail.versionPlayer : t.detail.versionFan);
  const vintage = isVintageRetro(product);
  // El grupo principal se elige por la clave de variante completa
  // (versión + manga): son los que de verdad son la misma prenda.
  const byVariant = new Map<string, Offer[]>();
  for (const o of sortedOffers) {
    const k = variantKey(o, vintage);
    byVariant.set(k, [...(byVariant.get(k) ?? []), o]);
  }
  // A igualdad de tiendas, el grupo que no es solo réplica (en una vintage,
  // eBay de época frente a FansJerseyHub: la ficha es de la original).
  const replicaOnly = (os: Offer[]) => os.every((o) => isReplica(o.store));
  const mainKey = [...byVariant.entries()].sort(
    (a, b) => countDistinctRetailers(b[1]) - countDistinctRetailers(a[1]) || Number(replicaOnly(a[1])) - Number(replicaOnly(b[1])),
  )[0]?.[0];
  const inMainVersion = (o: Offer) => variantKey(o, vintage) === mainKey;

  // "Mejor precio" mira TODAS las tiendas que envían acá, marketplaces
  // incluidos: si eBay es lo más barato, eso es lo que el usuario quiere
  // ver, y para eso está el sitio.
  const shippableHere = sortedOffers.filter(
    (o) => o.inStock && shipsHere(o) && inMainVersion(o)
  );
  // Con talla elegida, la destacada (y la barra fija) es la más barata que
  // TIENE esa talla: primero en la versión principal, si no en cualquiera.
  const bestOffer =
    shippableHere.find(matchesSize) ??
    sortedOffers.find((o) => o.inStock && shipsHere(o) && matchesSize(o)) ??
    shippableHere[0];
  // «Mejor oficial»: si la más barata es una réplica (FansJerseyHub), la
  // oficial más barata de la misma prenda (versión + manga, talla elegida);
  // sin envío medido el total no es comparable, igual que en el ahorro. El
  // CTA principal (barra fija y caja de escritorio) va a ella si cuesta
  // menos de un 15 % más (pickOfficial).
  const bestKey = bestOffer && variantKey(bestOffer, vintage);
  const { official: bestOfficial, cta: ctaOffer } = pickOfficial(
    bestOffer,
    sortedOffers.filter(
      (o) => o.inStock && shipsHere(o) && matchesSize(o) && variantKey(o, vintage) === bestKey && !shippingNotMeasured(o, countryCode),
    ),
    totalInEUR,
  );
  // Ahorro real frente a la oferta más cara de la MISMA versión: es el
  // número que justifica que el usuario esté acá y no comprando directo
  // en la primera tienda que encontró. Solo se muestra si hay 2+ tiendas
  // de verdad con las que comparar.
  // El AHORRO, en cambio, solo se calcula entre minoristas oficiales de
  // la misma versión. Con marketplaces y tiendas de réplicas dentro, la
  // ficha llegó a anunciar "Ahorrás 90,21 EUR (76%)" comparando una
  // réplica de 27,77 EUR contra una camiseta oficial de 117,98 -- el
  // mismo error de categoría que mezclar versiones, y en el número más
  // visible de la página. Las ofertas se siguen listando todas; lo que no
  // se hace es prometer un ahorro apoyado en ellas.
  // Una oferta por tienda (la más barata): comparar FootStoreES contra su
  // espejo FootStoreFR no es un ahorro, es la misma tienda. Sin envío medido
  // para este país el total no es comparable (no se cuenta como 0 €).
  const comparable = bestPerRetailer(
    shippableHere.filter((o) => isComparableStore(o.store) && !shippingNotMeasured(o, countryCode)),
    (a, b) => offerTotalInEUR(a) < offerTotalInEUR(b),
  ).sort((a, b) => offerTotalInEUR(a) - offerTotalInEUR(b));
  const cheapestOfficial = comparable[0];
  const dearest = comparable.length > 1 ? comparable[comparable.length - 1] : undefined;
  const savings =
    cheapestOfficial && dearest
      ? {
          abs: offerTotalInEUR(dearest) - offerTotalInEUR(cheapestOfficial),
          pct: Math.round(
            ((offerTotalInEUR(dearest) - offerTotalInEUR(cheapestOfficial)) /
              offerTotalInEUR(dearest)) *
              100
          ),
        }
      : undefined;
  // Ahorro frente a la MEDIANA de las tiendas (no frente a la más cara, que
  // suele ser un valor atípico). Hace falta 1 oferta por tienda real (los
  // espejos cuentan una) y al menos 3 tiendas; con menos, se cae al
  // ahorro simple de arriba, que con 2 tiendas ES la comparación contra la
  // otra.
  const medianSavings = savingsVsMedian(
    comparable.map((o) => ({ store: o.store, total: offerTotalInEUR(o) })),
  );
  const shownSavings = medianSavings
    ? medianSavings.abs >= 1
      ? { abs: medianSavings.abs, pct: medianSavings.pct, text: t.detail.savingsVsMedian.replace("{n}", String(medianSavings.stores)) }
      : undefined
    : savings && savings.abs >= 1
      ? { abs: savings.abs, pct: savings.pct, text: t.detail.savings }
      : undefined;
  // Fecha real del último snapshot de precio (track_price_drops.mts corre
  // a diario, ver PriceHistorySparkline más abajo) -- nunca un texto tipo
  // "actualizado a diario" inventado, solo se muestra si hay un dato real
  // para esta oferta puntual.
  const priceHistoryEntries = bestOffer ? priceHistory[bestOffer.url] : undefined;
  const lastUpdatedDate = priceHistoryEntries?.length
    ? priceHistoryEntries[priceHistoryEntries.length - 1].date
    : undefined;
  // Nombre real tal como aparece en la tienda (siempre, sea cual sea su
  // idioma), no un nombre armado por nosotros (equipo + tipo) -- ver
  // displayTitleForCountry, regla fija, no volver a gatear esto por idioma.
  const displayName =
    displayTitleForCountry(product, countryCode, locale) ?? `${team} ${type}`;

  // Galería: todas las fotos distintas entre ofertas (algunas tiendas
  // fotografían la misma camiseta distinto), la de la mejor oferta
  // primero para que nunca se vea una camiseta distinta a la que el
  // usuario termina comprando. Excepción: si esa foto lleva marca de agua
  // (tienda de réplicas, ver photoOrder) y hay otra limpia, va al final.
  const photos = useMemo(() => {
    const ordered = photoOrder(bestOffer, sortedOffers);
    const seen = new Set<string>();
    const list: string[] = [];
    for (const o of ordered) {
      if (o.imageUrl && !seen.has(o.imageUrl)) {
        seen.add(o.imageUrl);
        list.push(o.imageUrl);
      }
    }
    return list;
  }, [sortedOffers, bestOffer]);

  // Descubrimiento: "mismo equipo" ya viene calculado del server
  // (page.tsx, con el array completo -- ver el comentario ahí). "Misma
  // talla" depende de una elección en vivo del usuario (talla + país
  // detectado en el navegador), así que se pide a /api/related-by-size
  // recién cuando el usuario elige una talla, en vez de importar el
  // catálogo entero acá solo para este filtro (mismo bug de bundling ya
  // documentado en offerMoney.ts).
  const [sameSizeProducts, setSameSizeProducts] = useState<Product[]>([]);
  useEffect(() => {
    if (!selectedSize) {
      setSameSizeProducts([]);
      return;
    }
    let cancelled = false;
    fetch(
      `/api/related-by-size?productId=${encodeURIComponent(product.id)}&size=${encodeURIComponent(selectedSize)}&country=${encodeURIComponent(countryCode)}`
    )
      .then((res) => res.json())
      .then((data: { products: Product[] }) => {
        if (!cancelled) setSameSizeProducts(data.products ?? []);
      })
      .catch(() => {
        if (!cancelled) setSameSizeProducts([]);
      });
    return () => {
      cancelled = true;
    };
  }, [product.id, selectedSize, countryCode]);

  const isRetro = isVintageRetro(product);

  // Comprables aquí (las que tienen la talla elegida primero) y, aparte y al
  // final, las que no envían al país: nunca pueden ser "mejor precio".
  const inStockOffers = sortedOffers.filter((o) => o.inStock);
  const buyableOffers = inStockOffers
    .filter(shipsHere)
    .sort((a, b) => Number(matchesSize(b)) - Number(matchesSize(a)));
  const elsewhereOffers = inStockOffers.filter((o) => !shipsHere(o));

  // Datos del CTA principal (barra fija en móvil, caja arriba en escritorio):
  // la oferta destacada (o la oficial, ver pickOfficial), con el total real
  // de eBay si ya llegó.
  const bestCta = ctaOffer
    ? (() => {
        const live = isEbayStore(ctaOffer.store) ? liveEbayCosts[ctaOffer.url] : null;
        const liveTotal =
          live && live.currency === ctaOffer.currency
            ? ctaOffer.price + live.shipping + (live.importCharges ?? 0)
            : null;
        const total = liveTotal ?? offerTotal(ctaOffer);
        return {
          totalText: formatOfferMoney(total, ctaOffer.currency, locale),
          approx: approxPriceLabel(total, ctaOffer.currency, country.currency, locale),
          label: liveTotal == null && shippingUnknown(ctaOffer, countryCode) ? t.detail.from : CONV[locale].totalWithShipping,
          // Sin talla elegida, si a la oferta le quedan pocas tallas se dice
          // cuáles: el clic no debe llegar a una tienda sin la tuya (auditoría
          // 12-17: 24 % de las fichas con 3+ tiendas).
          storeLabel:
            (selectedSize
              ? `${storeDisplayName(ctaOffer.store)} · ${selectedSize}`
              : ctaOffer.sizes.length > 0 && ctaOffer.sizes.length <= 3
                ? `${storeDisplayName(ctaOffer.store)} · ${CONV[locale].onlySizes.replace("{sizes}", ctaOffer.sizes.join(", "))}`
                : storeDisplayName(ctaOffer.store)) + (versions.mixed ? ` · ${versionName(offerVersion(ctaOffer))}` : ""),
          badge: isReplica(ctaOffer.store) ? t.detail.replicaBadge : undefined,
          goLabel: CONV[locale].goStore.replace("{store}", storeDisplayName(ctaOffer.store)),
          proof: proofLine(storesLabel, archiveStats[ctaOffer.url], ctaOffer.price, CONV[locale].lowestInDays),
          href: goHref({
            kind: "j",
            productId: product.id,
            url: ctaOffer.url,
            locale,
            origin: "ficha",
            position: 1,
            isBest: ctaOffer === bestOffer,
          }),
          track: () =>
            trackOfferClick({
              productId: product.id,
              position: 1,
              isBest: ctaOffer === bestOffer,
              version: offerVersion(ctaOffer),
              store: ctaOffer.store,
              url: ctaOffer.url,
              price: total,
              currency: ctaOffer.currency,
            }),
          // Gana una réplica: la oficial más barata, a un toque, al lado.
          alt:
            isReplica(ctaOffer.store) && bestOfficial
              ? {
                  text: CONV[locale].officialAlt
                    .replace("{price}", formatOfferMoney(offerTotal(bestOfficial), bestOfficial.currency, locale))
                    .replace("{store}", storeDisplayName(bestOfficial.store)),
                  href: goHref({ kind: "j", productId: product.id, url: bestOfficial.url, locale, origin: "ficha", position: 2, isBest: false }),
                  onClick: () =>
                    trackOfferClick({
                      productId: product.id,
                      position: 2,
                      isBest: false,
                      version: offerVersion(bestOfficial),
                      store: bestOfficial.store,
                      url: bestOfficial.url,
                      price: offerTotal(bestOfficial),
                      currency: bestOfficial.currency,
                    }),
                }
              : undefined,
        };
      })()
    : undefined;

  // La otra versión tiene su propio "mejor precio": son prendas distintas y
  // no se compara una con la otra.
  const otherVersionBest = versions.mixed && bestOffer
    ? buyableOffers.find((o) => matchesSize(o) && offerVersion(o) !== offerVersion(bestOffer))
    : undefined;
  const versionGroups: { version: JerseyVersion; offers: Offer[] }[] = versions.mixed && bestOffer
    ? [offerVersion(bestOffer), offerVersion(bestOffer) === "fan" ? "player" : "fan"].map((v) => ({
        version: v as JerseyVersion,
        offers: buyableOffers.filter((o) => offerVersion(o) === v),
      }))
    : [];

  function renderOfferCard(offer: Offer, idx: number) {
    const ships = shipsHere(offer);
    const match = offer.inStock && ships && matchesSize(offer);
    const isBest = offer === bestOffer && match;
    // Solo la chapa: "isBest" de los clics sigue siendo el mejor de la ficha.
    const showBest = isBest || (offer === otherVersionBest && match);
    const isBestOfficial = offer === bestOfficial;
    // Cuando eBay devolvió un costo real de envío (+ impuestos
    // si aplica) en la misma moneda que el precio del
    // producto, se suma directo al TOTAL en vez de quedar
    // solo como un dato informativo aparte -- si la moneda
    // no coincide (eBay a veces localiza el envío a la
    // moneda del país de destino), no se suman números de
    // monedas distintas: se mantiene el total con el
    // placeholder minado, y la línea de abajo sigue
    // mostrando el dato real por separado.
    const liveCost = isEbayStore(offer.store) ? liveEbayCosts[offer.url] : null;
    const liveTotal =
      liveCost && liveCost.currency === offer.currency
        ? offer.price + liveCost.shipping + (liveCost.importCharges ?? 0)
        : null;
    const displayTotal = liveTotal ?? offerTotal(offer);
    // eBay con envío 0 sin dato real: no es gratis, es desconocido.
    const noShipping = liveTotal == null && shippingUnknown(offer, countryCode);
    return (
      <div
        key={offer.url}
        className={`vintage-card relative overflow-hidden rounded-2xl transition-opacity duration-300 ${
          showBest ? "border-[#B8923F]/70 ring-1 ring-[#C9A24B]/30" : ""
        }`}
      >
        <div
          className={`flex flex-col gap-3 p-4 sm:flex-row sm:items-center sm:justify-between ${
            match ? "" : "pointer-events-none opacity-40"
          }`}
        >
          <div className="flex items-center gap-3">
            <span
              className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full text-sm font-semibold text-white"
              style={{ backgroundColor: badgeColor(offer.store) }}
            >
              {offer.store.charAt(0)}
            </span>
            <div>
              <div className="flex flex-wrap items-center gap-2">
                <p className="font-card-title text-base tracking-wide text-[#1B3B2B]">{storeDisplayName(offer.store)}</p>
                <NoCommissionTag store={offer.store} />
                {/* La versión se muestra SIEMPRE que la ficha
                    tenga las dos: si no se ve, el usuario cree
                    que la de jugador a 150 EUR y la de hincha a
                    90 EUR son la misma prenda. */}
                {showVersion && (
                  <span
                    className={`rounded-full px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide ${
                      offerVersion(offer) === "player"
                        ? "bg-[#1B3B2B] text-[#F3E9C9]"
                        : "border border-[#C9A24B]/50 bg-white text-[#675c44]"
                    }`}
                  >
                    {offerVersion(offer) === "player"
                      ? t.detail.versionPlayer
                      : t.detail.versionFan}
                  </span>
                )}
                {/* Vintage: de época (segunda mano) / reedición; la réplica ya lleva su chapa. */}
                {vintage && offerEra(offer) !== "replica" && (
                  <span className="rounded-full border border-[#C9A24B]/50 bg-white px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-[#675c44]">
                    {offerEra(offer) === "original" ? CONV[locale].eraOriginal : CONV[locale].eraReissue}
                  </span>
                )}
                <button
                  onClick={() => toggleCompare(product.id, offer.store)}
                  disabled={!isComparing(product.id, offer.store) && maxReached}
                  title={
                    !isComparing(product.id, offer.store) && maxReached
                      ? t.compare.maxReached
                      : undefined
                  }
                  className={`flex items-center gap-1 rounded-full border px-2 py-0.5 text-[11px] font-medium transition-colors disabled:cursor-not-allowed disabled:opacity-40 ${
                    isComparing(product.id, offer.store)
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
                  {t.compare.add}
                </button>
              </div>
              {/* Fila de badges con altura reservada fija -- así todas
                  las ofertas guardan el mismo ritmo vertical, tengan o
                  no badge, en vez de que el nombre de la tienda salte
                  de línea distinto según cuántos badges le tocaron. */}
              <div className="flex min-h-[20px] flex-wrap items-center gap-1.5">
                {showBest && (
                  <span className="rounded-full bg-[#B45309] px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-white">
                    {t.detail.bestPriceBadge}
                  </span>
                )}
                {isBestOfficial && (
                  <span className="rounded-full bg-[#1B3B2B] px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-[#F3E9C9]">
                    {t.detail.bestOfficialBadge}
                  </span>
                )}
                {isReplica(offer.store) && (
                  <span className="rounded-full bg-[#B45309]/15 px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-[#B45309]">
                    {t.detail.replicaBadge}
                  </span>
                )}
                {isMarketplace(offer.store) && (
                  <span
                    title={t.detail.marketplaceHint}
                    className="rounded-full border border-[#675c44]/40 px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-[#5b5442]"
                  >
                    {t.detail.marketplaceBadge}
                  </span>
                )}
              </div>
              <p className="text-xs text-[#a8926a]">
                {offer.title ? translateTitleVocabulary(offer.title, locale, teamNames[product.teamKey]) : `${team} ${type}`}
              </p>
              {!ships ? null : !matchesSize(offer) ? (
                <p className="text-xs text-[#b3aa8f]">
                  {t.detail.notAvailableInSize.replace("{size}", selectedSize ?? "")}
                </p>
              ) : (
                <>
                  <p className="text-xs text-[#675c44]">
                    {noShipping ? (
                      <>{formatOfferMoney(offer.price, offer.currency, locale)} · {t.detail.shipping}: {t.compare.shippingToCheck}</>
                    ) : (
                      <>{formatOfferMoney(offer.price, offer.currency, locale)} + {formatOfferMoney(offer.shipping, offer.currency, locale)} {t.detail.shipping.toLowerCase()}</>
                    )}
                    {offer.sizes.length > 0 && (
                      <> · {offer.sizes.join(", ")}</>
                    )}
                  </p>
                  {isEbayStore(offer.store) && (
                    <p className="text-[11px] text-[#9C7A2E]">
                      {liveEbayCosts[offer.url] ? (
                        <>
                          {t.detail.realShippingTo.replace("{country}", country.name[locale])}:{" "}
                          {formatMaybeKnownMoney(
                            liveEbayCosts[offer.url]!.shipping,
                            liveEbayCosts[offer.url]!.currency,
                            locale
                          )}
                          {liveEbayCosts[offer.url]!.importCharges != null && (
                            <>
                              {" + "}
                              {formatMaybeKnownMoney(
                                liveEbayCosts[offer.url]!.importCharges!,
                                liveEbayCosts[offer.url]!.currency,
                                locale
                              )}{" "}
                              {t.detail.importCharges.toLowerCase()}
                            </>
                          )}
                          {liveTotal != null && <> ({t.detail.includedInTotal})</>}
                        </>
                      ) : liveEbayCosts[offer.url] === null ? null : (
                        t.detail.checkingRealShipping
                      )}
                    </p>
                  )}
                </>
              )}
            </div>
          </div>

          <div className="flex items-center justify-between gap-4 sm:justify-end">
            <div className="text-right">
              <p className="text-[10px] uppercase tracking-wide text-[#a8926a]">
                {noShipping ? t.detail.from : t.detail.total}
              </p>
              <p
                className={`text-lg font-semibold ${
                  showBest ? "text-[#B45309]" : "text-[#3a3a36]"
                }`}
              >
                {formatOfferMoney(displayTotal, offer.currency, locale)}
              </p>
              <ApproxPrice amount={displayTotal} currency={offer.currency} />
            </div>
            <a
              href={goHref({
                kind: "j",
                productId: product.id,
                url: offer.url,
                locale,
                origin: "ficha",
                position: idx + 1,
                isBest,
              })}
              target="_blank"
              onClick={() =>
                trackOfferClick({
                  productId: product.id,
                  position: idx + 1,
                  isBest: isBest,
                  version: offerVersion(offer),
                  store: offer.store,
                  url: offer.url,
                  price: displayTotal,
                  currency: offer.currency,
                })
              }
              rel="noopener noreferrer nofollow sponsored"
              className="group/btn flex min-h-11 items-center justify-center gap-1 whitespace-nowrap rounded-full bg-[#1B3B2B] px-3.5 py-2 text-sm font-medium leading-none text-[#F3E9C9] transition-colors hover:bg-[#15301f]"
            >
              {t.detail.viewInStore}
              <svg
                className="h-3.5 w-3.5 flex-shrink-0 transition-transform group-hover/btn:translate-x-0.5"
                fill="none"
                viewBox="0 0 24 24"
                stroke="currentColor"
              >
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M9 5l7 7-7 7"
                />
              </svg>
            </a>
          </div>
        </div>

        {/* Antes era un sello centrado que tapaba toda la
            fila (rotado, con fondo propio) -- la fila ya
            queda atenuada al 40% de opacidad por el wrapper
            de arriba, así que un sello más chico en la
            esquina alcanza para avisar sin ocultar el precio
            y la tienda de abajo. */}
        {!ships && (
          <span className="shadow-vintage-sm pointer-events-none absolute right-3 top-3 z-10 rounded border border-[#675c44]/60 bg-[#fffdf8] px-2 py-0.5 text-[10px] font-bold uppercase tracking-widest text-[#675c44]">
            {t.detail.notAvailableInCountry.replace("{country}", country.name[locale])}
          </span>
        )}
      </div>
    );
  }

  return (
    <div className="mx-auto w-full max-w-6xl flex-1 px-6 py-10 pb-28 lg:pb-10">
      <BackToCatalogLink className="mb-6 inline-flex items-center gap-1.5 text-sm text-[#5b5b57] transition-colors hover:text-[#1a1a1a]" />

      <div className="grid grid-cols-1 gap-10 lg:grid-cols-2">
        {/* Left: showcase */}
        <div className="lg:sticky lg:top-24 lg:self-start">
          <div className="relative">
            <span className="vintage-plaque absolute left-4 top-4 z-10 rounded px-2.5 py-1 text-[11px] font-semibold uppercase tracking-wider">
              {product.season}
            </span>
            <button
              onClick={() => {
                triggerHaptic();
                toggleFavorite(product.id);
              }}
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
            <JerseyGallery
              photos={photos}
              alt={displayName}
              colorHex={product.colorHex}
              colorHexSecondary={product.colorHexSecondary}
              jerseyPattern={product.jerseyPattern}
            />
          </div>
          {photos.length === 0 && (
            <p className="mt-3 text-center text-xs text-[#9a9a94]">
              {t.detail.photoPlaceholder}
            </p>
          )}

          {/* Badges de tipo de producto, siempre derivadas de datos reales
              (temporada/tipo/edad/retro/mejor oferta), nunca texto libre. */}
          <div className="mt-3 flex flex-wrap gap-1.5">
            {/* La categoría solo se muestra cuando no es engañosa: si el
                typeKey es "retro" pero la temporada no es vintage de
                verdad (isRetro), mostrar "Retro" acá confundiría al
                usuario -- se omite en vez de mostrar una etiqueta que no
                corresponde. */}
            {!(product.typeKey === "retro" && !isRetro) && (
              <span className="rounded-full border border-[#C9A24B]/40 bg-white/60 px-2.5 py-1 text-[10px] font-semibold uppercase tracking-wide text-[#3a3a36]">
                {type}
              </span>
            )}
            {ageGroup !== "men" && (
              <span
                className="rounded-full px-2.5 py-1 text-[10px] font-semibold uppercase tracking-wide text-white"
                style={{ backgroundColor: ageGroup === "kids" ? "#1F6F4C" : "#DB2777" }}
              >
                {ageGroup === "kids" ? t.search.ageGroupKids : t.search.ageGroupWomen}
              </span>
            )}
            {isRetro && (
              <span className="rounded-full bg-[#7C3AED]/12 px-2.5 py-1 text-[10px] font-semibold uppercase tracking-wide text-[#7C3AED]">
                {t.detail.retroBadge}
              </span>
            )}
          </div>

          {/* Señales de confianza reales junto a la foto (antes era espacio
              vacío) -- todo computado de datos reales de ESTE producto,
              nada inventado: cantidad real de tiendas, link a la guía de
              autenticidad ya existente, y la fecha real del último
              snapshot de precio si hay una para la mejor oferta. */}
          <div className="vintage-card mt-3 flex flex-col gap-2 rounded-2xl p-4 text-sm">
            <Link
              href="/guia/camiseta-original"
              className="text-[#8a6a1f] underline decoration-[#C9A24B] underline-offset-2 hover:text-[#1B3B2B]"
            >
              {t.detail.authenticityGuideLink}
            </Link>
            {shownSavings && (
              <p className="mt-2 inline-flex rounded-lg bg-[#1B3B2B]/10 px-3 py-1.5 text-sm font-medium text-[#1B3B2B]">
                {shownSavings.text
                  .replace("{amount}", formatOfferMoney(shownSavings.abs, "EUR", locale))
                  .replace("{pct}", String(shownSavings.pct))}
              </p>
            )}
            <PriceArchiveLine stats={bestOffer ? (archiveStats[bestOffer.url] ?? null) : null} />
            {lastUpdatedDate && (
              <p className="text-xs text-[#9a9a94]">
                {t.detail.pricesUpdatedOn.replace(
                  "{date}",
                  new Date(lastUpdatedDate).toLocaleDateString(locale)
                )}
              </p>
            )}
          </div>
        </div>

        {/* Right: hunter column */}
        <div className="flex flex-col gap-6">
          <div className="flex flex-col gap-3 sm:flex-row sm:items-start sm:justify-between">
            <div className="min-w-0">
              {/* H1 = nombre limpio generado (el mismo del <title>): el título
                  crudo del proveedor ("Atletico Madrid ... Soccer Camiseta")
                  tenía sin acentos y jerga. El título real de cada tienda
                  sigue como título de su oferta en la lista de abajo. */}
              <h1 className="font-card-title text-lg leading-snug text-balance text-[#1a1a1a] sm:text-xl lg:text-2xl">
                {canonicalName ?? displayName}
              </h1>
              {/* Código del fabricante ("893873 euros", posición 6,8 en
                  Search Console) pegado al H1. */}
              {manufacturerCode && (
                <p className="mt-1 text-sm font-medium text-[#3f3a2f]">
                  {t.detail.manufacturerCode}: <span className="font-mono">{manufacturerCode}</span>
                </p>
              )}
              {/* Una sola vez: con caja de precio, ya va en su línea de prueba
                  ("Comparando N tiendas" salía 3 veces antes del primer precio). */}
              {storesLabel && !bestCta && (
                <p className="mt-1 flex items-center gap-1.5 text-sm text-[#675c44]">
                  <span>{country.flag}</span>
                  {storesLabel}
                </p>
              )}
              <Link
                href={`/equipo/${product.teamKey}`}
                className="mt-1 inline-block text-sm font-medium text-[#1B3B2B] underline decoration-[#C9A24B] underline-offset-2 hover:text-[#8a6a1f]"
              >
                {HUB[locale].teamH1(team)} →
              </Link>
            </div>
            <div className="flex shrink-0 gap-2">
              <button
                onClick={handleShare}
                className="flex items-center gap-1.5 rounded-full border border-[#C9A24B]/30 bg-white/60 px-3 py-2 text-xs font-medium text-[#3a3a36] transition-colors hover:border-[#1B3B2B]/40"
              >
                <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M8.684 13.342a4 4 0 100-2.684l6.632-3.316a4 4 0 100-2.684 4 4 0 000 2.684L8.684 10.658a4 4 0 100 2.684l6.632 3.316a4 4 0 100-2.684l-6.632-3.316z"
                  />
                </svg>
                {shareCopied ? t.share.copied : t.share.button}
              </button>
              <button
                onClick={() => setReportOpen(true)}
                className="flex items-center gap-1.5 rounded-full border border-[#C9A24B]/30 bg-white/60 px-3 py-2 text-xs font-medium text-[#3a3a36] transition-colors hover:border-[#1B3B2B]/40"
              >
                <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126zM12 15.75h.007v.008H12v-.008z"
                  />
                </svg>
                {t.reportProduct.button}
              </button>
            </div>
          </div>

          {/* Precio, tienda y botón bajo el título, también en el celular: ahí
              el precio solo estaba en la barra fija (auditoría 2026-12-17). */}
          {bestCta && (
            <BestOfferBox
              className="flex flex-col sm:flex-row sm:items-center"
              label={bestCta.label}
              total={bestCta.totalText}
              approx={bestCta.approx}
              store={bestCta.storeLabel}
              badge={bestCta.badge}
              proof={bestCta.proof}
              goLabel={bestCta.goLabel}
              href={bestCta.href}
              onClick={bestCta.track}
              alt={bestCta.alt}
            />
          )}

          {shippableOffers.length === 0 && !offers.some((o) => o.inStock) ? (
            // Todo agotado: decirlo así (antes salía "ninguna tienda envía a
            // este país", que es otro problema) y dar salida a lo que sí hay.
            <div className="rounded-2xl border border-[#C9A24B]/25 bg-white/60 p-4 text-sm text-[#675c44]">
              <p className="font-semibold text-[#1B3B2B]">{t.detail.soldOutTitle}</p>
              <p className="mt-1">{t.detail.allSoldOut}</p>
              {sameTeamProducts.length > 0 && (
                <>
                  <p className="mt-3">{t.detail.soldOutAlternatives}</p>
                  <ul className="mt-1 list-disc pl-5">
                    {sameTeamProducts.slice(0, 4).map((p) => (
                      <li key={p.id}>
                        <Link
                          href={`/camiseta/${p.id}`}
                          className="text-[#1B3B2B] underline decoration-[#C9A24B] underline-offset-2 hover:text-[#8a6a1f]"
                        >
                          {`${teamNames[p.teamKey][locale]} ${kitTypeName(p, locale)} ${p.season}`}
                        </Link>
                      </li>
                    ))}
                  </ul>
                </>
              )}
            </div>
          ) : shippableOffers.length === 0 ? (
            <p className="rounded-2xl border border-[#C9A24B]/25 bg-white/60 p-4 text-sm text-[#675c44]">
              {t.countryPanel.notAvailable}
            </p>
          ) : (
            <>
              {bestOffer && priceHistory[bestOffer.url] && (
                <PriceHistorySparkline
                  history={priceHistory[bestOffer.url]}
                  currency={bestOffer.currency}
                  locale={locale}
                  label={t.detail.priceHistoryLabel.replace(
                    "{n}",
                    String(priceHistory[bestOffer.url].length)
                  )}
                />
              )}

              {/* Size selector */}
              <div>
                <p className="font-tagline mb-2 text-sm not-italic text-[#5b5442]">{t.detail.chooseSize}</p>
                <div className="flex flex-wrap gap-2">
                  {sizes.map((size) => (
                    <button
                      key={size}
                      onClick={() => pickSize(size)}
                      className={`flex h-11 w-11 items-center justify-center rounded-full border text-sm font-medium transition-colors ${
                        selectedSize === size
                          ? "border-[#1B3B2B] bg-[#1B3B2B] text-[#F3E9C9]"
                          : "border-[#C9A24B]/30 bg-white text-[#3a3a36] hover:border-[#1B3B2B]/50"
                      }`}
                    >
                      {size}
                    </button>
                  ))}
                </div>
              </div>

              {/* Offers */}
              <div id={OFFERS_SECTION_ID} className="scroll-mt-24">
                <p className="font-tagline mb-3 text-sm not-italic text-[#5b5442]">
                  {selectedSize
                    ? (() => {
                        // Con una sola tienda decía "1 tiendas comparadas".
                        const n = countDistinctRetailers(
                          sortedOffers.filter((o) => o.inStock && shipsHere(o) && matchesSize(o))
                        );
                        return n === 1
                          ? t.detail.storesComparedOne
                          : t.detail.storesCompared.replace("{n}", String(n));
                      })()
                    : t.detail.allSizes}
                </p>
                <p className="mb-3 text-xs text-[#5b5442]">{t.detail.currencyNote}</p>
                {/* La promesa que SÍ podemos cumplir. "Solo camisetas oficiales"
                    sería falso: listamos marketplaces y una tienda de réplicas
                    (ver officialStores.ts). Lo verdadero, y lo que nos separa de
                    las tiendas de réplicas que dominan la búsqueda en español,
                    es decir de cada oferta qué es antes del clic. */}
                <p className="mb-3 text-xs text-[#5b5442]">
                  {t.detail.trustLine}{" "}
                  <Link href="/autenticidad" className="underline underline-offset-2 hover:text-[#1B3B2B]">
                    {t.detail.trustLink}
                  </Link>
                </p>
                {/* El código del fabricante va ahora bajo el H1 (visible y no
                    solo en los datos estructurados: "s08244" posición 8,
                    "893873 euros" posición 6,8 en Search Console). */}

                <div className="flex flex-col gap-3">
                  {/* Las ofertas agotadas (inStock: false) no se muestran --
                      si ya no existe la oferta, no tiene sentido dejarla
                      atenuada en la lista. Las que sí siguen en stock pero
                      no envían al país del usuario se mantienen visibles
                      con el sello "no disponible en {país}" (más abajo),
                      porque ahí sí hay algo real que explicar. */}
                  {sortedOffers.filter((offer) => offer.inStock).length === 0 && (
                    <p className="text-sm text-[#8a8a84]">{t.detail.allSoldOut}</p>
                  )}
                  {showVersion && (
                    <details className="rounded-2xl border border-[#C9A24B]/25 bg-white/40 p-3 text-xs text-[#5b5442]">
                      <summary className="cursor-pointer font-semibold text-[#1B3B2B]">{CONV[locale].versionHelpTitle}</summary>
                      <p className="mt-2 leading-relaxed">{CONV[locale].versionHelp}</p>
                    </details>
                  )}
                  {versionGroups.length
                    ? (() => {
                        let i = 0;
                        return versionGroups.map((g) =>
                          g.offers.length ? (
                            <section key={g.version} className="flex flex-col gap-3">
                              <h2 className="font-card-title mt-2 text-sm uppercase tracking-wide text-[#1B3B2B]">
                                {versionName(g.version)} · {retailerCountText(g.offers, t.product)}
                              </h2>
                              {g.offers.map((o) => renderOfferCard(o, i++))}
                            </section>
                          ) : null,
                        );
                      })()
                    : buyableOffers.map(renderOfferCard)}
                  {elsewhereOffers.length > 0 && (
                    <details className="rounded-2xl border border-[#C9A24B]/25 bg-white/40 p-3">
                      <summary className="cursor-pointer text-xs font-semibold uppercase tracking-wide text-[#675c44]">
                        {t.detail.notAvailableInCountry.replace("{country}", country.name[locale])} ({elsewhereOffers.length})
                      </summary>
                      <div className="mt-3 flex flex-col gap-3">
                        {elsewhereOffers.map((o, i) => renderOfferCard(o, buyableOffers.length + i))}
                      </div>
                    </details>
                  )}
                </div>
              </div>
            </>
          )}

          {/* Agotada o sin envío aquí: alternativas del mismo equipo con
              botón directo, en vez de una lista de enlaces a más fichas. */}
          {buyableOffers.length === 0 && (
            <DirectDeals deals={alternatives} title={CONV[locale].altSoldOut} max={4} surface="alt" />
          )}

          <ReturnCapture productId={product.id} team={{ key: product.teamKey, name: team }} />
        </div>
      </div>

      <HeritageStory productId={product.id} />

      <DiscoveryCarousel
        eyebrow={t.detail.sameTeamEyebrow}
        title={t.detail.sameTeamTitle}
        products={sameTeamProducts}
      />
      <DiscoveryCarousel
        eyebrow={t.detail.sameSizeEyebrow}
        title={t.detail.sameSizeTitle}
        products={sameSizeProducts}
      />

      {reportOpen && (
        <ReportProductModal
          productId={product.id}
          productUrl={typeof window !== "undefined" ? window.location.href : ""}
          onClose={() => setReportOpen(false)}
        />
      )}

      {/* Barra fija inferior en mobile: UN toque va a la mejor tienda, con
          la tienda y el total a la vista (antes llevaba a la comparativa y
          había que tocar otra vez). La comparativa completa sigue abajo. */}
      {bestCta && (
        <StickyBestOfferBar
          hideFrom="lg"
          store={bestCta.storeLabel}
          badge={bestCta.badge}
          total={bestCta.totalText}
          approx={bestCta.approx}
          fromLabel={bestCta.label}
          proof={bestCta.proof}
          goLabel={bestCta.goLabel}
          href={bestCta.href}
          onClick={bestCta.track}
          alt={bestCta.alt}
        />
      )}
    </div>
  );
}
