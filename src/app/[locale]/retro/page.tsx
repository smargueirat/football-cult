import { catalogSeed } from "@/lib/catalogSeed";
import { Metadata } from "next";
import CategoryCatalogPage from "@/components/CategoryCatalogPage";
import { buildCategoryMetadata } from "@/lib/categoryMeta";
import { isLocale, DEFAULT_LOCALE } from "@/lib/i18n/locales";
import { asLocale } from "@/lib/hubPages";
import { retroDecadeFacets, retroTeamFacets } from "@/lib/extraHubs";
import { EXTRA } from "@/lib/extraHubStrings";
import { CLASSIC } from "@/lib/classicStrings";
import { teamName } from "@/lib/hubs";
import { LinkChipRow } from "@/components/hubs/HubLinkParts";
import { LEAGUES, leagueName, leagueOfTeam } from "@/data/teamMeta";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ locale: string }>;
}): Promise<Metadata> {
  const { locale: rawLocale } = await params;
  const locale = isLocale(rawLocale) ? rawLocale : DEFAULT_LOCALE;
  return buildCategoryMetadata(locale, 2, "/retro");
}

export default async function RetroPage({ params }: { params: Promise<{ locale: string }> }) {
  const locale = asLocale((await params).locale);
  const x = EXTRA[locale];
  const facets = retroTeamFacets();
  const teams = facets
    .map((t) => ({ team: t.team, href: `/${locale}/retro/${t.team}`, label: teamName(t.team, locale) }))
    .sort((a, b) => a.label.localeCompare(b.label));
  const byLeague = LEAGUES.map((l) => ({
    slug: l.slug,
    name: leagueName(l, locale),
    items: teams.filter((t) => leagueOfTeam(t.team)?.slug === l.slug),
  })).filter((g) => g.items.length >= 3);
  const grouped = new Set(byLeague.flatMap((g) => g.items.map((t) => t.href)));
  return (
    <>
      <CategoryCatalogPage
        sectionIndex={2}
        type="retro"
        guideSlug="que-es-una-camiseta-retro"
        seed={catalogSeed({ forcedType: "retro", forcedSection: "jerseys" }, locale)}
      />
      {/* Hubs retro por década y por equipo (2026-10-09): enlaces de
          servidor, rastreables sin JS. */}
      <nav aria-label={x.explore} className="mx-auto w-full max-w-[1800px] px-4 pb-10 sm:px-8">
        <LinkChipRow title={x.retroByDecade} items={retroDecadeFacets().map((d) => ({ href: `/${locale}/retro/decada/${d.decade}`, label: x.decadeName(d.decade) }))} />
        {/* Por liga primero (2026-12-11, D3): la Premier encabeza porque el
            65 % de los clics de personas llega en inglés; el resto, como antes. */}
        {byLeague.map((g) => (
          <LinkChipRow key={g.slug} title={`${x.retroByTeam} · ${g.name}`} items={g.items} />
        ))}
        <LinkChipRow title={x.retroByTeam} items={teams.filter((t) => !grouped.has(t.href))} />
        {/* 2007-2019 no es retro: van a Clásicas (2026-10-17). */}
        <LinkChipRow title={CLASSIC[locale].nav} items={[{ href: `/${locale}/clasicas`, label: CLASSIC[locale].allH1 }]} />
      </nav>
    </>
  );
}
