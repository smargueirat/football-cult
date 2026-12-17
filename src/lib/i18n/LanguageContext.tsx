"use client";

import {
  createContext,
  useContext,
  useEffect,
  ReactNode,
} from "react";
import { useRouter, usePathname } from "next/navigation";
import type { Locale, Translations } from "./translations";

interface LanguageContextValue {
  locale: Locale;
  setLocale: (locale: Locale) => void;
  t: Translations;
}

const LanguageContext = createContext<LanguageContextValue | undefined>(
  undefined
);

const COOKIE_KEY = "football-cult-locale";

export function LanguageProvider({
  initialLocale,
  t,
  children,
}: {
  initialLocale: Locale;
  /** Solo el idioma de la página (lo pasa el layout desde el servidor): antes
   *  este módulo importaba los cinco y viajaban en el JavaScript de cada página. */
  t: Translations;
  children: ReactNode;
}) {
  const router = useRouter();
  const pathname = usePathname();
  const locale = initialLocale;

  useEffect(() => {
    document.documentElement.lang = locale;
  }, [locale]);

  function setLocale(next: Locale) {
    if (next === locale) return;
    // 1 año -- el proxy la lee para decidir a qué locale mandar una
    // visita nueva a "/", así la elección manual sobrevive entre
    // sesiones igual que antes hacía el localStorage.
    document.cookie = `${COOKIE_KEY}=${next}; path=/; max-age=31536000; samesite=lax`;
    const rest = pathname.replace(/^\/[a-z]{2}(?=\/|$)/, "");
    router.push(`/${next}${rest}`);
  }

  return (
    <LanguageContext.Provider
      value={{ locale, setLocale, t }}
    >
      {children}
    </LanguageContext.Provider>
  );
}

export function useLanguage() {
  const ctx = useContext(LanguageContext);
  if (!ctx) {
    throw new Error("useLanguage must be used within a LanguageProvider");
  }
  return ctx;
}
