import { Metadata } from "next";
import { Locale } from "@/lib/i18n/translations";
import { buildAlternates, isLocale, DEFAULT_LOCALE } from "@/lib/i18n/locales";
import CountryTeamLinks from "@/components/hubs/CountryTeamLinks";
import { asLocale } from "@/lib/hubPages";
import { nationalFacts } from "@/lib/hubs";
import ArgentinaClient from "./ArgentinaClient";

const META: Record<Locale, { title: string; description?: string }> = {
  es: { title: "Fútbol argentino | Football Cult", description: "Cómo cubrimos el fútbol argentino en Football Cult: la Selección Argentina, comparada en hasta {a} tiendas distintas, y un archivo retro real desde 1982." },
  en: { title: "Argentine Football | Football Cult", description: "How we cover Argentine football at Football Cult: the Argentina national team, compared across up to {a} different stores, and a real retro archive going back to 1982." },
  pt: { title: "Futebol Argentino | Football Cult", description: "Como cobrimos o futebol argentino na Football Cult: a Seleção Argentina, comparada em até {a} lojas diferentes, e um arquivo retrô real desde 1982." },
  fr: { title: "Football Argentin | Football Cult", description: "Comment nous couvrons le football argentin sur Football Cult : l'équipe d'Argentine, comparée dans jusqu'à {a} boutiques différentes, et une véritable archive rétro remontant à 1982." },
  it: { title: "Calcio Argentino | Football Cult", description: "Come copriamo il calcio argentino su Football Cult: la Nazionale argentina, confrontata in fino a {a} negozi diversi, e un vero archivio retrò a partire dal 1982." },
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
    description: META[locale].description?.replace("{a}", String(nationalFacts("argentina").a)),
    alternates: buildAlternates(locale, "/argentina"),
  };
}

export default async function Page({ params }: { params: Promise<{ locale: string }> }) {
  const locale = asLocale((await params).locale);
  return (
    <>
      <ArgentinaClient facts={nationalFacts("argentina")} />
      <CountryTeamLinks country="argentina" locale={locale} />
    </>
  );
}
