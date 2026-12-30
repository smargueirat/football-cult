"use client";

import { useEffect, useLayoutEffect, useRef, useState, type Dispatch, type SetStateAction } from "react";
import { usePathname } from "next/navigation";

// Volver de una ficha (atrás del navegador o "Volver al catálogo", que hace
// router.back()) deja el listado como estaba: filtros, tandas de "Ver más" y
// altura. Entrar por un enlace empieza de cero. En memoria: dura lo que la
// pestaña sin recargar.
let popAt = -Infinity;
if (typeof window !== "undefined") window.addEventListener("popstate", () => (popAt = performance.now()));
const cameBack = () => performance.now() - popAt < 5000;

const kept = new Map<string, unknown>();

// La tarjeta que estaba arriba en pantalla, no solo los píxeles: las que
// quedan fuera de pantalla miden una estimación (content-visibility en
// CatalogCard) y al volver la página no mide lo mismo que al irse.
type Spot = { y: number; href?: string; top: number };
const spots = new Map<string, Spot>();
const cards = () => [...document.querySelectorAll("main a.group[href]")];

function restore(spot: Spot, frames = 12) {
  const card = spot.href ? cards().find((c) => c.getAttribute("href") === spot.href) : undefined;
  window.scrollTo({ top: card ? window.scrollY + card.getBoundingClientRect().top - spot.top : spot.y, behavior: "instant" });
  if (frames) requestAnimationFrame(() => restore(spot, frames - 1));
}

/** useState que recuerda su valor por página cuando se vuelve atrás. */
export function useKept<T>(name: string, initial: T): [T, Dispatch<SetStateAction<T>>] {
  const key = `${usePathname()}|${name}`;
  const [value, setValue] = useState<T>(() => (cameBack() && kept.has(key) ? (kept.get(key) as T) : initial));
  useEffect(() => {
    kept.set(key, value);
  }, [key, value]);
  return [value, setValue];
}

/** Vuelve al mismo lugar cuando el listado ya tiene lo que tenía al irse (`ready`). */
export function useKeepScroll(ready: boolean) {
  const path = usePathname();
  const target = useRef<Spot | null>(null);
  // useLayoutEffect: su limpieza corre antes de que Next suba la página
  // nueva al inicio. Con useEffect se guardaba siempre 0 (revisión 2026-12-30).
  useLayoutEffect(() => {
    const spot = spots.get(path);
    if (cameBack() && spot?.y) target.current = spot;
    return () => {
      const card = window.scrollY ? cards().find((c) => c.getBoundingClientRect().bottom > 120) : undefined;
      spots.set(path, { y: window.scrollY, href: card?.getAttribute("href") ?? undefined, top: card?.getBoundingClientRect().top ?? 0 });
    };
  }, [path]);
  useEffect(() => {
    if (!ready || !target.current) return;
    const spot = target.current;
    target.current = null;
    requestAnimationFrame(() => restore(spot));
  }, [ready]);
}
