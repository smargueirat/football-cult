import type { Locale } from "@/lib/i18n/translations";
import { notFound } from "next/navigation";
import { hubFrom, modifiedLd } from "@/lib/seoMeta";
import type { Metadata } from "next";
import { HUB } from "@/lib/hubStrings";
import { asLocale, breadcrumbLd, hubMetadata, SITE_URL } from "@/lib/hubPages";
import { kindsLabel, leagueTeams, newArrivals, statsOf, teamItems, teamName } from "@/lib/hubs";
import { NEW_UI, shortDate } from "@/lib/newStrings";
import { leagueName, leagueOfTeam } from "@/data/teamMeta";
import { SEASON_UI } from "@/lib/seasonStrings";
import { seasonList, seasonSlug } from "@/lib/seasonHubs";
import { formatOfferMoney } from "@/lib/offerMoney";
import { Crumbs, HubHeader, JerseyGrid, JsonLd, NextMatches, Section, TeamLinks } from "@/components/hubs/HubParts";
import HubFaq from "@/components/hubs/HubFaq";
import { hubFacts } from "@/lib/hubFaq";
import { botDeepLink } from "@/lib/telegramBot";
import { classicTeamFacets, retroTeamFacets } from "@/lib/extraHubs";
import { CLASSIC } from "@/lib/classicStrings";
import { matchLinks, ticketTeamItems, ticketTeamSlugForKey, upcomingTeamTickets } from "@/lib/ticketHubs";
import { EXTRA } from "@/lib/extraHubStrings";
import { teamCategory } from "@/lib/productMeta";
import type { TeamKey } from "@/data/products";

// ISR: nada se prerenderiza (no suma storage al deploy) pero cada URL queda
// cacheada un día en el CDN -- mismo criterio que las fichas de producto
// (ver la nota en camiseta/[id]/page.tsx sobre el 100% de CPU de Hobby).
export const revalidate = 86400;
export function generateStaticParams() {
  return [];
}

type P = { params: Promise<{ locale: string; team: string }> };

function priceOf(items: ReturnType<typeof teamItems>, locale: Locale) {
  const { minOffer: o, minEur } = statsOf(items);
  if (!o) return "";
  // En euros siempre (aproximado si la tienda cobra en otra moneda): en /es
  // salían USD, GBP y € mezclados en la misma página.
  return o.currency === "EUR" ? formatOfferMoney(o.price + o.shipping, "EUR", locale) : `≈ ${formatOfferMoney(minEur, "EUR", locale)}`;
}

export async function generateMetadata({ params }: P): Promise<Metadata> {
  const { locale: raw, team } = await params;
  const locale = asLocale(raw);
  const items = teamItems(team);
  if (!items.length) return {};
  const name = teamName(team, locale);
  return hubMetadata(locale, `/equipo/${team}`, HUB[locale].teamH1(name), HUB[locale].metaTeam(name, hubFrom(items, locale)));
}

