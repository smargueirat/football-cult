import type { Locale } from "@/lib/i18n/translations";
import { notFound } from "next/navigation";
import { hubFrom, modifiedLd } from "@/lib/seoMeta";
import type { Metadata } from "next";
import { HUB } from "@/lib/hubStrings";
import { asLocale, breadcrumbLd, hubMetadata, SITE_URL } from "@/lib/hubPages";
import { cheapest, leagueTeams, statsOf, teamItems, teamName } from "@/lib/hubs";
import { LEAGUES, leagueName } from "@/data/teamMeta";
import { formatOfferMoney } from "@/lib/offerMoney";
import DaznLayout from "@/components/hubs/DaznLayout";
import { Crumbs, HubHeader, JerseyGrid, JsonLd, NextMatches, Section, TeamLinks } from "@/components/hubs/HubParts";
import { matchLinks, ticketCompetitionFacets, upcomingTeamTickets } from "@/lib/ticketHubs";
import { retroTeamFacets } from "@/lib/extraHubs";
import { EXTRA } from "@/lib/extraHubStrings";
import HubFaq from "@/components/hubs/HubFaq";
import { hubFacts } from "@/lib/hubFaq";

export const revalidate = 86400;
export function generateStaticParams() {
  return [];
}

type P = { params: Promise<{ locale: string; league: string }> };

function load(slug: string) {
  const league = LEAGUES.find((l) => l.slug === slug);
  if (!league) return null;
  const teams = leagueTeams(slug);
  if (!teams.length) return null;
  const items = teams.flatMap((k) => teamItems(k));
  return { league, teams, items, stats: statsOf(items) };
}

function money(o: { price: number; shipping: number; currency: Parameters<typeof formatOfferMoney>[1] } | undefined, locale: Locale) {
  return o ? formatOfferMoney(o.price + o.shipping, o.currency, locale) : "";
}

export async function generateMetadata({ params }: P): Promise<Metadata> {
  const { locale: raw, league: slug } = await params;
  const locale = asLocale(raw);
  const d = load(slug);
  if (!d) return {};
  const name = leagueName(d.league, locale);
  return hubMetadata(locale, `/liga/${slug}`, HUB[locale].leagueH1(name), HUB[locale].metaGeneric(name, d.stats.count, hubFrom(d.items, locale)));
}

export default async function LeagueHub({ params }: P) {
  const { locale: raw, league: slug } = await params;
  const locale = asLocale(raw);
  const d = load(slug);
  if (!d) notFound();
  const s = HUB[locale];
  const name = leagueName(d.league, locale);
  const countryName = teamName(d.league.country, locale);
  const teamLinks = d.teams
    .map((k) => {
      const items = teamItems(k);
      return { href: `/${locale}/equipo/${k}`, name: teamName(k, locale), count: items.length, price: money(statsOf(items).minOffer, locale) };
    })
    .sort((a, b) => a.name.localeCompare(b.name, locale));
  const x = EXTRA[locale];
  // Entradas (D4) y retro (D3) de los equipos de esta liga, 2026-12-11.
  const matches = upcomingTeamTickets(new Set(d.teams), Infinity);
  const compCount = new Map<string, number>();
  for (const t of matches) compCount.set(t.competition, (compCount.get(t.competition) ?? 0) + 1);
  const topComp = [...compCount].sort((a, b) => b[1] - a[1])[0]?.[0];
  const comp = ticketCompetitionFacets().find((c) => c.name === topComp);
  const leagueSet = new Set(d.teams);
  const retroTeams = retroTeamFacets()
    .filter((f) => leagueSet.has(f.team))
    .map((f) => ({ href: `/${locale}/retro/${f.team}`, name: x.retroTeamH1(teamName(f.team, locale), false), count: f.count }))
    .sort((a, b) => b.count - a.count);

  return (
    <div className="mx-auto w-full max-w-[1800px] px-4 py-6 sm:px-8">
      <JsonLd
        data={[
          breadcrumbLd(locale, [
            { name: s.home, path: "" },
            { name: countryName, path: `/pais/${d.league.country}` },
            { name },
          ], `/liga/${slug}`),
          {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            name: s.leagueH1(name),
            url: `${SITE_URL}/${locale}/liga/${slug}`,
            ...modifiedLd(d.items.flatMap((it) => it.product.offers)),
            mainEntity: {
              "@type": "ItemList",
              numberOfItems: d.teams.length,
              itemListElement: d.teams.map((k, i) => ({ "@type": "ListItem", position: i + 1, url: `${SITE_URL}/${locale}/equipo/${k}` })),
            },
          },
        ]}
      />
      <DaznLayout league={slug} leagueName={name}>
        <Crumbs locale={locale} trail={[{ label: countryName, href: `/${locale}/pais/${d.league.country}` }, { label: name }]} />
        <HubHeader
          h1={s.leagueH1(name)}
          intro={s.leagueIntro({ league: name, teams: d.teams.length, n: d.stats.count, price: money(d.stats.minOffer, locale) })}
        />
        <Section title={s.teams}>
          <TeamLinks items={teamLinks} locale={locale} />
        </Section>
        <Section title={s.bestDeals}>
          <JerseyGrid items={cheapest(d.items, 12)} locale={locale} showTeam />
        </Section>
        <NextMatches
          locale={locale}
          title={x.leagueMatches(name)}
          items={matchLinks(matches.slice(0, 9), locale)}
          all={comp ? { href: `/${locale}/tickets/competicion/${comp.slug}`, label: x.allMatches(comp.count) } : undefined}
        />
        {retroTeams.length > 0 && (
          <Section title={x.retroByTeam}>
            <TeamLinks items={retroTeams} locale={locale} />
          </Section>
        )}
        <HubFaq locale={locale} subject={name} facts={hubFacts(d.items)} />
      </DaznLayout>
    </div>
  );
}
