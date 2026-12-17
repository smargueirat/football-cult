"use client";

import dynamic from "next/dynamic";
import BackToCatalogLink from "@/components/BackToCatalogLink";
import type { CatalogSeed } from "@/components/SearchExplorer";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import type { ReactNode } from "react";

// A diferencia del home (donde SearchExplorer es una sección más, ver
// LazySearchExplorer.tsx), acá ES el contenido principal de la página --
// no tiene sentido esconderlo detrás de un gate de scroll. dynamic() sin
// ssr:false igual code-splitea el catálogo (~1.1MB) a un chunk propio en
// vez de inflar el bundle de esta página, pero mantiene el SSR (el HTML
// servido ya trae el catálogo real, así que SEO/LCP no se resienten) --
// el `loading` solo se llegaría a ver en una navegación client-side, no
// en la carga inicial con HTML ya renderizado.
const SearchExplorer = dynamic(() => import("@/components/SearchExplorer"), {
  // min-h de una pantalla: el catálogo real mide miles de px y empuja los
  // enlaces de GearHubLinks hacia abajo; sin esta reserva se veían saltar (CLS 0,67).
  loading: () => (
    <div className="min-h-[100svh]">
      <div className="h-16 w-full animate-pulse rounded-2xl bg-[#f6efdd]" />
    </div>
  ),
});

// Antes: grid propio, sin buscador ni filtros -- viable con 71 modelos,
// roto con los ~1740 actuales (pedido explícito del usuario: "hay que
// ponerle todos los filtros a la sección de las botas"). Reusa
// SearchExplorer con forcedSection="boots", el mismo patrón que ya usan
// las páginas de camisetas por categoría (ver CategoryCatalogPage.tsx) --
// da buscador, filtros de marca/talla/color/nivel/precio y el "Ver más"
// paginado gratis, sin mantener una segunda implementación en paralelo.
export default function BotasPageClient({ children, seed, count }: { children?: ReactNode; seed: CatalogSeed; count: number }) {
  const { t } = useLanguage();

  return (
    <div className="mx-auto w-full max-w-[1800px] px-4 py-6 sm:px-8">
      <BackToCatalogLink />
      <h1 className="font-vintage text-2xl text-[#1B3B2B] sm:text-3xl">{t.botas.pageTitle}</h1>
      <p className="mt-1 text-sm text-[#675c44]">
        {t.botas.pageSubtitle.replace("{n}", String(count))}
      </p>
      {children}
      <div className="mt-5">
        <SearchExplorer forcedSection="boots" seed={seed} />
      </div>
    </div>
  );
}