export default async function TeamHub({ params }: P) {
  const { locale: raw, team } = await params;
  const locale = asLocale(raw);
  const items = teamItems(team);
  if (!items.length) notFound();
  const s = HUB[locale];
  const name = teamName(team, locale);
  const stats = statsOf(items);
  const league = leagueOfTeam(team);
  const countryKey = league?.country;
  const kinds = kindsLabel(items, locale) || s.allJerseys.toLowerCase();
  const seasonSlugs = new Set(seasonList().map(seasonSlug));
  const seasons: { season: string; list: typeof items }[] = [];
  for (const it of items) {
    const last = seasons[seasons.length - 1];
    if (last && last.season === it.product.season) last.list.push(it);
    else seasons.push({ season: it.product.season, list: [it] });
  }

  const siblings = league
    ? leagueTeams(league.slug)
        .filter((k) => k !== team)
        .map((k) => ({ k, n: teamItems(k).length }))
        .sort((a, b) => b.n - a.n)
        .slice(0, 24)
    : [];

  const hasRetroHub = retroTeamFacets().some((f) => f.team === team);
  const hasClassicHub = classicTeamFacets().some((f) => f.team === team);
  const ticketSlug = ticketTeamSlugForKey(team);
  // "Lo nuevo": camisetas de la temporada que entraron en los últimos 60 días
  // (misma fuente que /novedades). Sección y no página aparte: una página por
  // equipo repetiría casi todo lo de esta.
  const fresh = newArrivals(60).filter((it) => it.product.teamKey === team);
  const freshBadges = Object.fromEntries(fresh.map((i) => [i.product.id, NEW_UI[locale].badge(shortDate(i.since, locale))]));

  const trail = [
    ...(league && countryKey ? [{ label: teamName(countryKey, locale), href: `/${locale}/pais/${countryKey}` }, { label: leagueName(league, locale), href: `/${locale}/liga/${league.slug}` }] : []),
    { label: name },
  ];

  return (
    <div className="mx-auto w-full max-w-[1800px] px-4 py-6 sm:px-8">
      <JsonLd
        data={[
          breadcrumbLd(locale, [
            { name: s.home, path: "" },
            ...(league && countryKey ? [{ name: teamName(countryKey, locale), path: `/pais/${countryKey}` }, { name: leagueName(league, locale), path: `/liga/${league.slug}` }] : []),
            { name },
          ], `/equipo/${team}`),
          {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            name: s.teamH1(name),
            url: `${SITE_URL}/${locale}/equipo/${team}`,
            ...modifiedLd(items.flatMap((it) => it.product.offers)),
            mainEntity: {
              "@type": "ItemList",
              numberOfItems: items.length,
              itemListElement: items.slice(0, 20).map((it, i) => ({
                "@type": "ListItem",
                position: i + 1,
                url: `${SITE_URL}/${locale}/camiseta/${it.product.id}`,
              })),
            },
          },
        ]}
      />
      <Crumbs locale={locale} trail={trail} />
      <HubHeader
        h1={s.teamH1(name)}
        intro={s.teamIntro({ team: name, n: stats.count, stores: stats.stores, price: priceOf(items, locale), kinds })}
      />
      <p className="-mt-5 mb-8 text-sm">
        <a
          href={botDeepLink(team)}
          target="_blank"
          rel="nofollow noopener noreferrer"
          className="text-[#8a6a1f] underline decoration-[#C9A24B] underline-offset-2 hover:text-[#1B3B2B]"
        >
          {s.telegramFollow}
        </a>
      </p>
      {(hasRetroHub || hasClassicHub || ticketSlug) && (
        <p className="-mt-5 mb-8 flex flex-wrap gap-4 text-sm">
          {hasRetroHub && (
            <a className="font-medium text-[#1B3B2B] underline decoration-[#C9A24B] underline-offset-2" href={`/${locale}/retro/${team}`}>
              {EXTRA[locale].retroTeamH1(name, teamCategory[team as TeamKey] === "national")} →
            </a>
          )}
          {hasClassicHub && (
            <a className="font-medium text-[#1B3B2B] underline decoration-[#C9A24B] underline-offset-2" href={`/${locale}/clasicas/${team}`}>
              {CLASSIC[locale].teamH1(name, teamCategory[team as TeamKey] === "national")} →
            </a>
          )}
          {ticketSlug && (
            <a className="font-medium text-[#1B3B2B] underline decoration-[#C9A24B] underline-offset-2" href={`/${locale}/tickets/equipo/${ticketSlug}`}>
              {EXTRA[locale].ticketsOf(name)} →
            </a>
          )}
        </p>
      )}
      <NextMatches
        locale={locale}
        title={EXTRA[locale].nextMatches(name)}
        items={matchLinks(upcomingTeamTickets(new Set([team]), 6), locale)}
        all={ticketSlug ? { href: `/${locale}/tickets/equipo/${ticketSlug}`, label: EXTRA[locale].allMatches(ticketTeamItems(ticketSlug).length) } : undefined}
      />
      {fresh.length > 0 && (
        <section id="novedades" className="mb-10 scroll-mt-24">
          <h2 className="font-vintage mb-4 text-xl text-[#1B3B2B] sm:text-2xl">{NEW_UI[locale].teamH2(name)}</h2>
          <JerseyGrid items={fresh} locale={locale} badges={freshBadges} />
        </section>
      )}
      {seasons.map(({ season, list }) => (
        <section key={season} id={`s-${seasonSlug(season)}`} className="mb-10 scroll-mt-24">
          <h2 className="font-vintage mb-4 text-xl text-[#1B3B2B] sm:text-2xl">
            {name} {season}
            {seasonSlugs.has(seasonSlug(season)) && (
              <a className="ml-3 text-sm font-normal text-[#675c44] underline" href={`/${locale}/temporada/${seasonSlug(season)}`}>
                {SEASON_UI[locale].seasonH1(season)} →
              </a>
            )}
          </h2>
          <JerseyGrid items={list} locale={locale} />
        </section>
      ))}
      <HubFaq locale={locale} subject={name} facts={hubFacts(items)} />
      {league && countryKey && (
        <Section title={s.otherTeams(leagueName(league, locale))}>
          <TeamLinks
            locale={locale}
            items={siblings.map(({ k, n }) => ({ href: `/${locale}/equipo/${k}`, name: teamName(k, locale), count: n }))}
          />
          <p className="mt-4 flex flex-wrap gap-4 text-sm">
            <a className="font-medium text-[#1B3B2B] underline" href={`/${locale}/liga/${league.slug}`}>
              {leagueName(league, locale)}
            </a>
            <a className="font-medium text-[#1B3B2B] underline" href={`/${locale}/pais/${countryKey}`}>
              {teamName(countryKey, locale)}
            </a>
          </p>
        </Section>
      )}
    </div>
  );
}
