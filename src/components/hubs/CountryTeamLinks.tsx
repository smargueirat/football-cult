import { LinkChipRow } from "@/components/hubs/HubLinkParts";
import type { HubLocale } from "@/data/teamMeta";
import { countryTeams, teamItems, teamName } from "@/lib/hubs";
import { HUB } from "@/lib/hubStrings";

/** /argentina, /brasil, /francia e /italia contaban qué hay y no llevaban a ninguna camiseta. */
export default function CountryTeamLinks({ country, locale }: { country: string; locale: HubLocale }) {
  const teams = countryTeams(country)
    .map((k) => ({ k, n: teamItems(k).length }))
    .sort((a, b) => Number(b.k === country) - Number(a.k === country) || b.n - a.n)
    .slice(0, 24);
  const name = teamName(country, locale);
  return (
    <div className="mx-auto w-full max-w-3xl px-6 pb-12">
      <LinkChipRow
        title={HUB[locale].countryH1(name)}
        items={[...teams.map(({ k, n }) => ({ href: `/${locale}/equipo/${k}`, label: `${teamName(k, locale)} (${n})` })), { href: `/${locale}/pais/${country}`, label: `${name} →` }]}
      />
    </div>
  );
}
