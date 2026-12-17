"use client";

import { isNoCommissionStore, noCommissionStores } from "@/lib/commissionRates";
import { storeDisplayName } from "@/lib/retailerFamily";
import { useLanguage } from "@/lib/i18n/LanguageContext";

// También por nombre para mostrar (storeDisplayName), que es lo que reciben las cajas del CTA.
const NOCOM_DISPLAY = new Set(noCommissionStores().map(storeDisplayName));

// Tiendas que no nos pagan nada: se muestran siempre, para comparar, y se dice.
const LABEL = { es: "Sin comisión", en: "No commission", pt: "Sem comissão", fr: "Sans commission", it: "Senza commissione" };
const TITLE = {
  es: "Esta tienda no nos paga comisión. La mostramos solo para que compares.",
  en: "This store pays us no commission. We list it so you can compare.",
  pt: "Esta loja não nos paga comissão. Mostramos só para você comparar.",
  fr: "Cette boutique ne nous verse aucune commission. Elle est là pour comparer.",
  it: "Questo negozio non ci paga commissioni. Lo mostriamo solo per confrontare.",
};

export default function NoCommissionTag({ store, plain }: { store: string; plain?: boolean }) {
  const { locale } = useLanguage();
  // El CTA pasa "Tienda · Tallas: S": cuenta solo la tienda.
  const name = store.split(" · ")[0];
  if (!isNoCommissionStore(name) && !NOCOM_DISPLAY.has(name)) return null;
  // plain: dentro de una línea de texto corta (barra fija), sin chip.
  if (plain) return <span title={TITLE[locale]}>{` · ${LABEL[locale]}`}</span>;
  return (
    <span
      title={TITLE[locale]}
      className="inline-block whitespace-nowrap rounded-full border border-[#1B3B2B]/30 px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-[#1B3B2B]/70"
    >
      {LABEL[locale]}
    </span>
  );
}
