"use client";

import Link from "@/lib/i18n/LocaleLink";
import { useEffect, useRef, useState, type ReactNode, type Ref } from "react";
import CardGo from "./CardGo";
import ApproxPrice from "./ApproxPrice";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { useFavorites } from "@/lib/favorites/FavoritesContext";
import { useCompare } from "@/lib/compare/CompareContext";
import { getDisplaySrc, prefetchDetailPhoto } from "@/lib/images";
import type { GoKind } from "@/lib/go";
import type { OfferCurrencyCode } from "@/lib/offerMoney";

// La ÚNICA tarjeta de los listados de cliente: camisetas, botas, equipamiento
// y entradas (auditoría 12-17, "1 card"). Cada sección solo arma sus datos
// (ProductCard, BootCard, GearCard, TicketCard) y esta pinta lo de todas:
// foto con su hueco reservado, chapas arriba a la izquierda, precio abajo a la
// derecha, favorito y comparar, título, línea de datos y botón a la tienda.
// Las tarjetas de servidor (DealCard, JerseyGrid de los hubs) quedan aparte a
// propósito: sin estado ni JS, para que un listado de 200 fichas no pese 863 KB.
//
// Inclinación 3D: la que se pidió para las camisetas, ahora en todas. Se
// escribe directo en el estilo del elemento, sin estado de React: antes cada
// movimiento del mouse volvía a renderizar la tarjeta entera.

const MAX_TILT_DEG = 9;
const REST_SHADOW = "0 14px 28px -10px rgba(43, 32, 10, 0.45)";

export interface CardPrice {
  total: string;
  /** Precio anterior tachado (bajada verificada). */
  before?: string;
  /** "Desde": el precio varía por talla, o el envío no está medido. */
  from?: boolean;
  amount: number;
  currency: OfferCurrencyCode;
  /** "Envío incl." / "Envío no incluido"; sin texto, no se pinta. */
  shippingNote?: string;
}

