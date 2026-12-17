import dominantColors from "@/data/productDominantColors.json";
import bootDominantColors from "@/data/bootDominantColors.json";
import bootTierData from "@/data/bootTierData.json";
import { classifyColor, type ColorKey } from "@/lib/colorClassify";
import type { BootTier } from "@/lib/bootTier";

// SOLO servidor (y scripts). Color por foto y gama de cada ficha: ~2 MB de
// JSON que antes viajaban en el JavaScript de cada listado (217 KB gzip,
// auditoría 2026-12-17). El buscador los recibe ya pegados a cada ficha
// (catalogSeed.ts: colorKey / tier), así el navegador no carga los mapas.

const DOMINANT_COLORS = dominantColors as Record<string, ColorKey>;
const BOOT_DOMINANT_COLORS = bootDominantColors as Record<string, ColorKey>;
const TIERS = bootTierData as Record<string, { tier: BootTier; horma: string | null }>;

// colorHex es un color "de marca" por EQUIPO (compartido por todas sus
// camisetas), así que filtrar por él da resultados poco finos.
// scripts/catalog-mining/extract_dominant_colors.mjs mira la FOTO real de
// cada producto; solo cae a classifyColor(colorHex) para productos nuevos
// que todavía no pasaron por esa extracción.
export function productColorKey(product: { id: string; colorHex: string }): ColorKey {
  return DOMINANT_COLORS[product.id] ?? classifyColor(product.colorHex);
}

// Botas: mismo análisis de la foto. Sin colorHex de fallback: si una bota no
// está en el mapa, no tiene color clasificado.
export function bootColorKey(bootId: string): ColorKey | null {
  return BOOT_DOMINANT_COLORS[bootId] ?? null;
}

// Gama (Tier 1+ a 4) y horma, de la planilla de referencia del dueño
// (ver bootTier.ts). No cubre todo el catálogo: sin dato, null.
export function bootTierInfo(bootId: string): { tier: BootTier; horma: string | null } | null {
  return TIERS[bootId] ?? null;
}
