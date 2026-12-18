"use client";

import { useEffect, useState } from "react";
import type { Product } from "@/data/products";
import type { BootProduct } from "@/data/boots";
import type { GloveProduct } from "@/data/gloves";
import type { BallProduct } from "@/data/balls";
import type { TicketProduct } from "@/data/tickets";
import type { ApparelProduct } from "@/data/apparel";

export type CatalogItem =
  | { kind: "jersey"; product: Product }
  | { kind: "boot"; boot: BootProduct }
  | { kind: "glove"; glove: GloveProduct }
  | { kind: "ball"; ball: BallProduct }
  | { kind: "ticket"; ticket: TicketProduct }
  | { kind: "apparel"; apparel: ApparelProduct };

/**
 * Las fichas de estos ids, pedidas al servidor (/api/items) en vez de cargar
 * los catálogos en el navegador. null mientras llega la primera respuesta; al
 * cambiar la lista se siguen mostrando las que ya estaban hasta que llega la nueva.
 */
export function useItems(ids: readonly string[]): Record<string, CatalogItem> | null {
  const key = JSON.stringify(ids);
  const [items, setItems] = useState<Record<string, CatalogItem> | null>(null);
  useEffect(() => {
    const list = JSON.parse(key) as string[];
    if (list.length === 0) return;
    let cancelled = false;
    fetch("/api/items", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ ids: list }) })
      .then((r) => (r.ok ? r.json() : {}))
      .catch(() => ({}))
      .then((data: Record<string, CatalogItem>) => {
        if (!cancelled) setItems(data);
      });
    return () => {
      cancelled = true;
    };
  }, [key]);
  return ids.length === 0 ? {} : items;
}
