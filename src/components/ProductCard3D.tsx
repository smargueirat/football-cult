"use client";

import Link from "@/lib/i18n/LocaleLink";
import CardGo from "./CardGo";
import { useEffect, useRef, useState, useMemo } from "react";
import type { Product } from "@/data/products";
import {
  SIZES,
  availableSizesForCountry,
  displayTitleForCountry,
  getAgeGroup,
  isPriceDropped,
  offerShipsTo,
  priceDropPercent,
  teamNames,
  kitTypeName,
  isVintageRetro,
} from "@/lib/productMeta";
import { formatOfferMoney, offerTotalInEUR, previousOfferTotal } from "@/lib/offerMoney";
import ApproxPrice from "@/components/ApproxPrice";
import { isComparableStore, mainPhoto } from "@/lib/officialStores";
import { variantKey } from "@/lib/jerseyVersion";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { useFavorites } from "@/lib/favorites/FavoritesContext";
import { useCountry } from "@/lib/country/CountryContext";
import { getDisplaySrc, prefetchDetailPhoto } from "@/lib/images";
import { useBestOfferForCountry } from "@/lib/useBestOfferForCountry";
import { useInView } from "@/lib/useInView";
import { useCompare } from "@/lib/compare/CompareContext";
import JerseyIcon from "./JerseyIcon";
import JerseySkeleton from "./JerseySkeleton";

import { bestPerRetailer, countDistinctRetailers, retailerCountText } from "@/lib/retailerFamily";
const MAX_TILT_DEG = 9;

