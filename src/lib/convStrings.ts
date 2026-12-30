import type { Locale } from "@/lib/i18n/translations";

// Textos de los botones directos a tienda, las alternativas y la captura de
// vuelta (alertas + Telegram), 2026-10-16. Aparte de translations.ts para no
// tocar su interfaz de 3.000 líneas. /es: español de España (tú).
export const CONV: Record<
  Locale,
  {
    dealsEyebrow: string;
    dealsTitle: string;
    dealsSub: string;
    /** Botón con precio: "Ver en {store} — {price}". */
    goWithPrice: string;
    goStore: string;
    totalWithShipping: string;
    /** Junto a la tienda del CTA cuando le quedan pocas tallas: "Tallas: S, M". */
    onlySizes: string;
    /** Debajo del CTA cuando gana una réplica: "Oficial: 73,62 € en AdidasES". */
    officialAlt: string;
    /** Chapas de oferta en fichas vintage (<= 2006). */
    eraOriginal: string;
    eraReissue: string;
    /** Ficha: qué es cada versión (jugador / aficionado), 2026-12-18. */
    versionHelpTitle: string;
    versionHelp: string;
    /** Primer círculo de la fila de secciones del home. */
    seasonTile: string;
    seasonNew: string;
    before: string;
    lowestInDays: string;
    altSoldOut: string;
    altNoShip: string;
    sectionNoShip: string;
    noGearMatch: string;
    searchAll: string;
    cardNoShip: string;
    shipOnly: string;
    shipAll: string;
    shipNone: string;
    shipShowAll: string;
    shipShowOnly: string;
    altCheaper: string;
    details: string;
    alertTitle: string;
    alertBody: string;
    tgTeam: string;
    tgChannel: string;
    dropsCaptureTitle: string;
    dropsCaptureBody: string;
    tgBot: string;
  }
