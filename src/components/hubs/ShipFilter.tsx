"use client";

import { useEffect, useState } from "react";
import { useCountry } from "@/lib/country/CountryContext";
import { CONV } from "@/lib/convStrings";
import type { HubLocale } from "@/data/teamMeta";
import { offerShipsTo } from "@/lib/productMeta";

// Páginas de ofertas (bajadas, mínimos, semana, regalos): son HTML del servidor
// hecho para el mercado del idioma, así que desde Argentina casi todo era
// "adidas ES", que no envía. Cada fila lleva data-store; acá se esconden con CSS
// las que no llegan al país elegido y se avisa, con la opción de ver todo.
export default function ShipFilter({ locale }: { locale: HubLocale }) {
  const { countryCode, country } = useCountry();
  const [stores, setStores] = useState<string[]>([]);
  const [all, setAll] = useState(false);
  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect
    setStores([...document.querySelectorAll<HTMLElement>("[data-store]")].map((e) => e.dataset.store!));
  }, []);
  const away = stores.filter((s) => !offerShipsTo(s, countryCode));
  if (!away.length) return null;
  const left = stores.length - away.length;
  const c = CONV[locale];
  const name = country.name[locale];
  const css = [...new Set(away)].map((s) => `[data-store=${JSON.stringify(s)}]`).join(",");
  const hide = left > 0 && !all;
  return (
    <p className="mt-4 rounded-xl border border-[#C9A24B]/35 bg-[#fffdf8] px-4 py-3 text-sm text-[#3a3a36]">
      {hide && <style>{`${css}{display:none!important}section:has([data-store]):not(:has([data-store]:not(${css}))){display:none}`}</style>}
      {(left > 0 ? (all ? c.shipAll : c.shipOnly) : c.shipNone).replace("{country}", name).replace("{n}", String(left)).replace("{total}", String(stores.length))}
      {left > 0 && (
        <button type="button" onClick={() => setAll((v) => !v)} className="ml-2 min-h-8 font-semibold text-[#1B3B2B] underline decoration-[#C9A24B] underline-offset-2">
          {(all ? c.shipShowOnly : c.shipShowAll).replace("{country}", name)}
        </button>
      )}
    </p>
  );
}