// Variante experimental: misma tarjeta de siempre, pero con inclinación
// 3D real que sigue al mouse (rotateX/rotateY calculados según dónde
// está el cursor sobre la tarjeta) en vez de un brillo/luz sobre la
// foto -- exactamente lo que se pidió sacar en la versión anterior.
// Nada de esto se mueve si el usuario prefiere movimiento reducido.
export default function ProductCard3D({
  product,
  priority = false,
}: {
  product: Product;
  priority?: boolean;
}) {
  const { locale, t } = useLanguage();
  const { isFavorite, toggleFavorite } = useFavorites();
  const { isComparing, toggleCompare, maxReached } = useCompare();
  const { countryCode } = useCountry();
  const favorite = isFavorite(product.id);
  // cardRef se declara acá arriba (en vez de más abajo, donde vivía
  // antes junto al resto del efecto de inclinación 3D) para poder
  // pasárselo a useInView antes de llamar a useBestOfferForCountry --
  // mismo cardRef de siempre, ahora hace doble uso. Ver el comentario
  // largo en useBestOfferForCountry.ts para el bug real que esto
  // resuelve (14 pedidos en vivo a eBay simultáneos, medido en el home).
  const cardRef = useRef<HTMLAnchorElement>(null);
  const inView = useInView(cardRef);
  const { offer: best, total: bestTotal, shippingUnknown: noShipping } = useBestOfferForCountry(product, countryCode, inView);
  // Tiendas DISTINTAS, no ofertas: FootStoreES + FootStoreFR es una sola.
  const liveOffers = product.offers.filter(
    (o) => o.inStock && offerShipsTo(o.store, countryCode)
  );
  // Ahorro de la tarjeta: la diferencia entre la más barata y la más cara
  // de la MISMA variante (versión y manga) y solo entre minoristas
  // oficiales -- exactamente el mismo filtro que la ficha. Sin él, la
  // tarjeta anunciaría ahorros comparando una réplica contra una camiseta
  // oficial, que es el error que hubo que corregir en la ficha el
  // 2026-09-24. Si no hay 2 tiendas comparables, no se promete nada.
  const cardSaving = useMemo(() => {
    const usable = product.offers.filter(
      (o) => o.inStock && offerShipsTo(o.store, countryCode) && isComparableStore(o.store)
    );
    if (usable.length < 2) return null;
    const groups = new Map<string, typeof usable>();
    for (const o of usable) {
      const k = variantKey(o, isVintageRetro(product));
      groups.set(k, [...(groups.get(k) ?? []), o]);
    }
    const main = [...groups.values()].sort(
      (a, b) => countDistinctRetailers(b) - countDistinctRetailers(a)
    )[0];
    if (!main || countDistinctRetailers(main) < 2) return null;
    // Una cifra por tienda (la más barata de cada una): el ahorro es entre
    // minoristas, no entre los espejos regionales de uno mismo.
    const totals = bestPerRetailer(main, (a, b) => offerTotalInEUR(a) < offerTotalInEUR(b))
      .map((o) => offerTotalInEUR(o))
      .sort((a, b) => a - b);
    const lo = totals[0];
    const hi = totals[totals.length - 1];
    if (hi <= 0 || hi - lo < 1) return null;
    return { stores: countDistinctRetailers(main), pct: Math.round(((hi - lo) / hi) * 100) };
  }, [product, countryCode]);
  const sizes = availableSizesForCountry(product, countryCode);
  const sizeRange =
    sizes.length > 0
      ? sizes[0] === sizes[sizes.length - 1]
        ? sizes[0]
        : `${sizes[0]}–${sizes[sizes.length - 1]}`
      : SIZES[0];
  const team = teamNames[product.teamKey][locale];
  const type = kitTypeName(product, locale);
  const ageGroup = getAgeGroup(product);
  const isKids = ageGroup === "kids";
  const isWomen = ageGroup === "women";
  const displayName = displayTitleForCountry(product, countryCode, locale) ?? `${team} ${type}`;
  const photo = mainPhoto(best, product.offers);
  const [imageLoaded, setImageLoaded] = useState(false);
  const imgRef = useRef<HTMLImageElement>(null);
  useEffect(() => {
    if (imgRef.current?.complete) {
      setImageLoaded(true);
    }
  }, [photo]);

  const reducedMotion = useRef(false);
  const [tilt, setTilt] = useState({ x: 0, y: 0 });
  const [tilting, setTilting] = useState(false);

  useEffect(() => {
    reducedMotion.current = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  }, []);

  function handleMouseMove(e: React.MouseEvent<HTMLAnchorElement>) {
    if (reducedMotion.current || !cardRef.current) return;
    const rect = cardRef.current.getBoundingClientRect();
    const px = (e.clientX - rect.left) / rect.width - 0.5;
    const py = (e.clientY - rect.top) / rect.height - 0.5;
    setTilt({ x: -py * MAX_TILT_DEG, y: px * MAX_TILT_DEG });
    setTilting(true);
  }

  function handleMouseLeave() {
    setTilt({ x: 0, y: 0 });
    setTilting(false);
  }

  // Adelanta la descarga de la foto en el tamaño que pide la ficha de
  // la camiseta (bien distinto del tamaño de la card) apenas el dedo
  // toca la card en celular, o el mouse entra en desktop -- para cuando
  // termina de cargar la página siguiente, la foto ya está lista.
  const prefetched = useRef(false);
  function handlePrefetchPhoto() {
    if (prefetched.current) return;
    prefetched.current = true;
    prefetchDetailPhoto(photo);
  }

  // Bug real: touchstart dispara con el simple contacto del dedo, sea
  // tap o el arranque de un scroll -- con onTouchStart directo, CADA
  // swipe en el celular disparaba 3 descargas de más (foto en 500/800/
  // 1200w) por la primera card que el dedo tocaba, compitiendo por
  // ancho de banda justo con las fotos que sí hacen falta para pintar
  // lo que entra en pantalla. Ahora se compara la posición al soltar
  // contra la de apoyar el dedo -- si se movió poco, fue un tap real
  // (o el inicio de una navegación), no un scroll.
  const touchStartPos = useRef<{ x: number; y: number } | null>(null);
  function handleTouchStart(e: React.TouchEvent<HTMLAnchorElement>) {
    const touch = e.touches[0];
    touchStartPos.current = { x: touch.clientX, y: touch.clientY };
  }
  function handleTouchEnd(e: React.TouchEvent<HTMLAnchorElement>) {
    const start = touchStartPos.current;
    touchStartPos.current = null;
    if (!start) return;
    const touch = e.changedTouches[0];
    if (Math.abs(touch.clientX - start.x) < 10 && Math.abs(touch.clientY - start.y) < 10) {
      handlePrefetchPhoto();
    }
  }

  // content-visibility:auto -- "Ver más" solo agrega cards, nunca las
  // desmonta, así que después de varias páginas hay cientos montadas a
  // la vez. Esto le dice al navegador que se salte layout/paint de las
  // que están lejos del viewport (nativo, sin librería de virtualización).
  // contain-intrinsic-size con "auto" en vez de un ancho fijo: el
  // navegador recuerda el tamaño real que cada card pintó la última vez
  // (varía por breakpoint/columnas del grid) en vez de forzar un ancho
  // inventado mientras está fuera de pantalla.
  return (
    <div className="flex h-full flex-col">
    <Link
      ref={cardRef}
      href={`/camiseta/${product.id}`}
      onMouseMove={handleMouseMove}
      onMouseLeave={handleMouseLeave}
      onMouseEnter={handlePrefetchPhoto}
      onTouchStart={handleTouchStart}
      onTouchEnd={handleTouchEnd}
      className="group relative flex flex-1 flex-col overflow-hidden rounded-2xl border border-[#C9A24B]/35 bg-gradient-to-b from-[#fffdf8] to-[#f6efdd] [content-visibility:auto] [contain-intrinsic-size:auto_300px_auto_420px]"
    >
      {/* El tilt 3D vive en este div interno, no en el <a> de arriba --
          un transform en vivo (que cambia en cada mousemove) puesto
          directo sobre el link rompe el menú nativo de "abrir en pestaña
          nueva"/clic derecho en varios navegadores (bug real reportado).
          El <a> queda sin transform propio: siempre un link normal. */}
      <div
        style={{
          transform: `perspective(900px) rotateX(${tilt.x}deg) rotateY(${tilt.y}deg) ${
            tilting ? "scale3d(1.02, 1.02, 1.02)" : "scale3d(1, 1, 1)"
          }`,
          transformStyle: "preserve-3d",
          // will-change solo mientras se está inclinando la card, no
          // siempre -- dejarlo prendido de forma estática (como estaba
          // antes, vía clase de Tailwind) fuerza al navegador a reservarle
          // una capa GPU propia a CADA card montada. "Ver más" nunca
          // desmonta, así que tras varias páginas eran cientos de capas
          // vivas a la vez -- justo lo que se siente como scroll pesado y
          // fotos lentas en cuanto el catálogo crece.
          willChange: tilting ? "transform" : "auto",
          boxShadow: tilting
            ? `${-tilt.y * 1.8}px ${22 - tilt.x * 1.2}px 38px -10px rgba(43, 32, 10, 0.55), ${-tilt.y * 0.6}px ${8 - tilt.x * 0.4}px 14px -6px rgba(43, 32, 10, 0.35)`
            : "0 14px 28px -10px rgba(43, 32, 10, 0.45)",
        }}
        className="flex h-full flex-col transition-[transform,box-shadow] duration-150 ease-out"
      >
      <div
        className="relative flex aspect-[4/5] items-center justify-center overflow-hidden p-2.5 sm:p-4 lg:p-6"
        style={{
          background: `linear-gradient(135deg, #fffdf8, ${product.colorHex}33, ${product.colorHexSecondary}22)`,
        }}
      >
        {photo ? (
          <>
            {!imageLoaded && (
              <JerseySkeleton className="absolute inset-0 h-full w-full" />
            )}
            <img
              ref={imgRef}
              src={getDisplaySrc(photo, 500)}
              srcSet={`${getDisplaySrc(photo, 260)} 260w, ${getDisplaySrc(photo, 420)} 420w, ${getDisplaySrc(photo, 600)} 600w`}
              sizes="(max-width: 640px) 45vw, (max-width: 1024px) 30vw, 22vw"
              alt={displayName}
              loading={priority ? "eager" : "lazy"}
              fetchPriority={priority ? "high" : "auto"}
              decoding="async"
              onLoad={() => setImageLoaded(true)}
              onError={() => setImageLoaded(true)}
              className={`absolute inset-0 h-full w-full object-contain drop-shadow-sm ${
                imageLoaded ? "photo-settle-in" : "opacity-0"
              }`}
            />
          </>
        ) : (
          <JerseyIcon
            className="h-2/3 w-2/3 drop-shadow-sm"
            primary={product.colorHex}
            secondary={product.colorHexSecondary}
            pattern={product.jerseyPattern}
          />
        )}

        <span
          className="absolute left-3 top-3 flex flex-col items-start gap-1"
          style={{ transform: "translateZ(36px)" }}
        >
          <span className="vintage-plaque rounded px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wider">
            {product.season}
          </span>
          {isKids && (
            <span className="rounded px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wider text-white shadow-vintage-sm" style={{ backgroundColor: "#1F6F4C" }}>
              {t.search.ageGroupKids}
            </span>
          )}
          {isWomen && (
            <span className="rounded px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wider text-white shadow-vintage-sm" style={{ backgroundColor: "#DB2777" }}>
              {t.search.ageGroupWomen}
            </span>
          )}
          {/* Misma pila de arriba-a-la-izquierda que el resto de los
              badges -- vivía abajo-a-la-izquierda, compitiendo por
              espacio con el recuadro de precio (abajo-a-la-derecha) en
              cards angostas (ver ProductCard.tsx, mismo fix). */}
          {best && isPriceDropped(best) && (
            <span className="shadow-vintage-sm rounded-full bg-[#B45309] px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-white">
              {t.priceDrop.badge.replace("{n}", String(priceDropPercent(best)))}
            </span>
          )}
        </span>

        {/* Recuadro de precio y los dos botones circulares (favorito,
            comparar) más chicos en celular -- pedido explícito del
            usuario: tapaban bastante foto en una card angosta. Vuelven
            al tamaño de siempre desde sm+. */}
        {best && (
          <div
            title={t.detail.currencyNote}
            className="shadow-vintage-md absolute bottom-3 right-3 flex flex-col items-end gap-0.5 rounded-2xl border border-[#8a6a1f]/40 bg-gradient-to-br from-[#F3D889] to-[#B8923F] px-2 py-1 text-[#2A2410] sm:px-3 sm:py-1.5"
            style={{ transform: "translateZ(40px)" }}
          >
            {isPriceDropped(best) && (
              <span className="text-[9px] leading-none line-through opacity-60 sm:text-[10px]">
                {formatOfferMoney(previousOfferTotal(best, bestTotal), best.currency, locale)}
              </span>
            )}
            <span className="text-xs font-semibold sm:text-sm">
              {formatOfferMoney(bestTotal, best.currency, locale)}
            </span>
            <ApproxPrice amount={bestTotal} currency={best.currency} className="text-[9px] leading-none opacity-80 sm:text-[10px]" />
            {(noShipping || bestTotal > best.price) && (
              <span className="text-[8px] font-medium uppercase leading-none opacity-70 sm:text-[9px]">
                {noShipping ? t.product.shippingNotIncluded : t.product.shippingIncluded}
              </span>
            )}
          </div>
        )}

        <button
          onClick={(e) => {
            e.preventDefault();
            e.stopPropagation();
            toggleFavorite(product.id);
          }}
          aria-label={t.nav.favorites}
          style={{ transform: "translateZ(40px)" }}
          className="shadow-vintage-sm absolute right-2 top-2 flex h-8 w-8 items-center justify-center rounded-full bg-white/80 text-[#B45309] backdrop-blur-md transition-transform hover:scale-110 active:scale-90 sm:h-11 sm:w-11"
        >
          <svg
            className="h-3.5 w-3.5 sm:h-4 sm:w-4"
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

        {/* Antes el comparador solo se podía activar desde adentro de la
            ficha de cada camiseta -- pedido explícito de subirlo también acá,
            para armar la comparación mientras se navega el catálogo sin
            tener que entrar a cada una. Usa la misma oferta (best.store)
            que ya se muestra en la card, para que "comparar esto" sea
            inequívoco. */}
        {best && (
          <button
            onClick={(e) => {
              e.preventDefault();
              e.stopPropagation();
              toggleCompare(product.id, best.store);
            }}
            disabled={!isComparing(product.id, best.store) && maxReached}
            aria-label={isComparing(product.id, best.store) ? t.compare.remove : t.compare.add}
            title={!isComparing(product.id, best.store) && maxReached ? t.compare.maxReached : undefined}
            style={{ transform: "translateZ(40px)" }}
            className={`shadow-vintage-sm absolute right-2 top-11 flex h-8 w-8 items-center justify-center rounded-full backdrop-blur-md transition-transform hover:scale-110 active:scale-90 disabled:cursor-not-allowed disabled:opacity-40 disabled:hover:scale-100 sm:top-14 sm:h-11 sm:w-11 ${
              isComparing(product.id, best.store)
                ? "bg-[#1B3B2B] text-[#F3E9C9]"
                : "bg-white/80 text-[#1B3B2B]"
            }`}
          >
            <svg className="h-3.5 w-3.5 sm:h-4 sm:w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth="2">
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                d="M9 17V7m0 10a2 2 0 01-2 2H5a2 2 0 01-2-2V7a2 2 0 012-2h2a2 2 0 012 2m0 10a2 2 0 002 2h2a2 2 0 002-2V7a2 2 0 00-2-2h-2a2 2 0 00-2 2"
              />
            </svg>
          </button>
        )}
      </div>

      <div className="vintage-divider" />

      <div className="flex flex-col gap-0.5 px-2 py-1.5 sm:p-4">
        <h3 className="font-card-title text-xs leading-snug text-[#1a1a1a] sm:text-lg">
          {displayName}
        </h3>
        {best ? (
          <>
            {/* "Compara en N tiendas" pasa de texto gris diminuto a ficha
                con borde: es la única señal de que acá hay algo que la
                tienda suelta no da. El ahorro va al lado cuando existe. */}
            <div className="mt-1 flex flex-wrap items-center gap-1.5">
              {cardSaving && (
                <span className="font-card-title rounded-full border border-[#1B3B2B]/30 bg-[#1B3B2B]/10 px-2 py-0.5 text-[10px] tracking-wide text-[#1B3B2B] sm:text-[11px]">
                  {t.product.cardCompare.replace("{n}", String(cardSaving.stores))}
                </span>
              )}
              {cardSaving && cardSaving.pct >= 5 && (
                <span className="font-card-title rounded-full bg-[#1B3B2B] px-2 py-0.5 text-[10px] tracking-wide text-[#F3E9C9] sm:text-[11px]">
                  {t.product.cardSaving.replace("{pct}", String(cardSaving.pct))}
                </span>
              )}
            </div>
            <p className="mt-1 text-[10px] text-[#675c44] sm:text-xs">
              {!cardSaving && `${retailerCountText(liveOffers, t.product)} · `}
              {t.product.sizesRange.replace("{range}", sizeRange)}
            </p>
          </>
        ) : (
          <p className="text-[10px] text-[#675c44] sm:text-xs">{t.countryPanel.notAvailable}</p>
        )}
      </div>
      </div>
    </Link>
    {best && <CardGo kind="j" productId={product.id} offer={best} total={bestTotal} />}
    </div>
  );
}
