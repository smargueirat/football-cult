"use client";

import Link from "@/lib/i18n/LocaleLink";
import { useItems } from "@/lib/useItems";
import { useLanguage } from "@/lib/i18n/LanguageContext";
import { useFavorites } from "@/lib/favorites/FavoritesContext";
import ProductCard from "@/components/ProductCard";
import BootCard from "@/components/BootCard";
import GearCard from "@/components/GearCard";
import TicketCard from "@/components/TicketCard";

// Un id favorito puede ser de una camiseta o de una bota -- mismo
// comportamiento pedido explícitamente por el usuario. Se resuelve
// contra el catálogo que corresponda y se renderiza con la card real de
// esa sección (ProductCard para camisetas, BootCard para botas).
export default function FavoritosClient() {
  const { t } = useLanguage();
  const { favorites } = useFavorites();
  const items = useItems(favorites);

  const savedItems = favorites
    .map((id) => (items?.[id] ? { id, ...items[id] } : null))
    .filter((item): item is NonNullable<typeof item> => item !== null);

  // Sin el aviso de "vacío" mientras llegan las fichas.
  const loading = favorites.length > 0 && items === null;

  return (
    <div className="mx-auto w-full max-w-6xl flex-1 px-6 py-10">
      <h1 className={`font-card-title text-3xl text-[#1a1a1a] sm:text-4xl ${savedItems.length > 0 ? "" : "mb-6"}`}>
        {t.favoritesPage.title}
      </h1>
      {savedItems.length > 0 && (
        <p className="mb-6 mt-1 text-sm text-[#675c44]">{t.favoritesPage.priceAlertNote}</p>
      )}

      {loading ? null : savedItems.length === 0 ? (
        <div className="glass-panel flex flex-col items-center gap-4 rounded-3xl border border-[#C9A24B]/25 p-10 text-center">
          <p className="text-[#675c44]">{t.favoritesPage.empty}</p>
          <Link
            href="/"
            className="rounded-full bg-[#1F6F4C] px-5 py-2.5 text-sm font-medium text-white transition-colors hover:bg-[#18573c]"
          >
            {t.favoritesPage.browse}
          </Link>
        </div>
      ) : (
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 sm:gap-5 lg:grid-cols-4">
          {savedItems.map((item) => {
            if (item.kind === "boot") return <BootCard key={item.id} boot={item.boot} />;
            if (item.kind === "glove") return <GearCard key={item.id} item={item.glove} basePath="guantes" />;
            if (item.kind === "ball") return <GearCard key={item.id} item={item.ball} basePath="pelotas" />;
            if (item.kind === "apparel") return <GearCard key={item.id} item={item.apparel} basePath="ropa" />;
            if (item.kind === "ticket") return <TicketCard key={item.id} ticket={item.ticket} />;
            return <ProductCard key={item.id} product={item.product} />;
          })}
        </div>
      )}
    </div>
  );
}
