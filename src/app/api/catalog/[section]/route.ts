import { products } from "@/data/products";
import { bootProducts } from "@/data/boots";

// Catálogo completo de camisetas y botas para SearchExplorer (ver
// catalogSeed.ts). JSON estático del build; la URL lleva ?v= con un hash de
// los datos, así que el navegador lo guarda un año.
export const dynamic = "force-static";
export const dynamicParams = false;

const DATA = { jerseys: products, boots: bootProducts };

export function generateStaticParams() {
  return Object.keys(DATA).map((section) => ({ section }));
}

export async function GET(_request: Request, { params }: { params: Promise<{ section: string }> }) {
  const { section } = await params;
  return Response.json(DATA[section as keyof typeof DATA], {
    headers: { "Cache-Control": "public, max-age=31536000, immutable" },
  });
}
