import { NextRequest } from "next/server";
import { bestOffer, products } from "@/data/products";
import { bootProducts } from "@/data/boots";
import { gloveProducts } from "@/data/gloves";
import { ballProducts } from "@/data/balls";
import { apparelProducts } from "@/data/apparel";
import { trainingProducts } from "@/data/training";
import type { HubLocale } from "@/data/teamMeta";
import { asLocale } from "@/lib/hubPages";
import { localizeGearModel } from "@/lib/gearText";
import { searchCodes } from "@/lib/offerGtin";
import { hasWords, isCode, splitWords } from "@/lib/search/words";

// Un código de fabricante escrito en la sección que no es ("JZ4694" de una
// campera en Clubes): cada buscador solo tiene lo suyo en el navegador, así que
// cuando no encuentra nada pregunta acá en qué ficha está (CodeHits.tsx).
const GEAR = { botas: bootProducts, guantes: gloveProducts, pelotas: ballProducts, ropa: apparelProducts, entrenamiento: trainingProducts };

type Row = { hay: string; h: string; name: (l: HubLocale) => string };
let rows: Row[] | null = null;
function allRows(): Row[] {
  const row = (codes: string | undefined, h: string, name: Row["name"]): Row[] => (codes ? [{ hay: ` #${codes.replaceAll(" ", " #")}`, h, name }] : []);
  return (rows ??= [
    ...products.flatMap((p) => row(searchCodes(p), `/camiseta/${p.id}`, () => (bestOffer(p) ?? p.offers[0])?.title ?? p.id)),
    ...Object.entries(GEAR).flatMap(([path, items]) => items.flatMap((p) => row(searchCodes(p), `/${path}/${p.id}`, (l) => localizeGearModel(p.model, p.brand, l)))),
  ]);
}

const find = (words: string[]) => (isCode(words.join("")) ? allRows().filter((r) => hasWords(r.hay, words)) : []);

export function GET(req: NextRequest) {
  const { searchParams } = req.nextUrl;
  const words = splitWords((searchParams.get("q") ?? "").slice(0, 60));
  const locale = asLocale(searchParams.get("l") ?? "");
  const whole = find(words);
  // "campera JZ4694": solo cuentan las palabras del código.
  const hits = whole.length ? whole : find(words.filter((w) => /\d/.test(w)));
  return Response.json(hits.slice(0, 6).map((r) => ({ h: `/${locale}${r.h}`, n: r.name(locale) })), { headers: { "Cache-Control": "public, max-age=3600" } });
}
