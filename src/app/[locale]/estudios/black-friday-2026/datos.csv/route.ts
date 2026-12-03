import fs from "node:fs";
import path from "node:path";
import { LOCALES } from "@/lib/i18n/locales";

// Tabla completa del estudio (una fila por oferta), regenerada con
// scripts/catalog-mining/black_friday_study.mts. Estática: se lee en build.
export const dynamic = "force-static";

export function generateStaticParams() {
  return LOCALES.map((locale) => ({ locale }));
}

export function GET() {
  const csv = fs.readFileSync(path.join(process.cwd(), "src/data/blackFriday2026.csv"), "utf-8");
  return new Response(csv, {
    headers: {
      "content-type": "text/csv; charset=utf-8",
      "content-disposition": 'attachment; filename="football-cult-black-friday-2026.csv"',
    },
  });
}
