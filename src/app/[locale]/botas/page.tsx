import { bootProducts } from "@/data/boots";
import { catalogSeed } from "@/lib/catalogSeed";
import { Metadata } from "next";
import { Locale } from "@/lib/i18n/translations";
import { buildAlternates, isLocale, DEFAULT_LOCALE } from "@/lib/i18n/locales";
import GearHubLinks from "@/components/hubs/GearHubLinks";
import { asLocale, breadcrumbLd } from "@/lib/hubPages";
import { HUB } from "@/lib/hubStrings";
import { JsonLd } from "@/components/hubs/HubParts";
import BotasPageClient from "./BotasPageClient";
import SeasonalBanner from "@/components/SeasonalBanner";
import { todayIso } from "@/lib/seasonal";
import DirectDeals from "@/components/DirectDeals";
import { todaysDeals } from "@/lib/directDeals";
import { CONV } from "@/lib/convStrings";

const META: Record<Locale, { title: string; description: string }> = {
  es: {
    title: "Botas de fútbol — Comparar precios | Football Cult",
    description: "Comparativa de botas de fútbol entre tiendas reales: Nike, adidas, Puma y más.",
  },
  en: {
    title: "Football Boots — Compare Prices | Football Cult",
    description: "Real football boot comparison across stores: Nike, adidas, Puma and more.",
  },
  pt: {
    title: "Chuteiras de Futebol — Comparar Preços | Football Cult",
    description: "Comparação real de chuteiras de futebol entre lojas: Nike, adidas, Puma e mais.",
  },
  fr: {
    title: "Chaussures de Football — Comparer les Prix | Football Cult",
    description: "Comparatif réel de chaussures de football entre boutiques : Nike, adidas, Puma et plus.",
  },
  it: {
    title: "Scarpini da Calcio — Confronta i Prezzi | Football Cult",
    description: "Confronto reale di scarpini da calcio tra negozi: Nike, adidas, Puma e altri.",
  },
};

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: string }>;
}): Promise<Metadata> {
  const { locale: rawLocale } = await params;
  const locale = isLocale(rawLocale) ? rawLocale : DEFAULT_LOCALE;
  return {
    ...META[locale],
    alternates: buildAlternates(locale, "/botas"),
  };
}

const SECTION_NAME: Record<Locale, string> = {
  es: META.es.title.split(" —")[0].split(" |")[0],
  en: META.en.title.split(" —")[0].split(" |")[0],
  pt: META.pt.title.split(" —")[0].split(" |")[0],
  fr: META.fr.title.split(" —")[0].split(" |")[0],
  it: META.it.title.split(" —")[0].split(" |")[0],
};

export default async function BotasPage({ params }: { params: Promise<{ locale: string }> }) {
  const { locale } = await params;
  return (
    <>
      {/* Estas páginas de categoría no tenían breadcrumb: Google no
          veía la jerarquía inicio -> sección (Search Console, 25/09). */}
      <JsonLd
        data={breadcrumbLd(
          asLocale(locale),
          [{ name: HUB[asLocale(locale)].home, path: "" }, { name: SECTION_NAME[asLocale(locale)] }],
          "/botas",
        )}
      />
      <div className="mx-auto w-full max-w-[1800px] px-4 pt-4 sm:px-8 empty:hidden">
        <SeasonalBanner today={todayIso()} />
      </div>
      <BotasPageClient seed={catalogSeed({ forcedSection: "boots" }, asLocale(locale))} count={bootProducts.length}>
        <DirectDeals deals={todaysDeals(asLocale(locale), ["botas"], "listado")} title={CONV[asLocale(locale)].dealsTitle} surface="listado" />
      </BotasPageClient>
      <GearHubLinks section="botas" locale={asLocale(locale)} />
    </>
  );
}
