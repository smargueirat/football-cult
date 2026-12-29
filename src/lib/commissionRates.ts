// Comisión estimada por tienda, como fracción del precio del producto.
//
// Sirven para DESEMPATAR (src/lib/offerOrder.ts: entre dos ofertas cuyo
// total con envío difiere <= 1 %, va primero la de mayor comisión; nunca
// por encima de una más barata) y para elegir qué bajada publicar antes en
// el canal. NO sirven para prometerle a nadie un ingreso concreto.
//
// Revisión 2026-10-09 (informe football-cult-review/2026-10-08/
// monetizacion.md, H12): Gigsberg, adidas ES/PT, Nike/Puma (Soicos) y los
// enlaces de Sovrn estaban mal; corregidos abajo con su fuente.
//
// CONTRASTADAS CONTRA DATOS REALES DE AWIN el 2026-09-28. El panel no
// publica el porcentaje de cada programa en un sitio parseable, pero sí
// publica algo mejor: el EPC medido (lo que ese anunciante paga por clic,
// promediado sobre TODOS los publishers de la red, así que ya mezcla
// comisión con tasa de conversión). Leído en el directorio, pestaña
// "Joined", región EUR:
//
//   anunciante          conversión    EPC
//   FansJerseyHub         10,57%    USD 0,43   <- el mejor con diferencia
//   adidas ES              3,90%    EUR 0,16
//   Foot-Store ES          2,36%    EUR 0,08
//   BSTN ES                1,91%    EUR 0,08
//   Forum Sport ES         2,22%    EUR 0,07
//   Sport is good ES       0,74%    EUR 0,03
//   Deporte Outlet ES      0,51%    EUR 0,01   <- el peor
//
// Dos correcciones que salieron de ahí, porque los había sobreestimado:
// Deporte Outlet y Sport is Good estaban en 6% y son, medidos, los dos
// que menos dejan por clic de toda nuestra lista.
//
// Y un porcentaje real, ese sí publicado en los términos de su programa:
// BSTN ES paga 8% a precio completo y 5% en rebajas (3% en lanzamientos,
// 4% a sitios de cupones). Como casi todo lo que mostramos de ellos está
// rebajado, 5% es el número que corresponde.
//
// RE-LEÍDO EL 2026-12-11 (mismo lugar, 12 programas ES unidos):
//   adidas ES 4,68% EUR 0,24 | FansJerseyHub 8,24% USD 0,35 | DAZN 1,60% EUR 0,14
//   BSTN ES 1,79% EUR 0,10 | Forum Sport 2,89% EUR 0,08 | Gigsberg 0,45% EUR 0,08
//   Movistar 1,43% EUR 0,06 | Foot-Store ES 1,15% EUR 0,04 (era 0,08)
//   Sport is good 0,44% EUR 0,02 | Decimas 1,05% EUR 0,02 | Deporte Outlet 0,46% EUR 0,01
// Cambios: Foot-Store 5->4 % (su EPC se partió a la mitad), Sport is Good
// 3->2 % (ahora empata con Decimas), Forum Sport 4->5 % (dobla a Foot-Store).
//
// Tarifas PUBLICADAS en Awin > Commission Rates (timeline, 2026-12-11):
//   Foot-Store ES/FR 7 | Sport is good ES/FR 7 | Deporte Outlet 8 | PlanetFoot 10
//   FansJerseyHub 10-15 | Clovis 8 | Como 2-12 | BSTN 0-8 | Reebok 0-8,23
//   adidas ES/PT/MX/CO 0-10, CL 0-15 | Forum Sport 0,1-5 | TicketNet UK/US 5
//   Decathlon IE 1,5 | Sportsafe UK 2 | Subside 2
// Donde hay EPC medido manda el EPC (refleja conversión y anulaciones: Foot-Store
// y Sport is Good publican 7 % pero dejan poco por clic). Sin EPC, la publicada.
//
// OJO con el EPC: es el promedio de la red, no el nuestro. Nuestro
// tráfico puede convertir distinto. Sirve para ordenar, que es para lo
// que se usa.
//
// Por qué existe este archivo: un clic a una bota deja del orden de
// cuatro veces lo que deja un clic a una camiseta de eBay (mediana €98 al
// 5% contra €56 al 2%), y eBay es el 64,6% de nuestras ofertas de
// camisetas. Sin esta tabla, todo el sitio trata igual a las dos.
//
// Ojo con "FutbolEmotion" y "Futbol Emotion": son la MISMA tienda escrita
// de dos formas distintas (la de botas y la de camisetas se cargaron por
// caminos distintos). Las dos claves están a propósito hasta que se
// unifique el nombre en los datos.
const RATES: Record<string, number> = {
  // eBay Partner Network: la tarifa más baja de todas las que tenemos, y
  // el mayor volumen del catálogo. Las tres variantes regionales pagan
  // igual. POR VERIFICAR en el panel de EPN: fuentes secundarias publican
  // ~4 % para "Clothing, Shoes & Accessories"; se deja 2 % hasta verlo.
  eBay: 0.02,
  "eBay ES": 0.02,
  "eBay IT": 0.02,
  // Reino Unido, agregado 2026-09-28 para el retro: es el mayor mercado de
  // camisetas retro y el que más anuncios del mismo modelo tiene.
  "eBay GB": 0.02,
  "eBay FR": 0.02,
  "eBay DE": 0.02,
  "eBay US": 0.02,

  // Awin, tiendas de fútbol especializadas.
  // Medido: EPC EUR 0,08. Las dos tiendas son el mismo minorista en dos
  // países, así que comparten tarifa.
  FootStoreES: 0.04,
  FootStoreFR: 0.04,
  // Medido: EPC EUR 0,03 y 0,74% de conversión -- de los más flojos.
  // Estaba en 0.06.
  SportIsGoodES: 0.02,
  SportIsGoodFR: 0.02,
  PlanetFoot: 0.1,
  // Medido: EPC EUR 0,01 y 0,51% de conversión, lo más bajo de toda
  // nuestra lista. Estaba en 0.06, que era una sobreestimación grande.
  DeporteOutlet: 0.02,
  DeporteOutletES: 0.02,
  FansJerseyHub: 0.08,

  // adidas ES: venta REAL del 2026-09-21 en Awin, EUR 6,63 sobre EUR 82,85
  // = 8 % (estaba en 6 %). PT es el mismo programa de adidas en Awin.
  AdidasES: 0.08,
  AdidasPT: 0.08,
  // adidas CL (Awin 79922, aprobado 2026-10-06): PROVISIONAL, sin EPC ni
  // venta medida todavía. 6 % = por debajo de lo medido en adidas ES, a
  // propósito. Revisar en el directorio de Awin cuando haya EPC.
  AdidasCL: 0.06,
  // Igual que AdidasCL (28-10): 6 % PROVISIONAL, sin dato publicado para MX/CO; revisar el EPC real en Awin.
  AdidasMX: 0.06,
  AdidasCO: 0.06,
  DecathlonIE: 0.015,
  // Publicado en sus propios términos: 8% a precio completo, 5% en
  // rebajas. Casi todo lo que mostramos de ellos está rebajado.
  BSTNIT: 0.05,
  BSTNUK: 0.05,
  GigasportDE: 0.05,
  GigasportCH: 0.05,
  GigasportFR: 0.05,
  // TradeTracker, publicado en cada campaña (leído 2026-12-11): 3,5 % en las tres.
  FutbolEmotion: 0.035,
  "Futbol Emotion": 0.035,
  ForumSport: 0.05,
  "Futbol Factory": 0.035,
  ClovisCalcadosBR: 0.08,
  // Awin aid 121508, aprobado 2026-10-04: 8,23% publicado.
  "Reebok DE": 0.08,
  // Awin aid 121516, aprobado 2026-10-25: 8,23% publicado.
  "Reebok UK": 0.08,
  // Umbro UK (impact.com, programa 60189): "Online Sale 8%" en el marketplace, 2026-11-18.
  "Umbro UK": 0.08,
  // Subside Sports (Awin 130968, aprobado 2026-12-03): 2,00 % publicado en Commission Rates.
  "Subside Sports": 0.02,
  // Sportsafe UK (Awin 118941, aprobado 2026-10-27): PROVISIONAL, sin tarifa
  // publicada ni EPC medido todavía; la de por defecto. Revisar en Awin.
  "Sportsafe UK": 0.02,

  // Entradas: porcentaje parecido al retail pero sobre un ticket medio de
  // €91, así que por clic paga más que una camiseta.
  FootballTicketNetUK: 0.05,
  FootballTicketNetUS: 0.05,
  // Gigsberg ES: EPC EUR 0,11 con 0,47 % de conversión (Awin, 2026-09-28)
  // => EPC/conversión = ~EUR 23 de comisión por pedido. Con la entrada
  // mediana de Gigsberg en EUR 103 (tickets.ts, 2026-10-09) y pedidos de ~2
  // entradas, eso es ~11 %. Estaba en 1 %, que la subestimaba ~20 veces.
  Gigsberg: 0.1,

  // Tiendas oficiales de club (Rakuten y programas propios).
  SantosStore: 0.05,
  ComoFCShop: 0.05,
  InterStore: 0.05,
  "Shop Real Betis": 0.035,
  CruzeiroStore: 0.05,
  LojaPST: 0.05,
  ShopTimao: 0.05,

  Amazon: 0.03,
  "Amazon US": 0.03,

  // Nike CL/AR y Puma AR: programas de Soicos (cuenta aprobada 2026-08-27,
  // aid 56058, pid 14271/14661/14084; patrón de enlace en
  // scripts/catalog-mining/README.md "Soicos"). Estaban en 0 ("sin
  // programa"), falso. Soicos no publica la tarifa: se usa la de por
  // defecto (3 %). OJO: las botas de estas tiendas todavía llevan el enlace
  // directo, sin envolver con Soicos (monetizacion.md H10).
  NikeCL: 0.03,
  NikeAR: 0.03,
  PumaAR: 0.03,
  // Pro:Direct España y Reino Unido: enlace directo. Lo monetizaba Skimlinks,
  // que rechazó el sitio y se retiró (2026-12-16): ya no paga nada, así que va
  // como tienda "Sin comisión" (decisión del dueño, 2026-12-16). Su programa
  // en Awin (ID 6667) figura inactivo al 2026-09-29.
  "Pro:Direct ES": 0,
  "Pro:Direct Soccer": 0,
  // Tiendas SIN acuerdo (2026-12-15, decisión del dueño): se muestran
  // siempre, solo para comparar, con la etiqueta "Sin comisión"
  // (NoCommissionTag). 0 explícito: el 3 % por defecto les haría ganar
  // desempates contra tiendas que sí pagan.
  Futbolmania: 0,
  Unisport: 0,
  Newsport: 0,
  "Tienda River": 0,
  "Boca Shop": 0,
  "Open Sports": 0,
  Sporting: 0,
  Sportotal: 0,
  Dexter: 0,
  "Stock Center": 0,
  // Enlaces sovrn.co (Sovrn Commerce): SÍ monetizan (estaban en 0); tarifa
  // no publicada, se usa la de por defecto.
  "Classic Football Shirts": 0.03,
  "UK Soccer Shop": 0.03,
};

// Conservador a propósito: una tienda que no está en la tabla no debería
// ganarle el primer puesto a una que sí conocemos.
const DEFAULT_RATE = 0.03;

/** Tienda que no nos paga nada (tarifa 0 explícita): se marca en la web. */
export const noCommissionStores = (): string[] => Object.keys(RATES).filter((k) => RATES[k] === 0);

export function isNoCommissionStore(store: string): boolean {
  return RATES[store] === 0;
}

export function commissionRate(store: string): number {
  return RATES[store] ?? DEFAULT_RATE;
}

/** Comisión estimada de una oferta, en su propia moneda. */
export function estimatedCommission(offer: { store: string; price: number }): number {
  return offer.price * commissionRate(offer.store);
}
