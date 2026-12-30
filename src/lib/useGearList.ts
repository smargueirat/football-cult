"use client";

import { useCountry } from "@/lib/country/CountryContext";
import type { GearListProps, SlimGearItem } from "@/lib/gearList";
import { shipsAnywhere } from "@/lib/productMeta";
import { useCatalogPool } from "@/lib/useCatalogPool";

/**
 * Las fichas del HTML ya; el listado completo (811 KB gzip en ropa) recién
 * cuando la persona interactúa, y una sola vez por sesión (useCatalogPool).
 * Excepción: si casi ninguna de las primeras envía al país (Latinoamérica), se
 * baja ya; sin eso /ropa salía vacía en Argentina (2026-12-23).
 */
export function useGearList({ initial, url }: GearListProps): SlimGearItem[] {
  const { countryCode } = useCountry();
  const few = initial.filter((p) => shipsAnywhere(p.offers, countryCode)).length < 10;
  return useCatalogPool(initial, url, few).items;
}
