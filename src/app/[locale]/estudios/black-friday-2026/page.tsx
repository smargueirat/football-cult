import type { Metadata } from "next";
import data from "@/data/blackFriday2026.json";
import { asLocale, breadcrumbLd, hubMetadata, SITE_URL } from "@/lib/hubPages";
import { Crumbs, HubHeader, JsonLd } from "@/components/hubs/HubParts";
import { HUB } from "@/lib/hubStrings";

// Estudio con fecha fija: las cifras salen de src/data/blackFriday2026.json
// (generado por scripts/catalog-mining/black_friday_study.mts desde el archivo
// de precios). Solo hay textos en es y en; el resto de idiomas muestra en.
const PATH = "/estudios/black-friday-2026";
const N = (n: number, es: boolean) => n.toLocaleString(es ? "es-ES" : "en-GB", { useGrouping: "always" });
const D = (n: number, es: boolean) => (es ? n.toFixed(1).replace(".", ",") : n.toFixed(1));
const share = (a: number, b: number) => Math.round((a / b) * 100);
// eBay es casi la mitad de la muestra y apenas cambia de precio: sin decirlo, el
// porcentaje total engaña (12-22). Son dos filas de byStore (eBay ES y eBay IT).
const ebay = data.byStore.filter((s) => s.store.startsWith("eBay")).reduce((a, s) => ({ n: a.n + s.n, down: a.down + s.down }), { n: 0, down: 0 });
const EBAY_SHARE = share(ebay.n, data.total.n);
const NO_EBAY = share(data.total.down - ebay.down, data.total.n - ebay.n);

const T = {
  es: {
    title: "Black Friday 2026: qué tiendas bajaron de verdad el precio de las camisetas",
    intro: (n: string, p: number) =>
      `Rastreamos a diario los precios de las camisetas en 18 tiendas. Comparamos ${n} ofertas en euros entre el 10 y el 28 de noviembre: solo el ${p} % bajó de precio. El ${EBAY_SHARE} % de esas ofertas son de eBay, donde casi nada cambió; sin eBay bajó el ${NO_EBAY} %.`,
    meta: (p: number) => `De las ofertas de camisetas que seguimos, solo el ${p} % bajó en Black Friday 2026 (${NO_EBAY} % sin contar eBay). Tabla por tienda, método y CSV descargable.`,
    stats: ["ofertas comparadas", "bajaron de precio", "bajada mediana", "bajaron un 30 % o más"],
    storeH: "Por tienda",
    storeNote: "Porcentaje de ofertas que bajaron entre el 10 y el 28 de noviembre, y cuánto bajaron (mediana, solo las que bajaron). Tiendas con al menos 50 ofertas medidas.",
    cols: ["Tienda", "Ofertas", "Bajaron", "Bajada mediana"],
    groupCol: "Categoría",
    groupH: "Actual, clásica y retro",
    groupNames: { actual: "Temporada actual", clasica: "Clásicas (2007-2019)", retro: "Retro (hasta 2006)" },
    afterH: "Después del Black Friday",
    after: (back: number, still: number, rose: string) =>
      `De las ofertas que bajaron, el ${back} % ya había vuelto al precio de antes el 2 de diciembre y el ${still} % seguía al menos un 5 % por debajo. Entre el 28 de noviembre y el 2 de diciembre subieron de precio ${rose} ofertas de camisetas de la temporada actual.`,
    methodH: "Método y límites",
    method: [
      "Comparamos el precio en euros de cada oferta el 10 de noviembre (antes), el 28 de noviembre (Black Friday) y el 2 de diciembre (después), según nuestro archivo diario de precios.",
      "Solo entran las ofertas con registro en las tres fechas. “Bajó” significa un precio al menos un 0,5 % menor que el del 10 de noviembre. Sin gastos de envío.",
      "El 10 de noviembre puede incluir rebajas anteriores: medimos el cambio frente a ese día, no frente a un precio oficial, que no tenemos.",
      "Es un estudio de nuestro catálogo, no de todo el mercado. Cada oferta cuenta una vez; una misma camiseta en varias tiendas cuenta varias veces.",
    ],
    citeH: "Citar y descargar",
    citeText: "Puedes usar estas cifras citando la fuente.",
    csv: "Descargar la tabla completa (CSV)",
    updated: "Datos al",
  },
  en: {
    title: "Black Friday 2026: which shops really cut football shirt prices",
    intro: (n: string, p: number) =>
      `We log daily football shirt prices across 18 shops. We compared ${n} euro offers between 10 and 28 November: only ${p}% dropped in price. eBay listings are ${EBAY_SHARE}% of those offers and barely moved; without eBay, ${NO_EBAY}% dropped.`,
    meta: (p: number) => `Only ${p}% of the football shirt offers we track dropped in price on Black Friday 2026 (${NO_EBAY}% without eBay). Shop-by-shop table, method and downloadable CSV.`,
    stats: ["offers compared", "dropped in price", "median drop", "dropped 30% or more"],
    storeH: "By shop",
    storeNote: "Share of offers that dropped between 10 and 28 November, and by how much (median, only those that dropped). Shops with at least 50 offers measured.",
    cols: ["Shop", "Offers", "Dropped", "Median drop"],
    groupCol: "Category",
    groupH: "Current, classic and retro",
    groupNames: { actual: "Current season", clasica: "Classic (2007-2019)", retro: "Retro (up to 2006)" },
    afterH: "After Black Friday",
    after: (back: number, still: number, rose: string) =>
      `Of the offers that dropped, ${back}% were back at their earlier price by 2 December and ${still}% were still at least 5% lower. Between 28 November and 2 December, ${rose} current-season shirt offers went up in price.`,
    methodH: "Method and limits",
    method: [
      "We compared each offer's euro price on 10 November (before), 28 November (Black Friday) and 2 December (after), from our daily price archive.",
      "Only offers recorded on all three dates are included. “Dropped” means a price at least 0.5% below the 10 November one. Shipping is not included.",
      "10 November may already include earlier discounts: we measure change against that day, not against an official list price, which we don't have.",
      "This covers our own catalogue, not the whole market. Each offer counts once; the same shirt in several shops counts several times.",
    ],
    citeH: "Cite and download",
    citeText: "You can use these figures with a credit to the source.",
    csv: "Download the full table (CSV)",
    updated: "Data as of",
  },
};