> = {
  es: {
    dealsEyebrow: "Hoy",
    dealsTitle: "Mejores ofertas de hoy",
    dealsSub: "Bajadas comprobadas en nuestro registro y mínimos de varias semanas, en tiendas oficiales. Un toque y estás en la tienda.",
    goWithPrice: "Ver en {store} — {price}",
    goStore: "Ver en {store}",
    totalWithShipping: "Total con envío",
    onlySizes: "Tallas: {sizes}",
    officialAlt: "Oficial: {price} en {store}",
    eraOriginal: "De época (segunda mano)",
    eraReissue: "Reedición",
    versionHelpTitle: "¿Versión jugador o aficionado?",
    versionHelp: "Aficionado: la que se vende para la grada (adidas y Puma la llaman Replica o Fan, Nike Stadium), con corte normal y tejido estándar. Jugador: la que se usa en el campo (adidas y Puma Authentic, Nike Match o Aero-Fit, Kappa Kombat Pro), con corte ajustado y tejido más técnico; suele costar entre 30 y 60 € más. Son prendas distintas, así que comparamos cada una por separado. Lo sacamos del nombre que pone cada tienda; si no lo dice, la contamos como de aficionado, salvo que su precio sea claramente el de la de jugador.",
    seasonTile: "Temporada 2026/27",
    seasonNew: "Nuevas",
    before: "Antes {price}",
    lowestInDays: "Precio más bajo en {days} días",
    altSoldOut: "Agotada aquí: alternativas con precio directo",
    altNoShip: "Alternativas que sí envían a {country}",
    sectionNoShip: "Ninguna tienda de esta sección envía a {country} por ahora. Puedes cambiar el país con la bandera de arriba.",
    noGearMatch: "Nada coincide con esa búsqueda o esos filtros.",
    searchAll: "Buscar en todo el catálogo",
    cardNoShip: "No envía a {country} por ahora",
    shipOnly: "De estas ofertas, {n} de {total} envían a {country}: te mostramos solo esas.",
    shipAll: "Estás viendo todas, también las que no envían a {country}.",
    shipNone: "Son ofertas de tiendas que no envían a {country}.",
    shipShowAll: "Ver todas",
    shipShowOnly: "Solo las que envían a {country}",
    altCheaper: "Parecidas y más baratas",
    details: "Ver ficha",
    alertTitle: "¿Todavía no? Te avisamos si baja",
    alertBody: "Un correo cuando baje de precio. Sin cuenta: confirmas el correo una vez y te das de baja con un clic.",
    tgTeam: "Avisos de {team} en Telegram",
    tgChannel: "Canal de bajadas en Telegram",
    dropsCaptureTitle: "Que las bajadas te lleguen solas",
    dropsCaptureBody: "Las bajadas del día en nuestro canal de Telegram, avisos de tu equipo con el bot, o un correo cuando baje la camiseta o la bota que quieras (botón «Avísame» en cada ficha).",
    tgBot: "Avisos de tu equipo (bot de Telegram)",
  },
  en: {
    dealsEyebrow: "Today",
    dealsTitle: "Today's best deals",
    dealsSub: "Price drops verified in our own records and multi-week lows, at official stores. One tap and you're at the store.",
    goWithPrice: "View at {store} — {price}",
    goStore: "View at {store}",
    totalWithShipping: "Total incl. shipping",
    onlySizes: "Sizes: {sizes}",
    officialAlt: "Official: {price} at {store}",
    eraOriginal: "Vintage (second-hand)",
    eraReissue: "Reissue",
    versionHelpTitle: "Player or fan version?",
    versionHelp: "Fan: the one sold for the stands (adidas and Puma call it Replica or Fan, Nike Stadium), with a regular fit and standard fabric. Player: the one worn on the pitch (adidas and Puma Authentic, Nike Match or Aero-Fit, Kappa Kombat Pro), with a slim fit and more technical fabric; it usually costs €30-60 more. They are different shirts, so we compare each one separately. We take it from the name each store uses; if it does not say, we count it as the fan version unless its price is clearly that of the player one.",
    seasonTile: "2026/27 season",
    seasonNew: "New",
    before: "Was {price}",
    lowestInDays: "Lowest price in {days} days",
    altSoldOut: "Sold out here: alternatives with a direct price",
    altNoShip: "Alternatives that do ship to {country}",
    sectionNoShip: "No store in this section ships to {country} yet. You can change the country with the flag at the top.",
    noGearMatch: "Nothing matches that search or those filters.",
    searchAll: "Search the whole catalogue",
    cardNoShip: "Doesn't ship to {country} yet",
    shipOnly: "{n} of these {total} deals ship to {country}: we only show those.",
    shipAll: "You're seeing all of them, including the ones that don't ship to {country}.",
    shipNone: "These deals are from stores that don't ship to {country}.",
    shipShowAll: "Show all",
    shipShowOnly: "Only those shipping to {country}",
    altCheaper: "Similar and cheaper",
    details: "See details",
    alertTitle: "Not yet? We'll tell you when it drops",
    alertBody: "One email when the price drops. No account: confirm your email once, unsubscribe in one click.",
    tgTeam: "{team} alerts on Telegram",
    tgChannel: "Price-drop channel on Telegram",
    dropsCaptureTitle: "Get the drops delivered",
    dropsCaptureBody: "Today's drops on our Telegram channel, your team's alerts through the bot, or an email when the shirt or boot you want gets cheaper (the “Notify me” button on every product page).",
    tgBot: "Your team's alerts (Telegram bot)",
  },
  pt: {
    dealsEyebrow: "Hoje",
    dealsTitle: "Melhores ofertas de hoje",
    dealsSub: "Quedas de preço verificadas no nosso registo e mínimos de várias semanas, em lojas oficiais. Um toque e está na loja.",
    goWithPrice: "Ver na {store} — {price}",
    goStore: "Ver na {store}",
    totalWithShipping: "Total com envio",
    onlySizes: "Tamanhos: {sizes}",
    officialAlt: "Oficial: {price} na {store}",
    eraOriginal: "Da época (usada)",
    eraReissue: "Reedição",
    versionHelpTitle: "Versão jogador ou adepto?",
    versionHelp: "Adepto: a que se vende para a bancada (a adidas e a Puma chamam-lhe Replica ou Fan, a Nike Stadium), com corte normal e tecido padrão. Jogador: a que se usa em campo (adidas e Puma Authentic, Nike Match ou Aero-Fit, Kappa Kombat Pro), com corte justo e tecido mais técnico; costuma custar entre 30 e 60 € mais. São peças diferentes, por isso comparamos cada uma em separado. Tiramos isto do nome que cada loja usa; se não o diz, contamo-la como de adepto, a não ser que o preço seja claramente o da de jogador.",
    seasonTile: "Temporada 2026/27",
    seasonNew: "Novas",
    before: "Antes {price}",
    lowestInDays: "Preço mais baixo em {days} dias",
    altSoldOut: "Esgotada aqui: alternativas com preço direto",
    altNoShip: "Alternativas que enviam para {country}",
    sectionNoShip: "Nenhuma loja desta seção envia para {country} por enquanto. Você pode mudar o país na bandeira acima.",
    noGearMatch: "Nada corresponde a essa busca ou a esses filtros.",
    searchAll: "Buscar em todo o catálogo",
    cardNoShip: "Não envia para {country} por enquanto",
    shipOnly: "Destas ofertas, {n} de {total} enviam para {country}: mostramos só essas.",
    shipAll: "Você está vendo todas, também as que não enviam para {country}.",
    shipNone: "São ofertas de lojas que não enviam para {country}.",
    shipShowAll: "Ver todas",
    shipShowOnly: "Só as que enviam para {country}",
    altCheaper: "Parecidas e mais baratas",
    details: "Ver ficha",
    alertTitle: "Ainda não? Avisamos quando baixar",
    alertBody: "Um e-mail quando o preço baixar. Sem conta: confirma o e-mail uma vez e cancela com um clique.",
    tgTeam: "Avisos do {team} no Telegram",
    tgChannel: "Canal de quedas de preço no Telegram",
    dropsCaptureTitle: "Receba as quedas de preço sem procurar",
    dropsCaptureBody: "As quedas do dia no nosso canal do Telegram, avisos do seu time pelo bot, ou um e-mail quando a camisa ou chuteira que quer ficar mais barata (botão «Avise-me» em cada ficha).",
    tgBot: "Avisos do seu time (bot do Telegram)",
  },
  fr: {
    dealsEyebrow: "Aujourd'hui",
    dealsTitle: "Meilleures offres du jour",
    dealsSub: "Baisses vérifiées dans notre propre historique et prix les plus bas depuis plusieurs semaines, en boutiques officielles. Un clic et vous êtes en boutique.",
    goWithPrice: "Voir chez {store} — {price}",
    goStore: "Voir chez {store}",
    totalWithShipping: "Total livraison incluse",
    onlySizes: "Tailles : {sizes}",
    officialAlt: "Officiel : {price} chez {store}",
    eraOriginal: "D'époque (occasion)",
    eraReissue: "Réédition",
    versionHelpTitle: "Version joueur ou supporter ?",
    versionHelp: "Supporter : celle vendue pour les tribunes (adidas et Puma l'appellent Replica ou Fan, Nike Stadium), coupe normale et tissu standard. Joueur : celle portée sur le terrain (adidas et Puma Authentic, Nike Match ou Aero-Fit, Kappa Kombat Pro), coupe ajustée et tissu plus technique ; elle coûte en général 30 à 60 € de plus. Ce sont deux maillots différents, donc nous comparons chacun séparément. Nous le tirons du nom donné par chaque boutique ; s'il ne le dit pas, nous la comptons comme version supporter, sauf si son prix est clairement celui de la version joueur.",
    seasonTile: "Saison 2026/27",
    seasonNew: "Nouveaux",
    before: "Avant {price}",
    lowestInDays: "Prix le plus bas depuis {days} jours",
    altSoldOut: "Épuisé ici : alternatives avec prix direct",
    altNoShip: "Alternatives livrées vers : {country}",
    sectionNoShip: "Aucune boutique de cette rubrique ne livre vers ce pays pour l'instant : {country}. Vous pouvez changer de pays avec le drapeau en haut.",
    noGearMatch: "Rien ne correspond à cette recherche ou à ces filtres.",
    searchAll: "Chercher dans tout le catalogue",
    cardNoShip: "Pas de livraison pour l'instant : {country}",
    shipOnly: "{n} de ces {total} offres sont livrées dans votre pays ({country}) : nous n'affichons que celles-là.",
    shipAll: "Vous voyez toutes les offres, y compris celles non livrées dans votre pays ({country}).",
    shipNone: "Ces offres viennent de boutiques qui ne livrent pas dans votre pays ({country}).",
    shipShowAll: "Tout voir",
    shipShowOnly: "Seulement celles livrées : {country}",
    altCheaper: "Similaires et moins chers",
    details: "Voir la fiche",
    alertTitle: "Pas encore ? On vous prévient si ça baisse",
    alertBody: "Un e-mail quand le prix baisse. Sans compte : vous confirmez l'e-mail une fois, désinscription en un clic.",
    tgTeam: "Alertes {team} sur Telegram",
    tgChannel: "Canal des baisses sur Telegram",
    dropsCaptureTitle: "Recevez les baisses sans chercher",
    dropsCaptureBody: "Les baisses du jour sur notre canal Telegram, les alertes de votre équipe via le bot, ou un e-mail quand le maillot ou la chaussure que vous voulez baisse (bouton « Prévenez-moi » sur chaque fiche).",
    tgBot: "Alertes de votre équipe (bot Telegram)",
  },
  it: {
    dealsEyebrow: "Oggi",
    dealsTitle: "Le migliori offerte di oggi",
    dealsSub: "Ribassi verificati nel nostro storico e minimi di più settimane, in negozi ufficiali. Un tocco e sei nel negozio.",
    goWithPrice: "Vedi su {store} — {price}",
    goStore: "Vedi su {store}",
    totalWithShipping: "Totale con spedizione",
    onlySizes: "Taglie: {sizes}",
    officialAlt: "Ufficiale: {price} su {store}",
    eraOriginal: "D'epoca (usata)",
    eraReissue: "Riedizione",
    versionHelpTitle: "Versione giocatore o tifoso?",
    versionHelp: "Tifoso: quella venduta per gli spalti (adidas e Puma la chiamano Replica o Fan, Nike Stadium), con vestibilità normale e tessuto standard. Giocatore: quella usata in campo (adidas e Puma Authentic, Nike Match o Aero-Fit, Kappa Kombat Pro), con vestibilità aderente e tessuto più tecnico; di solito costa tra 30 e 60 € in più. Sono maglie diverse, quindi le confrontiamo separatamente. Lo ricaviamo dal nome usato da ogni negozio; se non lo dice, la contiamo come versione tifoso, a meno che il prezzo non sia chiaramente quello della versione giocatore.",
    seasonTile: "Stagione 2026/27",
    seasonNew: "Nuove",
    before: "Prima {price}",
    lowestInDays: "Prezzo più basso in {days} giorni",
    altSoldOut: "Esaurita qui: alternative con prezzo diretto",
    altNoShip: "Alternative che spediscono in {country}",
    sectionNoShip: "Nessun negozio di questa sezione spedisce in {country} per ora. Puoi cambiare paese con la bandiera in alto.",
    noGearMatch: "Nessun risultato per questa ricerca o questi filtri.",
    searchAll: "Cerca in tutto il catalogo",
    cardNoShip: "Per ora non spedisce in {country}",
    shipOnly: "Di queste offerte, {n} su {total} spediscono in {country}: mostriamo solo quelle.",
    shipAll: "Stai vedendo tutte le offerte, anche quelle che non spediscono in {country}.",
    shipNone: "Sono offerte di negozi che non spediscono in {country}.",
    shipShowAll: "Vedi tutte",
    shipShowOnly: "Solo quelle che spediscono in {country}",
    altCheaper: "Simili e più economici",
    details: "Vedi scheda",
    alertTitle: "Non ancora? Ti avvisiamo se scende",
    alertBody: "Un'e-mail quando il prezzo scende. Senza account: confermi l'e-mail una volta e ti cancelli con un clic.",
    tgTeam: "Avvisi {team} su Telegram",
    tgChannel: "Canale dei ribassi su Telegram",
    dropsCaptureTitle: "Ricevi i ribassi senza cercarli",
    dropsCaptureBody: "I ribassi del giorno sul nostro canale Telegram, gli avvisi della tua squadra con il bot, o un'e-mail quando la maglia o lo scarpino che vuoi scende di prezzo (pulsante «Avvisami» in ogni scheda).",
    tgBot: "Avvisi della tua squadra (bot Telegram)",
  },
};

/** "Busca una bota, una marca... (Ej: Predator, Puma)" -> rótulo "Busca una bota, una marca" y ejemplo "Ej: Predator, Puma":
 *  el rótulo era siempre "tu selección, club o liga" (también en guantes y botas) y en el celular el texto largo se cortaba. */
export function splitPlaceholder(s: string): { label: string; example: string } {
  const [label, rest = ""] = s.split("... (");
  return { label, example: rest.replace(/\)$/, "") };
}
