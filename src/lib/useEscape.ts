"use client";

import { useEffect } from "react";

/** Escape cierra el panel mientras está abierto. `close` tiene que ser estable o barato de reenganchar. */
export function useEscape(open: boolean, close: () => void) {
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && close();
    document.addEventListener("keydown", onKey);
    return () => document.removeEventListener("keydown", onKey);
  }, [open, close]);
}