export default function CatalogCard({
  href,
  photo,
  alt,
  background = "linear-gradient(135deg, #fffdf8, #C9A24B22, #1B3B2B11)",
  skeleton,
  placeholder,
  priority = false,
  badges,
  price,
  favoriteId,
  compareStore,
  title,
  info,
  go,
  linkRef,
}: {
  href: string;
  photo?: string;
  alt: string;
  background?: string;
  /** Silueta mientras carga la foto (camiseta, bota); por defecto un bloque suave. */
  skeleton?: ReactNode;
  /** Sin foto: dibujo de la camiseta. */
  placeholder?: ReactNode;
  priority?: boolean;
  badges: ReactNode;
  price?: CardPrice;
  favoriteId: string;
  /** Tienda con la que se compara; sin ella no hay botón de comparar. */
  compareStore?: string;
  title: string;
  info: ReactNode;
  go?: { kind: GoKind; offer: { store: string; url?: string; h?: string; currency: string }; total: number };
  linkRef?: Ref<HTMLAnchorElement>;
}) {
  const { t } = useLanguage();
  const { isFavorite, toggleFavorite } = useFavorites();
  const { isComparing, toggleCompare, maxReached } = useCompare();
  const favorite = isFavorite(favoriteId);
  const comparing = compareStore ? isComparing(favoriteId, compareStore) : false;

  const [imageLoaded, setImageLoaded] = useState(false);
  const imgRef = useRef<HTMLImageElement>(null);
  // Foto ya en caché: el "load" puede dispararse antes de que React enganche onLoad.
  useEffect(() => {
    if (imgRef.current?.complete) setImageLoaded(true);
  }, [photo]);

  const tiltRef = useRef<HTMLDivElement>(null);
  function tilt(e: React.MouseEvent<HTMLAnchorElement>) {
    const el = tiltRef.current;
    if (!el || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const r = e.currentTarget.getBoundingClientRect();
    const x = -((e.clientY - r.top) / r.height - 0.5) * MAX_TILT_DEG;
    const y = ((e.clientX - r.left) / r.width - 0.5) * MAX_TILT_DEG;
    el.style.transform = `perspective(900px) rotateX(${x}deg) rotateY(${y}deg) scale3d(1.02, 1.02, 1.02)`;
    el.style.boxShadow = `${-y * 1.8}px ${22 - x * 1.2}px 38px -10px rgba(43, 32, 10, 0.55), ${-y * 0.6}px ${8 - x * 0.4}px 14px -6px rgba(43, 32, 10, 0.35)`;
    // will-change solo mientras se inclina: fijo, reservaría una capa GPU por tarjeta montada.
    el.style.willChange = "transform";
  }
  function untilt() {
    const el = tiltRef.current;
    if (!el) return;
    el.style.transform = "";
    el.style.boxShadow = REST_SHADOW;
    el.style.willChange = "auto";
  }

  // Adelanta la foto en el tamaño de la ficha al entrar el mouse o al TOCAR
  // (no al arrancar un scroll: cada swipe bajaba 3 fotos de más).
  const prefetched = useRef(false);
  function prefetch() {
    if (prefetched.current || !photo) return;
    prefetched.current = true;
    prefetchDetailPhoto(photo);
  }
  const touchStart = useRef<{ x: number; y: number } | null>(null);

  const z = { transform: "translateZ(40px)" };
  return (
    <div className="flex h-full flex-col">
      <Link
        ref={linkRef}
        href={href}
        onMouseMove={tilt}
        onMouseLeave={untilt}
        onMouseEnter={prefetch}
        onTouchStart={(e) => (touchStart.current = { x: e.touches[0].clientX, y: e.touches[0].clientY })}
        onTouchEnd={(e) => {
          const s = touchStart.current;
          touchStart.current = null;
          const p = e.changedTouches[0];
          if (s && Math.abs(p.clientX - s.x) < 10 && Math.abs(p.clientY - s.y) < 10) prefetch();
        }}
        // content-visibility: "Ver más" nunca desmonta tarjetas; el navegador
        // se salta las que están lejos de la pantalla.
        className="group relative flex flex-1 flex-col overflow-hidden rounded-2xl border border-[#C9A24B]/35 bg-gradient-to-b from-[#fffdf8] to-[#f6efdd] [content-visibility:auto] [contain-intrinsic-size:auto_300px_auto_420px]"
      >
        {/* La inclinación vive en este div y no en el <a>: un transform vivo
            sobre el enlace rompe "abrir en pestaña nueva" en varios navegadores. */}
        <div
          ref={tiltRef}
          style={{ transformStyle: "preserve-3d", boxShadow: REST_SHADOW }}
          className="flex h-full flex-col transition-[transform,box-shadow] duration-150 ease-out"
        >
          <div className="relative flex aspect-[4/5] items-center justify-center overflow-hidden p-2.5 sm:p-4 lg:p-6" style={{ background }}>
            {photo ? (
              <>
                {!imageLoaded && (skeleton ?? <div className="absolute inset-0 h-full w-full animate-pulse bg-[#C9A24B]/10" />)}
                {/* <img> con srcSet real: el celular baja ~260 px, no 500. */}
                <img
                  ref={imgRef}
                  src={getDisplaySrc(photo, 500)}
                  srcSet={`${getDisplaySrc(photo, 260)} 260w, ${getDisplaySrc(photo, 420)} 420w, ${getDisplaySrc(photo, 600)} 600w`}
                  sizes="(max-width: 640px) 45vw, (max-width: 1024px) 30vw, 22vw"
                  alt={alt}
                  loading={priority ? "eager" : "lazy"}
                  fetchPriority={priority ? "high" : "auto"}
                  decoding="async"
                  onLoad={() => setImageLoaded(true)}
                  onError={() => setImageLoaded(true)}
                  className={`absolute inset-0 h-full w-full object-contain drop-shadow-sm ${imageLoaded ? "photo-settle-in" : "opacity-0"}`}
                />
              </>
            ) : (
              placeholder
            )}

            <span className="absolute left-3 right-11 top-3 flex flex-col items-start gap-1 sm:right-14" style={{ transform: "translateZ(36px)" }}>
              {badges}
            </span>

            {price && (
              <div
                title={t.detail.currencyNote}
                className="shadow-vintage-md absolute bottom-3 right-3 flex flex-col items-end gap-0.5 rounded-2xl border border-[#8a6a1f]/40 bg-gradient-to-br from-[#F3D889] to-[#B8923F] px-2 py-1 text-[#2A2410] sm:px-3 sm:py-1.5"
                style={z}
              >
                {price.before && <span className="text-[9px] leading-none line-through opacity-60 sm:text-[10px]">{price.before}</span>}
                <span className="text-xs font-semibold sm:text-sm">
                  {price.from ? `${t.botas.from} ` : ""}
                  {price.total}
                </span>
                <ApproxPrice amount={price.amount} currency={price.currency} className="text-[9px] leading-none opacity-80 sm:text-[10px]" />
                {price.shippingNote && (
                  <span className="text-[8px] font-medium uppercase leading-none opacity-70 sm:text-[9px]">{price.shippingNote}</span>
                )}
              </div>
            )}

            <button
              onClick={(e) => {
                e.preventDefault();
                e.stopPropagation();
                toggleFavorite(favoriteId);
              }}
              aria-label={t.nav.favorites}
              style={z}
              className="shadow-vintage-sm absolute right-2 top-2 flex h-8 w-8 items-center justify-center rounded-full bg-white/80 text-[#B45309] backdrop-blur-md transition-transform hover:scale-110 active:scale-90 sm:h-11 sm:w-11"
            >
              <svg className="h-3.5 w-3.5 sm:h-4 sm:w-4" viewBox="0 0 24 24" fill={favorite ? "currentColor" : "none"} stroke="currentColor" strokeWidth="2">
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  d="M4.318 6.318a4.5 4.5 0 016.364 0L12 7.636l1.318-1.318a4.5 4.5 0 116.364 6.364L12 21l-7.682-8.318a4.5 4.5 0 010-6.364z"
                />
              </svg>
            </button>

            {compareStore && (
              <button
                onClick={(e) => {
                  e.preventDefault();
                  e.stopPropagation();
                  toggleCompare(favoriteId, compareStore);
                }}
                disabled={!comparing && maxReached}
                aria-label={comparing ? t.compare.remove : t.compare.add}
                title={!comparing && maxReached ? t.compare.maxReached : undefined}
                style={z}
                className={`shadow-vintage-sm absolute right-2 top-11 flex h-8 w-8 items-center justify-center rounded-full backdrop-blur-md transition-transform hover:scale-110 active:scale-90 disabled:cursor-not-allowed disabled:opacity-40 disabled:hover:scale-100 sm:top-14 sm:h-11 sm:w-11 ${
                  comparing ? "bg-[#1B3B2B] text-[#F3E9C9]" : "bg-white/80 text-[#1B3B2B]"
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
            <h3 className="font-card-title text-xs leading-snug text-[#1a1a1a] sm:text-lg">{title}</h3>
            {info}
          </div>
        </div>
      </Link>
      {go && <CardGo kind={go.kind} productId={favoriteId} offer={go.offer} total={go.total} />}
    </div>
  );
}

/** Chapa de la pila de arriba a la izquierda. */
export function CardBadge({ children, tone = "plaque" }: { children: ReactNode; tone?: "plaque" | "drop" | "kids" | "women" | "player" }) {
  const cls = {
    plaque: "vintage-plaque rounded",
    drop: "shadow-vintage-sm rounded-full bg-[#B45309] text-white",
    kids: "rounded bg-[#1F6F4C] text-white shadow-vintage-sm",
    women: "rounded bg-[#DB2777] text-white shadow-vintage-sm",
    player: "rounded bg-[#1B3B2B] text-[#F3E9C9] shadow-vintage-sm",
  }[tone];
  return <span className={`${cls} px-2 py-0.5 text-[10px] font-semibold uppercase leading-snug tracking-wider`}>{children}</span>;
}
