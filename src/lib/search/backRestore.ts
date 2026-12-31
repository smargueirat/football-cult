"use client";

import { useEffect, useLayoutEffect, useRef, useState, type Dispatch, type SetStateAction } from "react";
import { usePathname } from "next/navigation";

// Volver de una ficha (atrás del navegador o "Volver al catálogo", que hace
// router.back()) deja el listado como estaba: filtros, tandas de "Ver más" y
// altura. Entrar por un enlace empieza de cero. En memoria: dura lo que la
// pestaña sin recargar.
let popAt = -Infinity;
let onLatePop: (() => void) | null = null;
// En Botas la página se monta ANTES de que llegue popstate (medido 2026-12-30: 20 ms):
// el aviso "navigate" del navegador sí llega primero. popstate queda para los que no lo tienen.
if (typeof window !== "undefined") {
  const mark = () => {
    popAt = performance.now();
    onLatePop?.();
  };
  window.addEventListener("popstate", mark, true);
  const nav = (window as { navigation?: EventTarget }).navigation;
  nav?.addEventListener("navigate", (e) => (e as Event & { navigationType?: string }).navigationType === "traverse" && mark());
}
const cameBack = () => performance.now() - popAt < 5000;

const kept = new Map<string, unknown>();

// La tarjeta tocada (o la de arriba en pantalla), no solo los píxeles: las que
// quedan fuera de pantalla miden una estimación (content-visibility en
// CatalogCard) y al volver la página no mide lo mismo que al irse.
type Spot = { y: number; href?: string; top: number };
const spots = new Map<string, Spot>();
const cards = () => [...document.querySelectorAll("main a.group[href]")];

// Espera a que la tarjeta exista (el catálogo completo puede tardar en llegar) y
// la sostiene 12 cuadros mientras se acomodan las alturas. Si la persona ya
// está desplazándose, no le pelea.
function restore(spot: Spot) {
  let frames = 12;
  let stop = false;
  const cancel = () => (stop = true);
  const events = ["wheel", "touchstart", "keydown", "pointerdown"] as const;
  events.forEach((e) => window.addEventListener(e, cancel, { passive: true, once: true }));
  const until = performance.now() + 3000;
  const step = () => {
    const card = spot.href ? cards().find((c) => c.getAttribute("href") === spot.href) : undefined;
    if (!stop) window.scrollTo({ top: card ? window.scrollY + card.getBoundingClientRect().top - spot.top : spot.y, behavior: "instant" });
    if (card || !spot.href) frames--;
    if (!stop && frames > 0 && performance.now() < until) requestAnimationFrame(step);
    else events.forEach((e) => window.removeEventListener(e, cancel));
  };
  step();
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

/** La búsqueda de un listado que no usa SearchFilterContext. Entra por ?q= (el
 *  enlace "Guantes" de una búsqueda hecha en Clubes) y lo saca de la URL: si
 *  quedara, al volver atrás o recargar pisaría lo que se escribió después. */
export function useKeptQuery() {
  const [query, setQuery] = useKept("q", "");
  useEffect(() => {
    const url = new URL(window.location.href);
    const q = url.searchParams.get("q");
    if (!q) return;
    setQuery(q);
    url.searchParams.delete("q");
    // Después del montaje: antes, el router todavía no escucha replaceState.
    setTimeout(() => window.history.replaceState(null, "", url));
  }, [setQuery]);
  return [query, setQuery] as const;
}

/** Vuelve al mismo lugar cuando el listado ya tiene lo que tenía al irse (`ready`). */
export function useKeepScroll(ready: boolean) {
  const path = usePathname();
  const target = useRef<Spot | null>(null);
  // Se guarda al tocar un enlace, antes de que nada se mueva: en la limpieza del
  // efecto Next a veces ya subió o acortó la página, y se guardaba otro lugar
  // (Botas, 2026-12-30). La limpieza queda para lo que no es un clic (atrás/adelante).
  useLayoutEffect(() => {
    const spot = spots.get(path);
    const mountedAt = performance.now();
    if (cameBack() && spot?.y) target.current = spot;
    // Sin "navigate" (iOS y Firefox viejos) popstate avisa con la página ya montada.
    const late = () => {
      if (spot?.y && !target.current && performance.now() - mountedAt < 1000) requestAnimationFrame(() => restore(spot));
      onLatePop = null;
    };
    onLatePop = cameBack() ? null : late;
    let clickAt = -Infinity;
    // Mejor la tarjeta tocada que la de arriba: si entre medio llegó el catálogo
    // completo, puede haberse colado una ficha entre las dos.
    const save = (tapped?: Element | null) => {
      const card = window.scrollY ? (tapped ?? cards().find((c) => c.getBoundingClientRect().bottom > 120)) : undefined;
      spots.set(path, { y: window.scrollY, href: card?.getAttribute("href") ?? undefined, top: card?.getBoundingClientRect().top ?? 0 });
    };
    const onClick = (e: MouseEvent) => {
      const el = e.target as Element | null;
      if (!el?.closest?.("a[href]")) return;
      clickAt = performance.now();
      save(el.closest("main a.group[href]"));
    };
    document.addEventListener("click", onClick, true);
    return () => {
      document.removeEventListener("click", onClick, true);
      if (onLatePop === late) onLatePop = null;
      if (performance.now() - clickAt > 10_000) save();
    };
  }, [path]);
  useEffect(() => {
    if (!ready || !target.current) return;
    const spot = target.current;
    target.current = null;
    requestAnimationFrame(() => restore(spot));
  }, [ready]);
}
