"use client";

import { useEffect, useState } from "react";

// Catálogo completo de SearchExplorer (ver catalogSeed.ts): el HTML trae las
// primeras fichas; el resto se pide la primera vez que la persona toca,
// teclea o enfoca algo (buscar, filtrar, "ver más" empiezan así), o de
// entrada si ya llega con filtros puestos. Una sola descarga por sesión:
// al navegar a otra página del catálogo se reusa.
const cache = new Map<string, unknown[]>();
const inflight = new Map<string, Promise<unknown[]>>();

function load(url: string): Promise<unknown[]> {
  let p = inflight.get(url);
  if (!p) {
    p = fetch(url)
      .then((r) => (r.ok ? r.json() : Promise.reject(r.status)))
      .then((all: unknown[]) => {
        cache.set(url, all);
        return all;
      });
    p.catch(() => inflight.delete(url)); // sin red queda lo del HTML; se reintenta al próximo toque
    inflight.set(url, p);
  }
  return p;
}

export function useCatalogPool<T>(initial: T[], url: string | undefined, eager: boolean): { items: T[]; full: boolean } {
  const [items, setItems] = useState<T[] | null>(() => (url ? ((cache.get(url) as T[] | undefined) ?? null) : null));
  useEffect(() => {
    if (!url || items) return;
    let live = true;
    const events = ["pointerdown", "keydown", "focusin"] as const;
    const go = () => {
      events.forEach((e) => window.removeEventListener(e, go, true));
      load(url)
        .then((all) => live && setItems(all as T[]))
        .catch(() => {});
    };
    // Ya pedido (el país cambió con la descarga en curso) o llega con ?q=: también de entrada.
    if (eager || inflight.has(url) || new URLSearchParams(window.location.search).get("q")) go();
    else events.forEach((e) => window.addEventListener(e, go, { capture: true, passive: true }));
    return () => {
      live = false;
      events.forEach((e) => window.removeEventListener(e, go, true));
    };
  }, [url, items, eager]);
  return url ? { items: items ?? initial, full: !!items } : { items: initial, full: true };
}
