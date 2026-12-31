"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { isCode, splitWords } from "@/lib/search/words";

type Hit = { h: string; n: string };

/** Búsqueda sin resultados que trae un código de fabricante: la ficha que lo
 *  tiene, esté en la sección que esté (/api/code). */
export default function CodeHits({ query }: { query: string }) {
  const { locale } = useLanguage();
  const [found, setFound] = useState<{ q: string; hits: Hit[] }>({ q: "", hits: [] });
  const words = splitWords(query);
  const wanted = isCode(words.join("")) ? query.trim() : "";
  useEffect(() => {
    if (!wanted) return;
    const ctl = new AbortController();
    const id = setTimeout(() => {
      fetch(`/api/code?q=${encodeURIComponent(wanted)}&l=${locale}`, { signal: ctl.signal })
        .then((r) => (r.ok ? r.json() : []))
        .then((hits: Hit[]) => setFound({ q: wanted, hits }))
        .catch(() => {});
    }, 300);
    return () => {
      clearTimeout(id);
      ctl.abort();
    };
  }, [wanted, locale]);
  if (!wanted || found.q !== wanted) return null;
  return found.hits.map((x) => (
    <Link key={x.h} href={x.h} className="vintage-plaque rounded-xl px-5 py-2.5 text-sm font-semibold">
      {x.n} →
    </Link>
  ));
}
