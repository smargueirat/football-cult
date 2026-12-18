import { NextRequest, NextResponse } from "next/server";
import { findProduct } from "@/data/products";
import { bootProducts } from "@/data/boots";
import { gloveProducts } from "@/data/gloves";
import { ballProducts } from "@/data/balls";
import { ticketProducts } from "@/data/tickets";
import { apparelProducts } from "@/data/apparel";
import { withMpnVersions } from "@/lib/jerseyVersionResolve";
import { mpnFor } from "@/lib/offerGtin";
import type { CatalogItem } from "@/lib/useItems";

// Favoritos, comparar, vistos y los dos paneles piden acá SOLO los ids que
// tienen guardados. Antes importaban los seis catálogos al navegador (9,4 MB
// de JS en /favoritos, medido 12-18) para mostrar un puñado de fichas.
const byId = <T extends { id: string }>(xs: T[]) => new Map(xs.map((x) => [x.id, x]));
const boots = byId(bootProducts);
const gloves = byId(gloveProducts);
const balls = byId(ballProducts);
const tickets = byId(ticketProducts);
const apparel = byId(apparelProducts);

function lookup(id: string): CatalogItem | undefined {
  // Mismo orden que antes en el cliente; las camisetas resuelven ids renombrados.
  const product = findProduct(id);
  if (product) return { kind: "jersey", product: withMpnVersions(product, mpnFor) };
  const boot = boots.get(id);
  if (boot) return { kind: "boot", boot };
  const glove = gloves.get(id);
  if (glove) return { kind: "glove", glove };
  const ball = balls.get(id);
  if (ball) return { kind: "ball", ball };
  const ticket = tickets.get(id);
  if (ticket) return { kind: "ticket", ticket };
  const item = apparel.get(id);
  if (item) return { kind: "apparel", apparel: item };
}

// POST y no GET: una lista larga de favoritos no entra en una URL.
export async function POST(req: NextRequest) {
  const body = (await req.json().catch(() => null)) as { ids?: unknown } | null;
  const ids = Array.isArray(body?.ids) ? body.ids.filter((x): x is string => typeof x === "string").slice(0, 500) : null;
  if (!ids) return NextResponse.json({}, { status: 400 });
  const out: Record<string, CatalogItem> = {};
  for (const id of ids) {
    const item = lookup(id);
    if (item) out[id] = item;
  }
  return NextResponse.json(out);
}