type P = { params: Promise<{ locale: string }> };

export async function generateMetadata({ params }: P): Promise<Metadata> {
  const locale = asLocale((await params).locale);
  const c = T[locale === "es" ? "es" : "en"];
  return hubMetadata(locale, PATH, c.title, c.meta(share(data.total.down, data.total.n)));
}

export default async function BlackFridayStudy({ params }: P) {
  const locale = asLocale((await params).locale);
  const es = locale === "es";
  const c = T[es ? "es" : "en"];
  const t = data.total;
  const dp = share(t.down, t.n);
  const stats = [
    [N(t.n, es), c.stats[0]],
    [`${dp}%`, c.stats[1]],
    [`${D(t.medianDropPct, es)}%`, c.stats[2]],
    [N(data.deep30, es), c.stats[3]],
  ];
  const rows = (name: string, n: number, down: number, med: number) => (
    <tr key={name} className="border-t border-[#1B3B2B]/10">
      <td className="py-2 pr-3">{name}</td>
      <td className="py-2 pr-3 tabular-nums">{N(n, es)}</td>
      <td className="py-2 pr-3 tabular-nums font-medium text-[#1B3B2B]">{share(down, n)}%</td>
      <td className="py-2 tabular-nums">{down ? `${D(med, es)}%` : "—"}</td>
    </tr>
  );
  const head = (first: string) => (
    <thead>
      <tr className="text-left text-xs text-[#675c44]">
        {[first, ...c.cols.slice(1)].map((h) => (
          <th key={h} className="pb-2 pr-3 font-medium">{h}</th>
        ))}
      </tr>
    </thead>
  );
  return (
    <div className="mx-auto w-full max-w-4xl px-4 py-6 sm:px-8">
      <JsonLd
        data={[
          breadcrumbLd(locale, [{ name: HUB[locale].home, path: "" }, { name: c.title }], PATH),
          {
            "@context": "https://schema.org",
            "@type": "Article",
            headline: c.title,
            description: c.meta(dp),
            inLanguage: locale,
            datePublished: data.generated,
            dateModified: data.generated,
            mainEntityOfPage: `${SITE_URL}/${locale}${PATH}`,
            publisher: { "@type": "Organization", name: "Football Cult" },
          },
        ]}
      />
      <Crumbs locale={locale} trail={[{ label: c.title }]} />
      <HubHeader h1={c.title} intro={c.intro(N(t.n, es), dp)} />
      <p className="-mt-5 mb-8 text-xs text-[#9a9a94]">{c.updated} {data.dates.after}</p>

      <div className="grid grid-cols-2 gap-3 sm:grid-cols-4 sm:gap-4">
        {stats.map(([big, label]) => (
          <div key={label} className="rounded-2xl border border-[#C9A24B]/35 bg-[#fffdf8] p-4">
            <div className="font-vintage text-3xl text-[#1B3B2B]">{big}</div>
            <div className="mt-1 text-xs text-[#675c44]">{label}</div>
          </div>
        ))}
      </div>

      <section className="mt-12">
        <h2 className="font-vintage text-xl text-[#1B3B2B] sm:text-2xl">{c.storeH}</h2>
        <p className="mt-2 text-sm leading-relaxed text-[#675c44]">{c.storeNote}</p>
        <div className="mt-4 overflow-x-auto">
          <table className="w-full text-sm">
            {head(c.cols[0])}
            <tbody>{data.byStore.map((s) => rows(s.store, s.n, s.down, s.medianDropPct))}</tbody>
          </table>
        </div>
      </section>

      <section className="mt-12">
        <h2 className="font-vintage text-xl text-[#1B3B2B] sm:text-2xl">{c.groupH}</h2>
        <div className="mt-4 overflow-x-auto">
          <table className="w-full text-sm">
            {head(c.groupCol)}
            <tbody>
              {(["actual", "clasica", "retro"] as const).map((g) =>
                rows(c.groupNames[g], data.byGroup[g].n, data.byGroup[g].down, data.byGroup[g].medianDropPct),
              )}
            </tbody>
          </table>
        </div>
      </section>

      <section className="mt-12">
        <h2 className="font-vintage text-xl text-[#1B3B2B] sm:text-2xl">{c.afterH}</h2>
        <p className="mt-2 text-sm leading-relaxed text-[#3a3a36]">
          {c.after(share(data.droppedBackToBase, data.droppedN), share(data.droppedStill5, data.droppedN), N(data.actualRoseAfter, es))}
        </p>
      </section>

      <section className="mt-12">
        <h2 className="font-vintage text-xl text-[#1B3B2B] sm:text-2xl">{c.methodH}</h2>
        <ul className="mt-4 flex flex-col gap-2.5">
          {c.method.map((m) => (
            <li key={m} className="flex gap-2.5 text-sm leading-relaxed text-[#3a3a36]">
              <span aria-hidden className="mt-0.5 text-[#C9A24B]">▸</span>
              <span>{m}</span>
            </li>
          ))}
        </ul>
      </section>

      <section className="mt-12 rounded-2xl border border-[#1B3B2B]/20 bg-[#1B3B2B]/5 p-5">
        <h2 className="font-vintage text-lg text-[#1B3B2B]">{c.citeH}</h2>
        <p className="mt-2 text-sm leading-relaxed text-[#3a3a36]">{c.citeText}</p>
        <p className="mt-3 rounded-lg bg-white/70 px-3.5 py-2.5 text-xs text-[#8a6a1f]">
          {SITE_URL}/{locale}{PATH}
        </p>
        <a
          href={`/${locale}${PATH}/datos.csv`}
          download
          className="mt-3 inline-flex text-sm font-medium text-[#1B3B2B] underline decoration-[#C9A24B] underline-offset-2 hover:text-[#8a6a1f]"
        >
          {c.csv} ↓
        </a>
      </section>
    </div>
  );
}
