"use client";

import type { BootProduct } from "@/data/boots";
import type { OfferPriceStats } from "@/lib/priceArchive";
import GearDetailClient from "@/components/GearDetailClient";
import { useLanguage } from "@/lib/i18n/LanguageContext";

// La ficha de botas es la misma que la de equipamiento (GearDetailClient,
// unificadas el 2026-12-18); esto solo le pasa el texto de tallas.
export default function BootDetailClient({ boot, archiveStats }: { boot: BootProduct; archiveStats?: Record<string, OfferPriceStats> }) {
  const { t } = useLanguage();
  return <GearDetailClient item={boot} basePath="botas" sizeLabel={t.botas.sizesEU} archiveStats={archiveStats} />;
}
