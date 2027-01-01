export type Locale = "es" | "en" | "pt" | "fr" | "it";

export const locales: Locale[] = ["es", "en", "pt", "fr", "it"];

export interface Translations {
  brand: string;
  brandTagline: string;
  nav: {
    search: string;
    categories: string;
    catalog: string;
    about: string;
    contact: string;
    login: string;
    favorites: string;
    shipTo: string;
  };
  countryPanel: {
    title: string;
    note: string;
    notAvailable: string;
    searchPlaceholder: string;
    noMatches: string;
  };
  favoritesPanel: {
    empty: string;
    title: string;
    viewAll: string;
  };
  favoritesPage: {
    title: string;
    empty: string;
    browse: string;
    priceAlertNote: string;
  };
  loginPanel: {
    title: string;
    text: string;
    googleCta: string;
    or: string;
    emailPlaceholder: string;
    emailCta: string;
    emailSending: string;
    emailSent: string;
    emailError: string;
    signedInAs: string;
    signOut: string;
    favoritesGateTitle: string;
    favoritesGateText: string;
  };
  categoriesMenu: {
    national: string;
    nationalDesc: string;
    clubs: string;
    clubsDesc: string;
    retro: string;
    retroDesc: string;
    soon: string;
  };
  hero: {
    eyebrow: string;
    title: string;
    subtitle: string;
    cta: string;
    /** Cabecera de la home: H1 corto con la consulta clave (h1 + h1Accent),
     *  subtítulo con las cifras reales ({n} productos, {s} tiendas), línea de
     *  confianza y, en `cats`, los rótulos de los accesos de HOME_CATS (mismo
     *  orden: botas, clubes, selecciones, guantes, balones, ropa). */
    h1: string;
    h1Accent: string;
    h1Sub: string;
    cats: string[];
    h1Free: string;
    trustShipping: string;
    searchPlaceholder: string;
    searchCta: string;
    searchTry: string;
  };
  heroSlides: {
    eyebrow: string;
    title: string;
    subtitle: string;
    cta: string;
  }[];
  featured: {
    eyebrow: string;
    title: string;
  };
  sections: {
    vintage: string;
  };
  steps: {
    title1: string;
    text1: string;
    title2: string;
    text2: string;
    title3: string;
    text3: string;
  };
  search: {
    label: string;
    placeholder: string;
    placeholderBoots: string;
    placeholderTickets: string;
    placeholderGear: string;
    noResults: string;
    allCategories: string;
    categoryNational: string;
    categoryClubs: string;
    typeLabel: string;
    seasonLabel: string;
    ageGroupLabel: string;
    ageGroupMen: string;
    ageGroupWomen: string;
    ageGroupKids: string;
    quickSelectLabel: string;
    clearAria: string;
    resultsCount: string;
    resultsCountBoots: string;
    resultsCountAll: string;
    sortLabel: string;
    sortRelevance: string;
    sortPriceAsc: string;
    sortPriceDesc: string;
    sortNewest: string;
    sortOldest: string;
    filtersButton: string;
    showResults: string;
    brandLabel: string;
    loadMore: string;
    sizeLabel: string;
    bootSizeLabel: string;
    bootTierLabel: string;
    bootGroundTypeLabel: string;
    colorLabel: string;
    colorBlack: string;
    colorWhite: string;
    colorGray: string;
    colorRed: string;
    colorOrange: string;
    colorYellow: string;
    colorGreen: string;
    colorTeal: string;
    colorBlue: string;
    colorNavy: string;
    colorPurple: string;
    colorPink: string;
    priceRangeLabel: string;
    clearFilters: string;
  };
  product: {
    bestPrice: string;
    in: string;
    outOfStockLabel: string;
    buy: string;
    soldOut: string;
    viewStores: string;
    hideStores: string;
    onlyIn: string;
    comparingStores: string;
    sizesRange: string;
    cardCompare: string;
    cardSaving: string;
    shippingIncluded: string;
    shippingNotIncluded: string;
  };
  detail: {
    backToCatalog: string;
    chooseSize: string;
    allSizes: string;
    notAvailableInSize: string;
    notAvailableInCountry: string;
    allSoldOut: string;
    soldOutTitle: string;
    soldOutAlternatives: string;
    storesCompared: string;
    storesComparedOne: string;
    priceHistoryLabel: string;
    basePrice: string;
    shipping: string;
    total: string;
    viewInStore: string;
    photoPlaceholder: string;
    currencyNote: string;
    replicaBadge: string;
    marketplaceBadge: string;
    marketplaceHint: string;
    trustLine: string;
    trustLink: string;
    manufacturerCode: string;
    bestPriceBadge: string;
    bestOfficialBadge: string;
    retroBadge: string;
    from: string;
    viewFullComparison: string;
    sameTeamEyebrow: string;
    sameTeamTitle: string;
    sameSizeEyebrow: string;
    sameSizeTitle: string;
    realShippingTo: string;
    importCharges: string;
    checkingRealShipping: string;
    includedInTotal: string;
    authenticityGuideLink: string;
    pricesUpdatedOn: string;
    priceAlertCtaOff: string;
    priceAlertCtaOn: string;
    priceAlertPrompt: string;
    priceAlertPlaceholder: string;
    priceAlertSubmit: string;
    priceAlertDone: string;
    priceAlertConfirm: string;
    priceAlertError: string;
    savings: string;
    savingsVsMedian: string;
    goToStore: string;
    priceMinLine: string;
    priceBelowMedian: string;
    priceAboveMedian: string;
    priceStable: string;
    versionPlayer: string;
    versionFan: string;
  };
  footer: {
    about: string;
    contact: string;
    privacy: string;
    terms: string;
    sizeGuide: string;
    authenticity: string;
    brazil: string;
    argentina: string;
    france: string;
    italy: string;
    disclaimer: string;
    priceStudy: string;
    catalogIndex: string;
  };
  about: {
    title: string;
    p1: string;
    p2: string;
    p3: string;
    howTitle: string;
    how: string[];
    p4: string;
    legalNote: string;
    legalLink: string;
    moneyLink: string;
  };
  sizeGuide: {
    title: string;
    intro: string;
    fitTitle: string;
    fitText: string;
    measureTitle: string;
    measureText: string;
    brandsTitle: string;
    brandsText: string;
    kidsTitle: string;
    kidsText: string;
    note: string;
  };
  authenticity: {
    title: string;
    intro: string;
    termsTitle: string;
    termsText: string;
    redFlagsTitle: string;
    redFlagsText: string;
    ourBadgeTitle: string;
    ourBadgeText: string;
    note: string;
  };
  brazil: {
    title: string;
    intro: string;
    storesTitle: string;
    storesText: string;
    clubsTitle: string;
    clubsText: string;
    heritageTitle: string;
    heritageText: string;
    note: string;
  };
  argentina: {
    title: string;
    intro: string;
    comparisonTitle: string;
    comparisonText: string;
    retroTitle: string;
    retroText: string;
    heritageTitle: string;
    heritageText: string;
    note: string;
  };
  france: {
    title: string;
    intro: string;
    comparisonTitle: string;
    comparisonText: string;
    retroTitle: string;
    retroText: string;
    heritageTitle: string;
    heritageText: string;
    note: string;
  };
  italy: {
    title: string;
    intro: string;
    comparisonTitle: string;
    comparisonText: string;
    retroTitle: string;
    retroText: string;
    heritageTitle: string;
    heritageText: string;
    note: string;
  };
  /** Texto del enlace a la guía de retro, en la cabecera de /retro. */
  retroGuideLink: string;
  priceDrop: {
    eyebrow: string;
    title: string;
    badge: string;
    filterLabel: string;
    // Canal de Telegram: se ofrece justo acá, donde el visitante ya está
    // mirando bajadas de precio, que es el único momento en que suscribirse
    // a un canal de bajadas de precio tiene sentido.
    channelCta: string;
    channelLink: string;
  };
  heritage: {
    eyebrow: string;
    title: string;
    sourceLabel: string;
  };
  contact: {
    title: string;
    p1: string;
    emailLabel: string;
    nameLabel: string;
    namePlaceholder: string;
    messageLabel: string;
    messagePlaceholder: string;
    submit: string;
    submitting: string;
    success: string;
    error: string;
    orEmail: string;
  };
  privacy: {
    title: string;
    updated: string;
    intro: string;
    collectTitle: string;
    collectText: string;
    affiliateTitle: string;
    affiliateText: string;
    thirdPartyTitle: string;
    thirdPartyText: string;
    contactTitle: string;
    contactText: string;
  };
  terms: {
    title: string;
    updated: string;
    whatTitle: string;
    whatText: string;
    accuracyTitle: string;
    accuracyText: string;
    ordersTitle: string;
    ordersText: string;
    affiliateTitle: string;
    affiliateText: string;
  };
  notFound: {
    title: string;
    text: string;
    cta: string;
  };
  recentlyViewed: {
    title: string;
    empty: string;
  };
  share: {
    button: string;
    copied: string;
  };
  reportProduct: {
    button: string;
    modalTitle: string;
    modalIntro: string;
    reasonLabel: string;
    reasonWrongPhoto: string;
    reasonWrongPrice: string;
    reasonWrongName: string;
    reasonBrokenLink: string;
    reasonOther: string;
    detailsLabel: string;
    detailsPlaceholder: string;
    submit: string;
    submitting: string;
    success: string;
    error: string;
    cancel: string;
  };
  compare: {
    add: string;
    remove: string;
    barTitle: string;
    viewComparison: string;
    clearAll: string;
    maxReached: string;
    pageTitle: string;
    empty: string;
    store: string;
    price: string;
    shippingCost: string;
    taxes: string;
    taxesIncluded: string;
    freeShipping: string;
    shippingToCheck: string;
    total: string;
    sellersLabel: string;
    noSellers: string;
    sizes: string;
    viewProduct: string;
  };
  botas: {
    navLabel: string;
    exploreSections: string;
    pageTitle: string;
    pageSubtitle: string;
    badge: string;
    from: string;
    bestPrice: string;
    shippingIncluded: string;
    sizesEU: string;
    freeShipping: string;
    shippingCost: string;
    viewOffer: string;
    differentPhotosNote: string;
    shippingCalculatedAtStore: string;
    sectionAll: string;
    sectionJerseys: string;
    sectionBoots: string;
    // Etiquetas del filtro Tier de botas. Antes vivían hardcodeadas en
    // español en src/lib/bootTier.ts (BOOT_TIER_LABEL), así que en
    // inglés/francés/etc. el filtro mostraba "Súper Élite", "Iniciación"
    // -- reportado real por el usuario 2026-09-24.
    tiers: { "1+": string; "1": string; "2": string; "3": string; "4": string };
    // Etiquetas + tooltip del filtro Tipo de suela. Mismo problema que
    // tiers: BOOT_GROUND_TYPE_INFO estaba hardcodeado en español.
    grounds: Record<"FG" | "AG" | "SG" | "TF" | "MG" | "IC", { label: string; description: string }>;
    // Chip "Adulto" del filtro Edad de botas (el de niño reusa search.ageGroupKids).
    ageAdult: string;
  };
  guantes: {
    navLabel: string;
    pageTitle: string;
    pageSubtitle: string;
    badge: string;
    sizeLabel: string;
  };
  pelotas: {
    navLabel: string;
    pageTitle: string;
    pageSubtitle: string;
    badge: string;
    sizeLabel: string;
  };
  tickets: {
    navLabel: string;
    pageTitle: string;
    /** H1 de /tickets con la intención de búsqueda ("comparateur billets
     *  foot", posición 2,2); pageTitle sigue siendo el nombre corto (migas). */
    pageH1: string;
    pageSubtitle: string;
    clubLabel: string;
    leagueLabel: string;
    venueLabel: string;
    cityLabel: string;
    dateLabel: string;
    dateFromLabel: string;
    dateToLabel: string;
    soonestFirst: string;
    latestFirst: string;
    singleSourceList: string;
    partialSourceList: string;
    singleSourceDetail: string;
    sameShopNote: string;
  };
  ropa: {
    navLabel: string;
    pageTitle: string;
    pageSubtitle: string;
    typeLabel: string;
    types: { shorts: string; jacket: string; pants: string; socks: string; sweatshirt: string; polo: string; set: string; tshirt: string; shinguards: string; bag: string; armband: string; baselayer: string };
  };
  entrenamiento: {
    navLabel: string;
    pageTitle: string;
    pageSubtitle: string;
    typeLabel: string;
    types: { conos: string; petos: string; redes: string; elasticos: string; material: string; tactica: string; silbatos: string; aros: string; vallas: string; escaleras: string; marcadores: string; porterias: string; infladores: string };
  };
}

export const translations: Record<Locale, Translations> = {
  es: {
    brand: "Football Cult",
    brandTagline: "Comparador de camisetas, botas y equipación.",
    nav: {
      search: "Buscar",
      categories: "Categorías",
      catalog: "Catálogo",
      about: "Sobre nosotros",
      contact: "Contacto",
      login: "Iniciar sesión",
      favorites: "Favoritos",
      shipTo: "Enviar a",
    },
    countryPanel: {
      title: "¿Desde dónde compras?",
      note: "Filtramos las tiendas que envían a tu país y mostramos precios en tu moneda (conversión aproximada).",
      notAvailable: "Ninguna tienda envía a este país todavía para este producto.",
      searchPlaceholder: "Buscar país...",
      noMatches: "No encontramos ese país.",
    },
    favoritesPanel: {
      empty: "Aún no has guardado nada. Toca el corazón de una tarjeta para guardarla aquí.",
      title: "Tus favoritos",
      viewAll: "Ver todos los favoritos",
    },
    favoritesPage: {
      title: "Tus favoritos",
      empty: "Aún no has guardado nada.",
      browse: "Explorar catálogo",
      priceAlertNote: "Te avisamos por correo si alguna camiseta favorita baja de precio.",
    },
    loginPanel: {
      title: "Tu cuenta",
      text: "Inicia sesión para guardar tus favoritos y verlos desde cualquier dispositivo.",
      googleCta: "Continuar con Google",
      or: "o",
      emailPlaceholder: "Tu email",
      emailCta: "Enviar enlace de acceso",
      emailSending: "Enviando...",
      emailSent: "Te hemos enviado un enlace para entrar. Revisa tu correo.",
      emailError: "No hemos podido enviar el enlace. Inténtalo de nuevo.",
      signedInAs: "Conectado como",
      signOut: "Cerrar sesión",
      favoritesGateTitle: "Inicia sesión para guardar favoritos",
      favoritesGateText: "Para añadir productos a favoritos y verlos desde cualquier dispositivo, primero tienes que iniciar sesión.",
    },
    categoriesMenu: {
      national: "Selecciones",
      nationalDesc: "Camisetas de selecciones nacionales",
      clubs: "Clubes",
      clubsDesc: "Camisetas de clubes y ligas",
      retro: "Retro",
      retroDesc: "Ediciones clásicas y vintage",
      soon: "Próximamente",
    },
    hero: {
      eyebrow: "Tu escaparate futbolero, en un solo lugar",
      title: "El catálogo del aficionado",
      subtitle:
        "Comparamos precios de camisetas de selecciones, clubes y ligas de todo el mundo. Tú compras directamente donde quieras.",
      cta: "Ver catálogo",
      h1: "Comparador de precios de fútbol:",
      h1Accent: "camisetas, botas y equipación",
      h1Sub: "Comparamos {n} productos en {s} tiendas y te enseñamos el precio final en cada una.",
      cats: ["Botas", "Clubes", "Selecciones", "Guantes", "Balones", "Ropa"],
      h1Free: "Gratis, sin registro",
      trustShipping: "Precio con envío a tu país",
      searchPlaceholder: "Camiseta, club o época…",
      searchCta: "Buscar",
      searchTry: "Lo más buscado",
    },
    heroSlides: [
      {
        eyebrow: "Selecciones nacionales",
        title: "La camiseta de tu selección",
        subtitle:
          "Argentina, Brasil, España y las camisetas de selecciones de todo el mundo, comparadas en un solo lugar.",
        cta: "Ver selecciones",
      },
      {
        eyebrow: "Grandes clubes",
        title: "Los colores que elegiste de pequeño",
        subtitle:
          "Real Madrid, Boca, Manchester United y cientos de clubes más, al mejor precio real.",
        cta: "Ver clubes",
      },
      {
        eyebrow: "Colección retro",
        title: "Reliquias de otra época",
        subtitle: "Camisetas de 2006 y anteriores: originales de época de segunda mano y reediciones oficiales.",
        cta: "Ver retro",
      },
      {
        eyebrow: "Tallas y cortes de mujer",
        title: "Hecha a tu medida",
        subtitle: "Camisetas oficiales con corte de mujer, de las tiendas que realmente tienen stock.",
        cta: "Ver camisetas de mujer",
      },
      {
        eyebrow: "Los aficionados más pequeños",
        title: "La próxima generación",
        subtitle: "Camisetas infantiles de sus ídolos, en las tallas que necesitas.",
        cta: "Ver camisetas de niños",
      },
      {
        eyebrow: "Botas de fútbol",
        title: "La bota que te lleva al campo",
        subtitle: "Nike, adidas y Puma comparadas entre tiendas reales -- mismo modelo, distinto precio.",
        cta: "Ver botas",
      },
      {
        eyebrow: "Guantes de portero",
        title: "Para el que se pone bajo palos",
        subtitle: "Uhlsport, Reusch y adidas comparados entre tiendas reales, con precio por talla.",
        cta: "Ver guantes",
      },
      {
        eyebrow: "Balones de fútbol",
        title: "El que manda en el campo",
        subtitle: "Balones oficiales y de entrenamiento, comparados entre tiendas reales.",
        cta: "Ver balones",
      },
      {
        eyebrow: "Entradas de fútbol",
        title: "Vive el partido en directo",
        subtitle: "Premier League, LaLiga, Champions League y más, con enlace directo a la tienda.",
        cta: "Ver entradas",
      },
      {
        eyebrow: "Ropa de fútbol",
        title: "Para vestir la pasión",
        subtitle: "Pantalones cortos, chaquetas, pantalones largos y medias comparados entre tiendas reales.",
        cta: "Ver ropa",
      },
      {
        eyebrow: "Entrenamiento",
        title: "Todo para la práctica",
        subtitle:
          "Petos, conos, vallas, escaleras de agilidad y material de entrenamiento real, comparado entre tiendas.",
        cta: "Ver entrenamiento",
      },
    ],
    featured: {
      eyebrow: "Joyas del catálogo",
      title: "Camisetas destacadas",
    },
    sections: {
      vintage: "Vintage",
    },
    steps: {
      title1: "Busca",
      text1: "Escribe el nombre de tu equipo, selección o liga.",
      title2: "Comparamos",
      text2: "Cruzamos precios de distintas tiendas al instante.",
      title3: "Compras",
      text3: "Te llevamos directo a la mejor oferta disponible.",
    },
    search: {
      label: "Busca tu selección, club o liga favorita",
      placeholder: "Busca una camiseta, un dorsal, una época... (Ej: Riquelme 2001, Italia 2006, Real Madrid)",
      placeholderBoots: "Busca una bota, una marca, un modelo... (Ej: Predator, Puma Future, Mercurial)",
      placeholderTickets: "Busca un partido, un equipo, un estadio... (Ej: Real Madrid, Bundesliga, Anfield)",
      placeholderGear: "Busca un producto, una marca, un club... (Ej: Adidas, Real Madrid, Puma)",
      noResults: 'No encontramos nada para "{query}" todavía. Añadimos tiendas nuevas cada semana.',
      allCategories: "Todas",
      categoryNational: "Selecciones",
      categoryClubs: "Clubes",
      typeLabel: "Tipo",
      seasonLabel: "Temporada",
      ageGroupLabel: "Edad",
      ageGroupMen: "Hombre",
      ageGroupWomen: "Mujer",
      ageGroupKids: "Niño/a",
      quickSelectLabel: "Accesos rápidos",
      clearAria: "Limpiar búsqueda",
      resultsCount: "{n} camiseta encontrada|{n} camisetas encontradas",
      resultsCountBoots: "{n} bota encontrada|{n} botas encontradas",
      resultsCountAll: "{n} artículo encontrado|{n} artículos encontrados",
      sortLabel: "Ordenar por",
      sortRelevance: "Relevancia",
      sortPriceAsc: "Precio: menor a mayor",
      sortPriceDesc: "Precio: mayor a menor",
      sortNewest: "Más reciente",
      sortOldest: "Más antigua",
      filtersButton: "Filtros",
      showResults: "Ver resultados",
      brandLabel: "Marca",
      loadMore: "Ver más",
      sizeLabel: "Talla",
      bootSizeLabel: "Talla (EU)",
      bootTierLabel: "Nivel / Gama",
      bootGroundTypeLabel: "Tipo de suela",
      colorLabel: "Color",
      colorBlack: "Negro",
      colorWhite: "Blanco",
      colorGray: "Gris",
      colorRed: "Rojo",
      colorOrange: "Naranja",
      colorYellow: "Amarillo",
      colorGreen: "Verde",
      colorTeal: "Turquesa",
      colorBlue: "Celeste",
      colorNavy: "Azul",
      colorPurple: "Violeta",
      colorPink: "Rosa",
      priceRangeLabel: "Rango de precio",
      clearFilters: "Borrar filtros",
    },
    product: {
      bestPrice: "Mejor precio",
      in: "en",
      outOfStockLabel: "Sin existencias",
      buy: "Comprar",
      soldOut: "Agotado",
      viewStores: "Ver otras tiendas ({n})",
      hideStores: "Ocultar tiendas",
      onlyIn: "Solo en {store}",
      comparingStores: "Comparando {n} tiendas",
      sizesRange: "Tallas {range}",
      cardCompare: "Compara en {n} tiendas",
      cardSaving: "hasta -{pct}%",
      shippingIncluded: "envío incl.",
      shippingNotIncluded: "envío no incl.",
    },
    detail: {
      backToCatalog: "Volver al catálogo",
      chooseSize: "Elige tu talla",
      allSizes: "Todas las tiendas",
      notAvailableInSize: "No disponible en talla {size}",
      notAvailableInCountry: "No disponible para envíos a {country}",
      allSoldOut: "Todas las ofertas de esta camiseta están agotadas por ahora.",
      soldOutTitle: "Agotada ahora mismo",
      soldOutAlternatives: "Alternativas del mismo equipo con stock:",
      storesCompared: "{n} tiendas comparadas",
      storesComparedOne: "1 tienda con esta talla",
      priceHistoryLabel: "Evolución de precio (últimos {n} días)",
      basePrice: "Precio",
      shipping: "Envío",
      total: "Total",
      viewInStore: "Ver en tienda",
      photoPlaceholder: "Foto de producto próximamente",
      currencyNote: "Precio real de cada tienda en su moneda de origen. La tienda puede mostrarte otra moneda según tu ubicación, pero cobra este mismo precio.",
      replicaBadge: "Réplica (no oficial)",
      marketplaceBadge: "Marketplace",
      marketplaceHint: "Lo vende un vendedor independiente dentro de un marketplace: el precio y el estado los pone cada vendedor. Revisa su reputación antes de comprar.",
      trustLine: "Comparamos tiendas oficiales y autorizadas, y también marketplaces. Te marcamos cada réplica y cada vendedor de marketplace antes de que hagas clic.",
      trustLink: "Cómo reconocer una camiseta original",
      manufacturerCode: "Código del fabricante",
      bestPriceBadge: "Mejor precio",
      bestOfficialBadge: "Mejor oficial",
      retroBadge: "Retro / Colección",
      from: "Desde",
      viewFullComparison: "Ver comparativa completa",
      sameTeamEyebrow: "Más de este equipo",
      sameTeamTitle: "Más de este equipo",
      sameSizeEyebrow: "En tu talla",
      sameSizeTitle: "Otras ofertas en tu talla",
      realShippingTo: "Envío real a {country}",
      importCharges: "Impuestos",
      checkingRealShipping: "Calculando envío real a tu país…",
      includedInTotal: "incluido en el total",
      authenticityGuideLink: "¿Cómo saber si es original?",
      pricesUpdatedOn: "Precios actualizados el {date}",
      priceAlertCtaOff: "🔔 Avísame si baja de precio",
      priceAlertCtaOn: "✓ Te avisaremos por correo si baja",
      priceAlertPrompt: "Déjanos tu correo y te avisamos si baja",
      priceAlertPlaceholder: "tu@correo.com",
      priceAlertSubmit: "Avisarme",
      priceAlertDone: "Listo. Te escribimos si baja de precio.",
      priceAlertConfirm: "Casi listo: te hemos enviado un correo. Pulsa el enlace para activar la alerta.",
      priceAlertError: "No se ha podido guardar. Inténtalo de nuevo.",
      savings: "Ahorras {amount} ({pct}%) frente a la tienda más cara",
      savingsVsMedian: "Ahorras {amount} ({pct}%) frente al precio mediano de {n} tiendas",
      goToStore: "Ir a {store}",
      priceMinLine: "Mínimo registrado en {days} días: {price}",
      priceBelowMedian: "Hoy está un {pct}% por debajo de su precio mediano",
      priceAboveMedian: "Hoy está un {pct}% por encima de su precio mediano",
      priceStable: "Sin cambios de precio en {days} días",
      versionPlayer: "Versión jugador",
      versionFan: "Versión aficionado",
    },
    footer: {
      priceStudy: "Estudio de precios",
      catalogIndex: "Índice del catálogo",
      about: "Sobre nosotros",
      contact: "Contacto",
      privacy: "Privacidad",
      terms: "Términos",
      sizeGuide: "Guía de tallas",
      authenticity: "Autenticidad",
      brazil: "Fútbol brasileño",
      argentina: "Fútbol argentino",
      france: "Fútbol francés",
      italy: "Fútbol italiano",
      disclaimer:
        "Football Cult es un comparador de precios. No vendemos productos directamente: te redirigimos a tiendas de terceros para completar tu compra. Algunos enlaces son enlaces de afiliado, lo que significa que podemos recibir una comisión sin coste adicional para ti.",
    },
    about: {
      title: "Sobre nosotros",
      p1: "Somos un pequeño equipo de aficionados al fútbol. Nos cansamos de abrir veinte pestañas cada vez que queríamos una camiseta o unas botas al mejor precio, así que hicimos el comparador que nos habría gustado tener.",
      p2: "Football Cult es un comparador de precios independiente. No vendemos nada: no tenemos almacén, no cobramos pagos y no gestionamos envíos ni devoluciones. Cuando eliges una oferta, te llevamos a la tienda y la compra se hace allí, con sus condiciones.",
      p3: "Nos financiamos con enlaces de afiliado: si compras después de hacer clic en uno, la tienda puede pagarnos una pequeña comisión, sin que a ti te cueste nada más. Ninguna tienda paga por aparecer ni por salir la primera.",
      howTitle: "Cómo elegimos las ofertas",
      how: [
        "Solo juntamos ofertas del mismo producto: mismo equipo, temporada y equipación en camisetas; mismo código de fabricante o EAN en botas y material. La versión jugador y la de aficionado van por separado.",
        "Ordenamos por precio final: precio más envío al país que elijas en el selector. La comisión no cambia el orden.",
        "Actualizamos los precios cada noche con los catálogos de las tiendas, y el envío de eBay se consulta en el momento.",
        "Marcamos las réplicas no oficiales y los vendedores de marketplace antes de que hagas clic.",
      ],
      p4: "Si ves un precio mal, una foto que no corresponde o una tienda que deberíamos añadir, escríbenos desde Contacto o con el botón «Avisar de un error» de cada ficha.",
      legalNote: "Los datos del titular del sitio que exige la ley están en el",
      legalLink: "Aviso legal",
      moneyLink: "Cómo ganamos dinero",
    },
    sizeGuide: {
      title: "Guía de tallas",
      intro: "Las camisetas de fútbol no se tallan igual que la ropa casual: la mayoría tiene un corte deportivo, pensado para jugar, no para uso diario. Antes de comprar, merece la pena tener en cuenta estos puntos.",
      fitTitle: "Auténtica vs. réplica: el corte no es el mismo",
      fitText: "La versión 'auténtica' (la que usan los jugadores, a veces llamada 'match' o con nombres de tecnología propios de cada marca) tiene un corte ajustado al cuerpo. La versión 'réplica' o de aficionado tiene un corte más suelto y cómodo para uso diario. Si te gusta más holgada, busca la réplica; si prefieres el ajuste real de jugador, busca la auténtica — no siempre coinciden con tu talla habitual de camiseta.",
      measureTitle: "La forma más segura de elegir: comparar, no adivinar",
      measureText: "Antes de guiarte solo por tu talla habitual, mide una camiseta que ya tengas y te quede bien (ancho de pecho de axila a axila, y largo de hombro a cadera) y compara esas medidas con la tabla de tallas que publica cada tienda en su propia página de producto.",
      brandsTitle: "Cada marca talla distinto",
      brandsText: "Nike, Adidas, Puma y el resto de las marcas no usan exactamente la misma numeración entre sí — una talla M de una marca puede no ser igual a la M de otra. Revisa siempre la tabla de tallas específica de la tienda y la marca antes de confirmar la compra.",
      kidsTitle: "Tallas infantiles",
      kidsText: "La ropa infantil suele tallarse por edad o altura (por ejemplo 8 años, 128 cm) en vez de S/M/L. Estas conversiones también varían según la marca, así que lo mismo aplica: comparar contra una prenda que ya tengan antes de elegir.",
      note: "En cada ficha de producto filtramos las tallas realmente disponibles por tienda — pero el ajuste final depende de la tienda y la marca, no de Football Cult. Ante la duda, la tabla de tallas de la tienda es siempre la fuente más fiable.",
    },
    authenticity: {
      title: "Cómo verificar autenticidad",
      intro: "Football Cult no vende directamente: te redirige a la tienda real para que completes la compra ahí. Por eso la autenticidad de lo que compras depende de la tienda, no de nosotros — pero podemos ayudarte a identificar señales reales antes de decidir.",
      termsTitle: "'Auténtica' y 'réplica' no son lo mismo",
      termsText: "'Auténtica' (o 'match') es la versión con la tecnología y el corte que usan los jugadores en el campo, con licencia oficial del club o la federación. 'Réplica' es la versión de aficionado, también con licencia oficial en la gran mayoría de los casos, pero con un corte y materiales pensados para uso diario, no para jugar. Ninguna de las dos es una falsificación — son dos productos oficiales distintos, a precios distintos.",
      redFlagsTitle: "Señales de que algo no es lo que dice ser",
      redFlagsText: "Un precio muy por debajo del resto de las ofertas del mismo producto, fotos genéricas o que no coinciden con el escudo o el patrocinador reales, ausencia de tabla de tallas propia, o un dominio de tienda que no reconoces y no aparece en ningún otro sitio — son las señales más comunes de un vendedor poco fiable. Compra siempre desde el enlace que te lleva directamente a la tienda y no compartas nunca tus datos de pago en ningún otro sitio.",
      ourBadgeTitle: "Cómo lo marcamos en el sitio",
      ourBadgeText: "Cuando identificamos que una oferta específica es de una tienda que vende exclusivamente réplicas no oficiales, la marcamos con la etiqueta 'Réplica (no oficial)' directamente en esa oferta — así lo sabes antes de hacer clic, no después.",
      note: "Si compras algo que no coincide con lo que viste en Football Cult, la reclamación va directamente a la tienda donde lo compraste — nosotros no procesamos pagos ni envíos. Puedes usar el botón 'Avisar de un error' en cualquier ficha para avisarnos si algo no coincide, así lo revisamos.",
    },
    brazil: {
      title: "Fútbol brasileño",
      intro: "En Football Cult comparamos precios de camisetas de la selección brasileña y de catorce clubes del país, incluidas cinco tiendas oficiales de club integradas directamente en nuestro catálogo.",
      storesTitle: "Tiendas oficiales integradas",
      storesText: "Hemos añadido cinco tiendas oficiales de clubes brasileños a través de Rakuten Advertising: Santos Store, Inter Store (Internacional), Cruzeiro Store, Shop Timão (Corinthians) y Loja PST (Sport Recife). Una oferta de estas tiendas es una compra directa en la tienda oficial del club, no en un revendedor.",
      clubsTitle: "Qué cubrimos",
      clubsText: "Además de la selección (Brasil), comparamos camisetas de Flamengo, Palmeiras, Santos, Corinthians, Grêmio, São Paulo, Cruzeiro, Atlético Mineiro, Internacional, Vasco da Gama, Fluminense, Sport Recife, Botafogo y Bahía, tanto de las tiendas oficiales como de otras tiendas online que también venden productos con licencia.",
      heritageTitle: "Camisetas con historia",
      heritageText: "Algunas camisetas de la selección brasileña en el catálogo llevan la etiqueta 'La Crónica de la Prenda', con el contexto real del partido en el que se usaron y una fuente citada — como la camiseta de la final del Mundial de Estados Unidos 1994.",
      note: "Football Cult no vende directamente: te redirigimos a la tienda para completar la compra ahí. En el caso de las cinco tiendas oficiales de club, eso significa comprar directamente a Santos, Internacional, Cruzeiro, Corinthians o Sport Recife — no con un revendedor no oficial.",
    },
    argentina: {
      title: "Fútbol argentino",
      intro: "En Football Cult comparamos precios de camisetas de la Selección Argentina, desde el archivo retro hasta la primera equipación actual, en {n} productos distintos del catálogo.",
      comparisonTitle: "Dónde de verdad hay comparación de precio",
      comparisonText: "La primera equipación de la Selección 2026 es la camiseta más comparada del catálogo argentino: aparece en {a} tiendas distintas, y la segunda en {b}. Además de la equipación principal, el catálogo también tiene tallas infantiles, portero, entrenamiento y prepartido.",
      retroTitle: "Archivo retro hasta 1982",
      retroText: "Incluimos camisetas retro de la Selección desde 1982 hasta hoy, entre ellas las dos ediciones (primera y segunda equipación) usadas en la consagración de Qatar 2022.",
      heritageTitle: "Camisetas con historia",
      heritageText: "La primera equipación de Qatar 2022 en el catálogo lleva la etiqueta 'La Crónica de la Prenda', citando el partido real en el que se usó — la final del 18 de diciembre de 2022 ante Francia, resuelta en la tanda de penaltis.",
      note: "Football Cult no vende directamente: te redirigimos a la tienda para completar la compra ahí. Además de las tiendas europeas, comparamos tiendas que venden en Argentina y en pesos: Newsport, Open Sports, Sporting, Sportotal, Dexter, Stock Center, Nike, Boca Shop y Tienda River. La tienda oficial argentina de Puma (ar.puma.com) también está integrada en el catálogo para camisetas de Independiente, el club que viste su marca.",
    },
    france: {
      title: "Fútbol francés",
      intro: "En Football Cult comparamos precios de camisetas de la Selección Francesa, con {n} productos en el catálogo, desde el archivo retro hasta la primera equipación actual.",
      comparisonTitle: "Dónde de verdad hay comparación de precio",
      comparisonText: "La primera equipación 2026 es la camiseta más comparada del catálogo francés: aparece en {a} tiendas distintas, y la segunda en {b}. El catálogo también cubre portero, entrenamiento, prepartido y tallas infantiles.",
      retroTitle: "Archivo retro hasta 1950",
      retroText: "Incluimos camisetas retro de Francia desde 1950 hasta hoy, con piezas de sus dos títulos mundiales.",
      heritageTitle: "Camisetas con historia",
      heritageText: "El catálogo tiene dos camisetas con la etiqueta 'La Crónica de la Prenda' de los dos Mundiales que ganó Francia: la de 1998 (3-0 a Brasil, doblete de Zidane) y la de 2018 (4-2 a Croacia, con Mbappé como el segundo adolescente en marcar en una final, después de Pelé).",
      note: "Football Cult no vende directamente: te redirigimos a la tienda para completar la compra ahí.",
    },
    italy: {
      title: "Fútbol italiano",
      intro: "En Football Cult comparamos precios de camisetas de la Selección Italiana, con {n} productos en el catálogo, desde el archivo retro hasta la primera equipación actual.",
      comparisonTitle: "Dónde de verdad hay comparación de precio",
      comparisonText: "La primera y la segunda equipación 2026 son las camisetas más comparadas del catálogo italiano: cada una aparece en {a} tiendas distintas. El catálogo también cubre portero, entrenamiento, varias versiones de prepartido y tallas infantiles.",
      retroTitle: "Archivo retro hasta 1970",
      retroText: "Incluimos camisetas retro de Italia desde 1970 hasta hoy, entre ellas piezas de sus finales mundialistas de 1994 y 2006.",
      heritageTitle: "Camisetas con historia",
      heritageText: "El catálogo tiene dos camisetas con la etiqueta 'La Crónica de la Prenda' de dos finales mundialistas de Italia: la de 1994 (0-0 ante Brasil, recordada por el penalti fallado de Roberto Baggio) y la de 2006 (1-1 ante Francia, resuelta en la tanda de penaltis tras la expulsión de Zidane por el cabezazo a Materazzi).",
      note: "Football Cult no vende directamente: te redirigimos a la tienda para completar la compra ahí.",
    },
    retroGuideLink: "¿Qué cuenta como retro? Leer la guía",
    priceDrop: {
      eyebrow: "Seguimiento de precios",
      title: "Bajadas en todas las tiendas, eBay incluido",
      badge: "Bajó {n}%",
      filterLabel: "Han bajado de precio",
      channelCta: "Las bajadas del día, en tu móvil",
      channelLink: "Seguir el canal",
    },
    heritage: {
      eyebrow: "Del archivo",
      title: "La Crónica de la Prenda",
      sourceLabel: "Fuente",
    },
    contact: {
      title: "Contacto",
      p1: "¿Has encontrado un precio desactualizado, una tienda que deberíamos añadir o tienes alguna consulta? Escríbenos.",
      emailLabel: "Email",
      nameLabel: "Nombre",
      namePlaceholder: "Tu nombre",
      messageLabel: "Mensaje",
      messagePlaceholder: "Cuéntanos qué has encontrado o qué necesitas...",
      submit: "Enviar mensaje",
      submitting: "Enviando...",
      success: "¡Listo! Hemos recibido tu mensaje y te responderemos pronto.",
      error: "No se ha podido enviar. Inténtalo de nuevo dentro de un rato.",
      orEmail: "O escríbenos directamente a:",
    },
    privacy: {
      title: "Política de privacidad",
      updated: "Última actualización: [completar antes de publicar].",
      intro:
        'Football Cult ("nosotros") opera este sitio web. Esta página explica qué información recopilamos y cómo la usamos.',
      collectTitle: "Información que recopilamos",
      collectText:
        "Podemos recopilar datos de uso básico (páginas visitadas, búsquedas realizadas) mediante cookies o herramientas de analítica, y la dirección de correo electrónico si nos escribes por el formulario de contacto o te suscribes a alertas de precio.",
      affiliateTitle: "Enlaces de afiliado",
      affiliateText:
        "Este sitio participa en programas de afiliados (como Awin, CJ Affiliate o Rakuten Advertising). Esto significa que algunos enlaces hacia tiendas de terceros son enlaces de afiliado: si compras a través de ellos, la tienda puede compartir información de la transacción (no datos personales tuyos) con nosotros para calcular la comisión correspondiente.",
      thirdPartyTitle: "Terceros",
      thirdPartyText:
        "No vendemos tu información personal a terceros. Las tiendas a las que te redirigimos tienen sus propias políticas de privacidad, que te recomendamos revisar antes de comprar.",
      contactTitle: "Contacto",
      contactText: "Si tienes cualquier duda sobre esta política, escríbenos a",
    },
    terms: {
      title: "Términos y condiciones",
      updated: "Última actualización: [completar antes de publicar].",
      whatTitle: "Qué es Football Cult",
      whatText:
        "Football Cult es un servicio de comparación de precios. No vendemos productos, no procesamos pagos y no somos parte del contrato de compra entre el usuario y la tienda seleccionada.",
      accuracyTitle: "Precisión de los precios",
      accuracyText:
        "Hacemos lo posible para mantener los precios actualizados, pero no garantizamos que reflejen el precio final en el momento de la compra (pueden variar por stock, talla, gastos de envío o cambios de la tienda). El precio final válido es siempre el que muestra la tienda al momento de pagar.",
      ordersTitle: "Compras, envíos y devoluciones",
      ordersText:
        "Cualquier consulta sobre tu compra, envío, devolución o garantía debe dirigirse directamente a la tienda donde compraste, ya que es quien procesa la venta.",
      affiliateTitle: "Enlaces de afiliado",
      affiliateText:
        "Football Cult participa en programas de afiliados y puede recibir una comisión por las compras realizadas a través de nuestros enlaces, sin coste adicional para el usuario.",
    },
    notFound: {
      title: "Fuera de juego",
      text: "No encontramos esta página. Puede que el enlace esté roto o que la camiseta ya no esté en el catálogo.",
      cta: "Volver al catálogo",
    },
    recentlyViewed: {
      title: "Vistos recientemente",
      empty: "Aún no has visto ninguna camiseta.",
    },
    share: {
      button: "Compartir",
      copied: "¡Enlace copiado!",
    },
    reportProduct: {
      button: "Avisar de un error",
      modalTitle: "Avisar de un error en este producto",
      modalIntro: "Cuéntanos qué está mal para que podamos revisarlo.",
      reasonLabel: "Motivo",
      reasonWrongPhoto: "La foto no corresponde",
      reasonWrongPrice: "El precio está mal",
      reasonWrongName: "El nombre o equipo está mal",
      reasonBrokenLink: "El enlace a la tienda no funciona",
      reasonOther: "Otro",
      detailsLabel: "Cuéntanos más (opcional)",
      detailsPlaceholder: "Describe el problema...",
      submit: "Enviar aviso",
      submitting: "Enviando...",
      success: "¡Gracias! Hemos recibido tu aviso.",
      error: "No se ha podido enviar el aviso. Inténtalo de nuevo.",
      cancel: "Cancelar",
    },
    compare: {
      add: "Comparar",
      remove: "Quitar de comparar",
      barTitle: "Comparando",
      viewComparison: "Ver comparación",
      clearAll: "Vaciar",
      maxReached: "Puedes comparar hasta 3 productos",
      pageTitle: "Comparar productos",
      empty: "Aún no has añadido productos para comparar.",
      store: "Tienda",
      price: "Precio",
      shippingCost: "Envío",
      taxes: "Impuestos",
      taxesIncluded: "Incluidos",
      freeShipping: "Gratis",
      shippingToCheck: "a calcular en la tienda",
      total: "Total",
      sellersLabel: "Vendedores",
      noSellers: "Sin ofertas disponibles",
      sizes: "Tallas",
      viewProduct: "Ver producto",
    },
    botas: {
      navLabel: "Botas",
      exploreSections: "Explora por sección",
      pageTitle: "Botas de fútbol",
      pageSubtitle: "{n} modelos reales de las tiendas aprobadas.",
      badge: "Botas",
      from: "Desde",
      bestPrice: "Mejor precio",
      shippingIncluded: "con envío incluido.",
      sizesEU: "Tallas EU",
      freeShipping: "envío gratis",
      shippingCost: "envío",
      viewOffer: "Ver oferta",
      differentPhotosNote: "Cada tienda tiene su propia foto real del producto: toca una para verla en grande.",
      shippingCalculatedAtStore: "envío a calcular en la tienda",
      sectionAll: "Todo",
      sectionJerseys: "Camisetas",
      sectionBoots: "Botas",
      tiers: { "1+": "Tier 1+ (Súper Élite)", "1": "Tier 1 (Élite)", "2": "Tier 2 (Semipro)", "3": "Tier 3 (Amateur)", "4": "Tier 4 (Iniciación)" },
      grounds: { FG: { label: "FG · Firme", description: "Firm Ground (Terreno Firme): césped natural seco o ligeramente húmedo y compacto." }, AG: { label: "AG · Sintético", description: "Artificial Grass (Césped Sintético): césped artificial moderno (3G/4G)." }, SG: { label: "SG · Blando", description: "Soft Ground (Terreno Blando): césped natural muy mojado, embarrado o con barro abundante." }, TF: { label: "TF · Turf/Moqueta", description: "Turf / Moqueta: moqueta sintética, cemento pulido o campos de tierra dura." }, MG: { label: "MG · Múltiple", description: "Multi-Ground (Terreno Múltiple): híbrido de césped natural duro y césped artificial." }, IC: { label: "IC · Sala", description: "Indoor Court (Fútbol Sala): pista cubierta de parqué o sintético liso; suela plana de goma." } },
      ageAdult: "Adulto",
    },
    guantes: {
      navLabel: "Guantes",
      pageTitle: "Guantes de portero",
      pageSubtitle: "{n} modelos reales de las tiendas aprobadas.",
      badge: "Guantes",
      sizeLabel: "Talla",
    },
    pelotas: {
      navLabel: "Balones",
      pageTitle: "Balones de fútbol",
      pageSubtitle: "{n} modelos reales de las tiendas aprobadas.",
      badge: "Balones",
      sizeLabel: "Talla",
    },
    tickets: {
      navLabel: "Entradas",
      pageTitle: "Entradas de fútbol",
      pageH1: "Entradas de fútbol: comparador de precios",
      pageSubtitle: "{n} partidos reales con entradas disponibles.",
      clubLabel: "Club",
      leagueLabel: "Liga",
      venueLabel: "Estadio",
      cityLabel: "Ciudad",
      dateLabel: "Fecha",
      dateFromLabel: "Desde",
      dateToLabel: "Hasta",
      soonestFirst: "Fecha: más próximos primero",
      latestFirst: "Fecha: más lejanos primero",
      singleSourceList: "Por ahora los precios son de Football TicketNet; todavía no hay otra tienda para comparar.",
      partialSourceList: "{n} partidos tienen precio de dos tiendas para comparar; el resto, solo de Football TicketNet.",
      singleSourceDetail: "Precio de {store}; todavía no hay otra tienda para comparar.",
      sameShopNote: "Las versiones UK y US son la misma tienda: es el mismo precio en otra moneda, no una comparación.",
    },
    ropa: {
      navLabel: "Ropa",
      pageTitle: "Ropa y accesorios de fútbol",
      pageSubtitle: "{n} prendas reales de tiendas aprobadas.",
      typeLabel: "Tipo",
      types: { shorts: "Pantalones cortos", jacket: "Chaquetas", pants: "Pantalones", socks: "Medias", sweatshirt: "Sudaderas", polo: "Polos", set: "Conjuntos", tshirt: "Camisetas", shinguards: "Espinilleras", bag: "Bolsas y mochilas", armband: "Brazaletes de capitán", baselayer: "Térmica y compresión" },
    },
    entrenamiento: {
      navLabel: "Entrenamiento",
      pageTitle: "Equipamiento de entrenamiento",
      pageSubtitle: "{n} artículos reales de tiendas aprobadas.",
      typeLabel: "Tipo",
      types: { conos: "Conos", petos: "Petos", redes: "Redes", elasticos: "Bandas elásticas", material: "Material variado", tactica: "Pizarras tácticas", silbatos: "Silbatos", aros: "Aros", vallas: "Vallas", escaleras: "Escaleras de agilidad", marcadores: "Marcadores", porterias: "Accesorios de portería", infladores: "Hinchadores" },
    },
  },
  pt: {
    brand: "Football Cult",
    brandTagline: "Comparador de camisas, chuteiras e equipamento.",
    nav: {
      search: "Buscar",
      categories: "Categorias",
      catalog: "Catálogo",
      about: "Sobre nós",
      contact: "Contato",
      login: "Entrar",
      favorites: "Favoritos",
      shipTo: "Enviar para",
    },
    countryPanel: {
      title: "De onde compra?",
      note: "Filtramos as lojas que enviam para o seu país e mostramos os preços na sua moeda (conversão aproximada).",
      notAvailable: "Nenhuma loja ainda envia para este país para este produto.",
      searchPlaceholder: "Buscar país...",
      noMatches: "Não encontramos esse país.",
    },
    favoritesPanel: {
      empty: "Você ainda não salvou nada. Toque no coração em um card para salvá-lo aqui.",
      title: "Seus favoritos",
      viewAll: "Ver todos os favoritos",
    },
    favoritesPage: {
      title: "Seus favoritos",
      empty: "Você ainda não salvou nada.",
      browse: "Explorar catálogo",
      priceAlertNote: "Avisamos por e-mail se alguma camisa favorita baixar de preço.",
    },
    loginPanel: {
      title: "Sua conta",
      text: "Faça login para salvar seus favoritos e acessá-los de qualquer dispositivo.",
      googleCta: "Continuar com o Google",
      or: "ou",
      emailPlaceholder: "Seu email",
      emailCta: "Enviar link de acesso",
      emailSending: "Enviando...",
      emailSent: "Enviamos um link para você entrar. Confira seu email.",
      emailError: "Não conseguimos enviar o link. Tente novamente.",
      signedInAs: "Conectado como",
      signOut: "Sair",
      favoritesGateTitle: "Faça login para salvar favoritos",
      favoritesGateText: "Para adicionar produtos aos favoritos e vê-los em qualquer dispositivo, primeiro você precisa fazer login.",
    },
    categoriesMenu: {
      national: "Seleções",
      nationalDesc: "Camisas de seleções nacionais",
      clubs: "Clubes",
      clubsDesc: "Camisas de clubes e ligas",
      retro: "Retrô",
      retroDesc: "Edições clássicas e vintage",
      soon: "Em breve",
    },
    hero: {
      eyebrow: "Sua vitrine do futebol, em um só lugar",
      title: "O catálogo do torcedor",
      subtitle:
        "Comparamos preços de camisas de seleções, clubes e ligas do mundo todo. Você compra direto onde quiser.",
      cta: "Ver catálogo",
      h1: "Comparador de preços de futebol:",
      h1Accent: "camisas, chuteiras e equipamento",
      h1Sub: "Comparamos {n} produtos em {s} lojas e mostramos o preço final em cada uma.",
      cats: ["Chuteiras", "Clubes", "Seleções", "Luvas", "Bolas", "Roupa"],
      h1Free: "Grátis, sem registo",
      trustShipping: "Preço com envio para o seu país",
      searchPlaceholder: "Camisa, clube ou época…",
      searchCta: "Procurar",
      searchTry: "Mais procurados",
    },
    heroSlides: [
      {
        eyebrow: "Seleções nacionais",
        title: "A camisa da sua seleção",
        subtitle:
          "Argentina, Brasil, Espanha e as camisas de seleções do mundo todo, comparadas em um só lugar.",
        cta: "Ver seleções",
      },
      {
        eyebrow: "Grandes clubes",
        title: "As cores que você escolheu criança",
        subtitle: "Real Madrid, Boca, Manchester United e centenas de outros clubes, pelo melhor preço real.",
        cta: "Ver clubes",
      },
      {
        eyebrow: "Coleção retrô",
        title: "Relíquias de outra época",
        subtitle: "Camisas de 2006 e anteriores: originais da época usadas e reedições oficiais.",
        cta: "Ver retrô",
      },
      {
        eyebrow: "Tamanhos e cortes femininos",
        title: "Feita sob medida",
        subtitle: "Camisas oficiais com corte feminino, das lojas que realmente têm estoque.",
        cta: "Ver camisas femininas",
      },
      {
        eyebrow: "Os torcedores mais novos",
        title: "A próxima geração",
        subtitle: "Camisas infantis dos ídolos deles, nos tamanhos que você precisa.",
        cta: "Ver camisas infantis",
      },
      {
        eyebrow: "Chuteiras de futebol",
        title: "A chuteira que te leva pro campo",
        subtitle: "Nike, adidas e Puma comparadas entre lojas reais -- mesmo modelo, preço diferente.",
        cta: "Ver chuteiras",
      },
      {
        eyebrow: "Luvas de goleiro",
        title: "Para quem defende",
        subtitle: "Uhlsport, Reusch e adidas comparadas entre lojas reais, com preço por tamanho.",
        cta: "Ver luvas",
      },
      {
        eyebrow: "Bolas de futebol",
        title: "A que manda em campo",
        subtitle: "Bolas oficiais e de treino, comparadas entre lojas reais.",
        cta: "Ver bolas",
      },
      {
        eyebrow: "Ingressos de futebol",
        title: "Viva a partida ao vivo",
        subtitle: "Premier League, LaLiga, Champions League e mais, com link direto para a loja.",
        cta: "Ver ingressos",
      },
      {
        eyebrow: "Roupas de futebol",
        title: "Para vestir a paixão",
        subtitle: "Shorts, jaquetas, calças e meias comparados entre lojas reais.",
        cta: "Ver roupas",
      },
      {
        eyebrow: "Treino",
        title: "Tudo para o treino",
        subtitle:
          "Coletes, cones, barreiras, escadas de agilidade e material de treino real, comparado entre lojas.",
        cta: "Ver material de treino",
      },
    ],
    featured: {
      eyebrow: "Joias do catálogo",
      title: "Camisas em destaque",
    },
    sections: {
      vintage: "Vintage",
    },
    steps: {
      title1: "Busque",
      text1: "Digite o nome do seu time, seleção ou liga.",
      title2: "Comparamos",
      text2: "Cruzamos preços de diferentes lojas na hora.",
      title3: "Você compra",
      text3: "Te levamos direto para a melhor oferta disponível.",
    },
    search: {
      label: "Busque sua seleção, clube ou liga favorita",
      placeholder: "Busque uma camisa, um número, uma época... (Ex: Riquelme 2001, Itália 2006, Real Madrid)",
      placeholderBoots: "Busque uma chuteira, uma marca, um modelo... (Ex: Predator, Puma Future, Mercurial)",
      placeholderTickets: "Busque um jogo, um time, um estádio... (Ex: Benfica, Bundesliga, Anfield)",
      placeholderGear: "Busque um produto, uma marca, um clube... (Ex: Adidas, Real Madrid, Puma)",
      noResults: 'Ainda não encontramos nada para "{query}". Estamos adicionando mais lojas toda semana.',
      allCategories: "Todas",
      categoryNational: "Seleções",
      categoryClubs: "Clubes",
      typeLabel: "Tipo",
      seasonLabel: "Temporada",
      ageGroupLabel: "Idade",
      ageGroupMen: "Homem",
      ageGroupWomen: "Mulher",
      ageGroupKids: "Infantil",
      quickSelectLabel: "Acessos rápidos",
      clearAria: "Limpar busca",
      resultsCount: "{n} camisa encontrada|{n} camisas encontradas",
      resultsCountBoots: "{n} chuteira encontrada|{n} chuteiras encontradas",
      resultsCountAll: "{n} item encontrado|{n} itens encontrados",
      sortLabel: "Ordenar por",
      sortRelevance: "Relevância",
      sortPriceAsc: "Preço: menor para maior",
      sortPriceDesc: "Preço: maior para menor",
      sortNewest: "Mais recente",
      sortOldest: "Mais antiga",
      filtersButton: "Filtros",
      showResults: "Ver resultados",
      brandLabel: "Marca",
      loadMore: "Ver mais",
      sizeLabel: "Tamanho",
      bootSizeLabel: "Tamanho (EU)",
      bootTierLabel: "Nível / Gama",
      bootGroundTypeLabel: "Tipo de Trava",
      colorLabel: "Cor",
      colorBlack: "Preto",
      colorWhite: "Branco",
      colorGray: "Cinza",
      colorRed: "Vermelho",
      colorOrange: "Laranja",
      colorYellow: "Amarelo",
      colorGreen: "Verde",
      colorTeal: "Turquesa",
      colorBlue: "Azul claro",
      colorNavy: "Azul marinho",
      colorPurple: "Roxo",
      colorPink: "Rosa",
      priceRangeLabel: "Faixa de preço",
      clearFilters: "Limpar filtros",
    },
    product: {
      bestPrice: "Melhor preço",
      in: "em",
      outOfStockLabel: "Sem estoque disponível",
      buy: "Comprar",
      soldOut: "Esgotado",
      viewStores: "Ver outras lojas ({n})",
      hideStores: "Ocultar lojas",
      onlyIn: "Só na {store}",
      comparingStores: "Comparando {n} lojas",
      sizesRange: "Tamanhos {range}",
      cardCompare: "Compara em {n} lojas",
      cardSaving: "até -{pct}%",
      shippingIncluded: "frete incl.",
      shippingNotIncluded: "frete não incl.",
    },
    detail: {
      backToCatalog: "Voltar ao catálogo",
      chooseSize: "Escolha seu tamanho",
      allSizes: "Todas as lojas",
      notAvailableInSize: "Não disponível no tamanho {size}",
      notAvailableInCountry: "Não disponível para envio a {country}",
      allSoldOut: "Todas as ofertas desta camisa estão esgotadas por enquanto.",
      soldOutTitle: "Esgotada neste momento",
      soldOutAlternatives: "Alternativas do mesmo time com estoque:",
      storesCompared: "{n} lojas comparadas",
      storesComparedOne: "1 loja com este tamanho",
      priceHistoryLabel: "Evolução de preço (últimos {n} dias)",
      basePrice: "Preço",
      shipping: "Frete",
      total: "Total",
      viewInStore: "Ver na loja",
      photoPlaceholder: "Foto do produto em breve",
      currencyNote: "Preço real de cada loja na sua moeda de origem. A loja pode te mostrar outra moeda de acordo com sua localização, mas cobra esse mesmo preço.",
      replicaBadge: "Réplica (não oficial)",
      marketplaceBadge: "Marketplace",
      marketplaceHint: "Vendido por um vendedor independente dentro de um marketplace: o preço e o estado são definidos por cada vendedor. Confira a reputação dele antes de comprar.",
      trustLine: "Comparamos lojas oficiais e autorizadas, e também marketplaces. Marcamos cada réplica e cada vendedor de marketplace antes de você clicar.",
      trustLink: "Como reconhecer uma camisa original",
      manufacturerCode: "Código do fabricante",
      bestPriceBadge: "Melhor preço",
      bestOfficialBadge: "Melhor oficial",
      retroBadge: "Retrô / Coleção",
      from: "A partir de",
      viewFullComparison: "Ver comparação completa",
      sameTeamEyebrow: "Mais deste clube",
      sameTeamTitle: "Mais deste time",
      sameSizeEyebrow: "No seu tamanho",
      sameSizeTitle: "Outras ofertas no seu tamanho",
      realShippingTo: "Frete real para {country}",
      importCharges: "Impostos",
      checkingRealShipping: "Calculando frete real para o seu país…",
      includedInTotal: "incluído no total",
      authenticityGuideLink: "Como saber se é original?",
      pricesUpdatedOn: "Preços atualizados em {date}",
      priceAlertCtaOff: "🔔 Avise-me se o preço cair",
      priceAlertCtaOn: "✓ Avisamos por e-mail se cair",
      priceAlertPrompt: "Deixa o teu e-mail e avisamos se baixar",
      priceAlertPlaceholder: "o.teu@mail.com",
      priceAlertSubmit: "Avisar-me",
      priceAlertDone: "Pronto. Escrevemos-te se baixar de preço.",
      priceAlertConfirm: "Quase pronto: enviámos-te um e-mail. Clica no link para ativar o alerta.",
      priceAlertError: "Não foi possível guardar. Tenta de novo.",
      savings: "Poupas {amount} ({pct}%) face à loja mais cara",
      savingsVsMedian: "Poupas {amount} ({pct}%) face ao preço mediano de {n} lojas",
      goToStore: "Ir para {store}",
      priceMinLine: "Mínimo registado em {days} dias: {price}",
      priceBelowMedian: "Hoje está {pct}% abaixo do seu preço mediano",
      priceAboveMedian: "Hoje está {pct}% acima do seu preço mediano",
      priceStable: "Sem alterações de preço há {days} dias",
      versionPlayer: "Versão jogador",
      versionFan: "Versão adepto",
    },
    footer: {
      priceStudy: "Estudo de preços",
      catalogIndex: "Índice do catálogo",
      about: "Sobre nós",
      contact: "Contato",
      privacy: "Privacidade",
      terms: "Termos",
      sizeGuide: "Guia de tamanhos",
      authenticity: "Autenticidade",
      brazil: "Futebol brasileiro",
      argentina: "Futebol argentino",
      france: "Futebol francês",
      italy: "Futebol italiano",
      disclaimer:
        "Football Cult é um comparador de preços. Não vendemos produtos diretamente: te redirecionamos para lojas terceiras para concluir sua compra. Alguns links são links de afiliado, o que significa que podemos receber uma comissão sem custo adicional para você.",
    },
    about: {
      title: "Sobre nós",
      p1: "Somos uma pequena equipe de fãs de futebol. Cansamos de abrir vinte abas toda vez que queríamos uma camisa ou uma chuteira pelo melhor preço, então criamos o comparador que gostaríamos de ter.",
      p2: "Football Cult é um comparador de preços independente. Não vendemos nada: não temos estoque, não processamos pagamentos e não cuidamos de envios nem devoluções. Quando você escolhe uma oferta, levamos você até a loja e a compra acontece lá, nas condições dela.",
      p3: "Nos financiamos com links de afiliado: se você comprar depois de clicar em um deles, a loja pode nos pagar uma pequena comissão, sem nenhum custo extra para você. Nenhuma loja paga para aparecer nem para ficar em primeiro.",
      howTitle: "Como escolhemos as ofertas",
      how: [
        "Só juntamos ofertas do mesmo produto: mesmo time, temporada e uniforme nas camisas; mesmo código do fabricante ou EAN em chuteiras e acessórios. A versão jogador e a versão torcedor ficam separadas.",
        "Ordenamos pelo preço final: preço mais frete para o país escolhido no seletor. A comissão não muda a ordem.",
        "Atualizamos os preços toda noite com os catálogos das lojas, e o frete do eBay é consultado na hora.",
        "Marcamos as réplicas não oficiais e os vendedores de marketplace antes de você clicar.",
      ],
      p4: "Se você vir um preço errado, uma foto que não corresponde ou uma loja que deveríamos incluir, escreva para nós pela página Contato ou pelo botão de reportar em cada produto.",
      legalNote: "Os dados do titular do site exigidos por lei estão no",
      legalLink: "Aviso legal",
      moneyLink: "Como ganhamos dinheiro",
    },
    sizeGuide: {
      title: "Guia de Tamanhos",
      intro: "As camisas de futebol não têm o mesmo caimento da roupa do dia a dia: a maioria tem um corte esportivo, pensado para jogar, não para uso diário. Antes de comprar, vale a pena considerar estes pontos.",
      fitTitle: "Autêntica vs. réplica: o corte não é o mesmo",
      fitText: "A versão 'autêntica' (a que os jogadores usam, às vezes chamada de 'match' ou com o nome de tecnologia próprio de cada marca) tem um corte justo ao corpo. A versão 'réplica' ou de torcedor tem um corte mais largo e confortável para o uso diário. Se você prefere mais folgada, procure réplica; se prefere o caimento justo real, procure autêntica — de qualquer forma nem sempre corresponde ao seu tamanho habitual de camiseta.",
      measureTitle: "A forma mais segura de escolher: comparar, não adivinhar",
      measureText: "Em vez de se guiar apenas pelo seu tamanho habitual, meça uma camisa que você já tenha e que sirva bem (largura do peito de axila a axila, e comprimento do ombro ao quadril) e compare essas medidas com a tabela de tamanhos que cada loja publica na própria página do produto.",
      brandsTitle: "Cada marca numera diferente",
      brandsText: "Nike, Adidas, Puma e as demais marcas não usam exatamente a mesma numeração entre si — um tamanho M de uma marca pode não ser igual ao M de outra. Sempre confira a tabela de tamanhos específica da loja e da marca antes de confirmar a compra.",
      kidsTitle: "Tamanhos infantis",
      kidsText: "A roupa infantil costuma ser numerada por idade ou altura (por exemplo, 8 anos, 128 cm) em vez de P/M/G, e essas conversões também variam por marca — a mesma regra se aplica: compare com uma peça que a criança já tenha antes de escolher.",
      note: "Em cada ficha de produto filtramos os tamanhos realmente disponíveis por loja — mas o caimento final depende da loja e da marca, não da Football Cult. Na dúvida, a tabela de tamanhos da própria loja é sempre a fonte mais confiável.",
    },
    authenticity: {
      title: "Como Verificar a Autenticidade",
      intro: "A Football Cult não vende diretamente: redirecionamos você para a loja real para concluir a compra lá. Por isso a autenticidade do que você compra depende da loja, não de nós — mas podemos ajudar você a identificar sinais reais antes de decidir.",
      termsTitle: "'Autêntica' e 'réplica' não são a mesma coisa",
      termsText: "'Autêntica' (ou 'match') é a versão com a tecnologia e o corte que os jogadores realmente usam em campo, com licença oficial do clube ou da federação. 'Réplica' é a versão de torcedor — também licenciada oficialmente na grande maioria dos casos, mas com corte e materiais pensados para o uso diário, não para jogar. Nenhuma das duas é falsificação — são dois produtos oficiais diferentes, com preços diferentes.",
      redFlagsTitle: "Sinais de que algo não é o que diz ser",
      redFlagsText: "Um preço bem abaixo de todas as outras ofertas do mesmo produto, fotos genéricas que não correspondem ao escudo/patrocinador reais, ausência de tabela de tamanhos própria, ou um domínio de loja que você não reconhece e não encontra em nenhum outro lugar — são os sinais mais comuns de um vendedor não confiável. Compre sempre pelo link que leva direto à loja, e nunca compartilhe seus dados de pagamento em outro lugar.",
      ourBadgeTitle: "Como sinalizamos isso no site",
      ourBadgeText: "Quando identificamos que uma oferta específica vem de uma loja que vende exclusivamente réplicas não oficiais, marcamos essa oferta com o selo 'Réplica (não oficial)' diretamente nela — assim você sabe antes de clicar, não depois.",
      note: "Se o que você recebeu não corresponde ao que viu na Football Cult, a reclamação vai direto para a loja onde você comprou — nós não processamos pagamentos nem envios. Você pode usar o botão 'Reportar produto' em qualquer ficha para nos avisar que algo não corresponde, para que possamos verificar.",
    },
    brazil: {
      title: "Futebol brasileiro",
      intro: "Na Football Cult comparamos preços de camisas da seleção brasileira e de catorze clubes do país, incluindo cinco lojas oficiais de clube integradas diretamente ao nosso catálogo.",
      storesTitle: "Lojas oficiais integradas",
      storesText: "Integramos cinco lojas oficiais de clubes brasileiros através da Rakuten Advertising: Santos Store, Inter Store (Internacional), Cruzeiro Store, Shop Timão (Corinthians) e Loja PST (Sport Recife). Uma oferta dessas lojas é uma compra direta na loja oficial do clube, não com um revendedor.",
      clubsTitle: "O que cobrimos",
      clubsText: "Além da seleção (Brasil), comparamos camisas de Flamengo, Palmeiras, Santos, Corinthians, Grêmio, São Paulo, Cruzeiro, Atlético Mineiro, Internacional, Vasco da Gama, Fluminense, Sport Recife, Botafogo e Bahia, tanto das lojas oficiais quanto de outras lojas online que também vendem produtos licenciados.",
      heritageTitle: "Camisas com história",
      heritageText: "Algumas camisas da seleção brasileira no catálogo trazem o selo 'A Crônica da Camisa', com o contexto real da partida em que foram usadas e uma fonte citada — como a camisa da final da Copa do Mundo dos Estados Unidos 1994.",
      note: "A Football Cult não vende diretamente: redirecionamos você para a loja para concluir a compra lá. No caso das cinco lojas oficiais de clube, isso significa comprar direto com Santos, Internacional, Cruzeiro, Corinthians ou Sport Recife — não com um revendedor não oficial.",
    },
    argentina: {
      title: "Futebol argentino",
      intro: "Na Football Cult comparamos preços de camisas da seleção argentina, do arquivo retrô até a titular atual, em {n} produtos diferentes do catálogo.",
      comparisonTitle: "Onde a comparação de preço é real",
      comparisonText: "A camisa titular 2026 é a mais comparada do catálogo argentino: a mesma camisa aparece em {a} lojas diferentes, e a visitante em {b}. Além dos uniformes principais, o catálogo também traz tamanhos infantis, goleiro, treino e pré-jogo.",
      retroTitle: "Arquivo retrô até 1982",
      retroText: "Adicionamos camisas retrô da seleção argentina desde 1982 até hoje, incluindo as duas edições (titular e visitante) usadas na conquista do Catar 2022.",
      heritageTitle: "Camisas com história",
      heritageText: "A camisa titular do Catar 2022 no catálogo traz o selo 'A Crônica da Camisa', citando a partida real em que foi usada — a final de 18 de dezembro de 2022 contra a França, decidida nos pênaltis.",
      note: "A Football Cult não vende diretamente: redirecionamos você para a loja para concluir a compra lá. Além das lojas europeias, comparamos lojas que vendem na Argentina e em pesos: Newsport, Open Sports, Sporting, Sportotal, Dexter, Stock Center, Nike, Boca Shop e Tienda River. A loja oficial argentina da Puma (ar.puma.com) também está integrada ao catálogo para camisas do Independiente, o clube que veste a marca.",
    },
    france: {
      title: "Futebol francês",
      intro: "Na Football Cult comparamos preços de camisas da seleção francesa, com {n} produtos no catálogo, do arquivo retrô até a titular atual.",
      comparisonTitle: "Onde a comparação de preço é real",
      comparisonText: "A camisa titular 2026 é a mais comparada do catálogo francês: a mesma camisa aparece em {a} lojas diferentes, e a visitante em {b}. O catálogo também cobre goleiro, treino, pré-jogo e tamanhos infantis.",
      retroTitle: "Arquivo retrô até 1950",
      retroText: "Adicionamos camisas retrô da França desde 1950 até hoje, incluindo peças dos dois títulos mundiais.",
      heritageTitle: "Camisas com história",
      heritageText: "O catálogo traz duas camisas com o selo 'A Crônica da Camisa' dos dois títulos mundiais da França: a de 1998 (3 a 0 sobre o Brasil, com dois gols de Zidane) e a de 2018 (4 a 2 sobre a Croácia, com Mbappé se tornando o segundo adolescente a marcar em uma final, depois de Pelé).",
      note: "A Football Cult não vende diretamente: redirecionamos você para a loja para concluir a compra lá.",
    },
    italy: {
      title: "Futebol italiano",
      intro: "Na Football Cult comparamos preços de camisas da seleção italiana, com {n} produtos no catálogo, do arquivo retrô até a titular atual.",
      comparisonTitle: "Onde a comparação de preço é real",
      comparisonText: "As camisas titular e visitante 2026 são as mais comparadas do catálogo italiano: cada uma aparece em {a} lojas diferentes. O catálogo também cobre goleiro, treino, várias versões de pré-jogo e tamanhos infantis.",
      retroTitle: "Arquivo retrô até 1970",
      retroText: "Adicionamos camisas retrô da Itália desde 1970 até hoje, incluindo peças de suas finais mundiais de 1994 e 2006.",
      heritageTitle: "Camisas com história",
      heritageText: "O catálogo traz duas camisas com o selo 'A Crônica da Camisa' de duas finais mundiais da Itália: a de 1994 (0 a 0 contra o Brasil, lembrada pelo pênalti perdido de Roberto Baggio) e a de 2006 (1 a 1 contra a França, decidida nos pênaltis após a expulsão de Zidane pela cabeçada em Materazzi).",
      note: "A Football Cult não vende diretamente: redirecionamos você para a loja para concluir a compra lá.",
    },
    retroGuideLink: "O que conta como retrô? Ler o guia",
    priceDrop: {
      eyebrow: "Acompanhamento de preços",
      title: "Quedas em todas as lojas, eBay incluído",
      badge: "Caiu {n}%",
      filterLabel: "Baixaram de preço",
      channelCta: "As quedas de preço do dia, no seu telefone",
      channelLink: "Seguir o canal",
    },
    heritage: {
      eyebrow: "Do arquivo",
      title: "A Crônica da Camisa",
      sourceLabel: "Fonte",
    },
    contact: {
      title: "Contato",
      p1: "Encontrou um preço desatualizado, uma loja que deveríamos adicionar, ou tem alguma dúvida? Fale conosco.",
      emailLabel: "Email",
      nameLabel: "Nome",
      namePlaceholder: "Seu nome",
      messageLabel: "Mensagem",
      messagePlaceholder: "Conte o que encontrou ou o que precisa...",
      submit: "Enviar mensagem",
      submitting: "Enviando...",
      success: "Pronto! Recebemos sua mensagem, respondemos em breve.",
      error: "Não foi possível enviar. Tente novamente daqui a pouco.",
      orEmail: "Ou escreva direto para:",
    },
    privacy: {
      title: "Política de privacidade",
      updated: "Última atualização: [preencher antes de publicar].",
      intro:
        'Football Cult ("nós") opera este site. Esta página explica quais informações coletamos e como as usamos.',
      collectTitle: "Informações que coletamos",
      collectText:
        "Podemos coletar dados básicos de uso (páginas visitadas, buscas realizadas) por meio de cookies ou ferramentas de análise, e o endereço de email caso você entre em contato conosco ou se inscreva em alertas de preço.",
      affiliateTitle: "Links de afiliado",
      affiliateText:
        "Este site participa de programas de afiliados (como Awin, CJ Affiliate ou Rakuten Advertising). Isso significa que alguns links para lojas terceiras são links de afiliado: se você comprar através deles, a loja pode compartilhar informações da transação (não seus dados pessoais) conosco para calcular a comissão correspondente.",
      thirdPartyTitle: "Terceiros",
      thirdPartyText:
        "Não vendemos suas informações pessoais para terceiros. As lojas para as quais te redirecionamos têm suas próprias políticas de privacidade, que recomendamos revisar antes de comprar.",
      contactTitle: "Contato",
      contactText: "Para qualquer dúvida sobre esta política, escreva para",
    },
    terms: {
      title: "Termos e condições",
      updated: "Última atualização: [preencher antes de publicar].",
      whatTitle: "O que é o Football Cult",
      whatText:
        "Football Cult é um serviço de comparação de preços. Não vendemos produtos, não processamos pagamentos e não somos parte do contrato de compra entre o usuário e a loja selecionada.",
      accuracyTitle: "Precisão dos preços",
      accuracyText:
        "Fazemos o possível para manter os preços atualizados, mas não garantimos que reflitam o preço final no momento da compra (podem variar por estoque, tamanho, custos de envio ou mudanças da loja). O preço final válido é sempre o exibido pela loja no momento do pagamento.",
      ordersTitle: "Compras, envios e devoluções",
      ordersText:
        "Qualquer dúvida sobre sua compra, envio, devolução ou garantia deve ser direcionada diretamente à loja onde você comprou, já que é ela quem processa a venda.",
      affiliateTitle: "Links de afiliado",
      affiliateText:
        "Football Cult participa de programas de afiliados e pode receber uma comissão pelas compras feitas através dos nossos links, sem custo adicional para o usuário.",
    },
    notFound: {
      title: "Fora de jogo",
      text: "Não encontramos esta página. O link pode estar quebrado ou a camisa já não está mais no catálogo.",
      cta: "Voltar ao catálogo",
    },
    recentlyViewed: {
      title: "Vistos recentemente",
      empty: "Você ainda não visitou nenhuma camisa.",
    },
    share: {
      button: "Compartilhar",
      copied: "Link copiado!",
    },
    reportProduct: {
      button: "Reportar produto",
      modalTitle: "Reportar este produto",
      modalIntro: "Conte-nos o que está errado para que possamos revisar.",
      reasonLabel: "Motivo",
      reasonWrongPhoto: "A foto não corresponde",
      reasonWrongPrice: "O preço está errado",
      reasonWrongName: "O nome ou time está errado",
      reasonBrokenLink: "O link para a loja não funciona",
      reasonOther: "Outro",
      detailsLabel: "Conte mais (opcional)",
      detailsPlaceholder: "Descreva o problema...",
      submit: "Enviar relato",
      submitting: "Enviando...",
      success: "Obrigado! Já recebemos seu relato.",
      error: "Não foi possível enviar o relato. Tente novamente.",
      cancel: "Cancelar",
    },
    compare: {
      add: "Comparar",
      remove: "Remover da comparação",
      barTitle: "Comparando",
      viewComparison: "Ver comparação",
      clearAll: "Limpar",
      maxReached: "Você pode comparar até 3 produtos",
      pageTitle: "Comparar produtos",
      empty: "Você ainda não adicionou produtos para comparar.",
      store: "Loja",
      price: "Preço",
      shippingCost: "Frete",
      taxes: "Impostos",
      taxesIncluded: "Incluídos",
      freeShipping: "Grátis",
      shippingToCheck: "a calcular na loja",
      total: "Total",
      sellersLabel: "Vendedores",
      noSellers: "Nenhuma oferta disponível",
      sizes: "Tamanhos",
      viewProduct: "Ver produto",
    },
    botas: {
      navLabel: "Chuteiras",
      exploreSections: "Explore por seção",
      pageTitle: "Chuteiras de futebol",
      pageSubtitle: "{n} modelos reais das lojas aprovadas.",
      badge: "Chuteiras",
      from: "A partir de",
      bestPrice: "Melhor preço",
      shippingIncluded: "com frete incluído.",
      sizesEU: "Tamanhos EU",
      freeShipping: "frete grátis",
      shippingCost: "frete",
      viewOffer: "Ver oferta",
      differentPhotosNote: "Cada loja tem sua própria foto real do produto -- toque em uma para vê-la ampliada.",
      shippingCalculatedAtStore: "frete a calcular na loja",
      sectionAll: "Tudo",
      sectionJerseys: "Camisas",
      sectionBoots: "Chuteiras",
      tiers: { "1+": "Tier 1+ (Super Elite)", "1": "Tier 1 (Elite)", "2": "Tier 2 (Semipro)", "3": "Tier 3 (Amador)", "4": "Tier 4 (Iniciação)" },
      grounds: { FG: { label: "FG · Firme", description: "Firm Ground (Terreno Firme): grama natural seca ou levemente úmida e compacta." }, AG: { label: "AG · Sintético", description: "Artificial Grass (Grama Sintética): grama artificial moderna (3G/4G)." }, SG: { label: "SG · Macio", description: "Soft Ground (Terreno Macio): grama natural muito molhada, encharcada ou com muita lama." }, TF: { label: "TF · Society", description: "Turf / Society: grama sintética curta, cimento liso ou campos de terra batida." }, MG: { label: "MG · Múltiplo", description: "Multi-Ground (Terreno Múltiplo): híbrido de grama natural dura e grama artificial." }, IC: { label: "IC · Futsal", description: "Indoor Court (Futsal): quadra coberta de madeira ou piso liso; sola plana de borracha." } },
      ageAdult: "Adulto",
    },
    guantes: {
      navLabel: "Luvas",
      pageTitle: "Luvas de goleiro",
      pageSubtitle: "{n} modelos reais das lojas aprovadas.",
      badge: "Luvas",
      sizeLabel: "Tamanho",
    },
    pelotas: {
      navLabel: "Bolas",
      pageTitle: "Bolas de futebol",
      pageSubtitle: "{n} modelos reais das lojas aprovadas.",
      badge: "Bolas",
      sizeLabel: "Tamanho",
    },
    tickets: {
      navLabel: "Ingressos",
      pageTitle: "Ingressos de futebol",
      pageH1: "Ingressos de futebol: comparador de preços",
      pageSubtitle: "{n} partidas reais com ingressos disponíveis.",
      clubLabel: "Clube",
      leagueLabel: "Liga",
      venueLabel: "Estádio",
      cityLabel: "Cidade",
      dateLabel: "Data",
      dateFromLabel: "De",
      dateToLabel: "Até",
      soonestFirst: "Data: mais próximos primeiro",
      latestFirst: "Data: mais distantes primeiro",
      singleSourceList: "Por enquanto os preços são da Football TicketNet; ainda não há outra loja para comparar.",
      partialSourceList: "{n} jogos têm preço de duas lojas para comparar; os demais, só da Football TicketNet.",
      singleSourceDetail: "Preço da {store}; ainda não há outra loja para comparar.",
      sameShopNote: "As versões UK e US são a mesma loja: é o mesmo preço em outra moeda, não uma comparação.",
    },
    ropa: {
      navLabel: "Roupas",
      pageTitle: "Roupas e acessórios de futebol",
      pageSubtitle: "{n} peças reais de lojas aprovadas.",
      typeLabel: "Tipo",
      types: { shorts: "Shorts", jacket: "Jaquetas", pants: "Calças", socks: "Meias", sweatshirt: "Moletons", polo: "Polos", set: "Conjuntos", tshirt: "Camisetas", shinguards: "Caneleiras", bag: "Bolsas e mochilas", armband: "Braçadeiras de capitão", baselayer: "Segunda pele e compressão" },
    },
    entrenamiento: {
      navLabel: "Treino",
      pageTitle: "Material de treino",
      pageSubtitle: "{n} artigos reais de lojas aprovadas.",
      typeLabel: "Tipo",
      types: { conos: "Cones", petos: "Coletes", redes: "Redes", elasticos: "Elásticos", material: "Material variado", tactica: "Pranchetas táticas", silbatos: "Apitos", aros: "Arcos", vallas: "Barreiras", escaleras: "Escadas de agilidade", marcadores: "Marcadores", porterias: "Acessórios de baliza", infladores: "Bombas de ar" },
    },
  },
  en: {
    brand: "Football Cult",
    brandTagline: "Compare football shirts, boots and kit.",
    nav: {
      search: "Search",
      categories: "Categories",
      catalog: "Catalog",
      about: "About us",
      contact: "Contact",
      login: "Sign in",
      favorites: "Favorites",
      shipTo: "Ship to",
    },
    countryPanel: {
      title: "Where are you buying from?",
      note: "We filter stores that ship to your country and show prices in your currency (approximate conversion).",
      notAvailable: "No store ships to this country yet for this product.",
      searchPlaceholder: "Search country...",
      noMatches: "We couldn't find that country.",
    },
    favoritesPanel: {
      empty: "You haven't saved anything yet. Tap the heart on a card to save it here.",
      title: "Your favorites",
      viewAll: "View all favorites",
    },
    favoritesPage: {
      title: "Your favorites",
      empty: "You haven't saved anything yet.",
      browse: "Browse the catalog",
      priceAlertNote: "We'll email you if any favorite jersey drops in price.",
    },
    loginPanel: {
      title: "Your account",
      text: "Sign in to save your favorites and access them from any device.",
      googleCta: "Continue with Google",
      or: "or",
      emailPlaceholder: "Your email",
      emailCta: "Send sign-in link",
      emailSending: "Sending...",
      emailSent: "We sent you a sign-in link. Check your email.",
      emailError: "We couldn't send the link. Try again.",
      signedInAs: "Signed in as",
      signOut: "Sign out",
      favoritesGateTitle: "Sign in to save favorites",
      favoritesGateText: "To add products to favorites and see them on any device, you need to sign in first.",
    },
    categoriesMenu: {
      national: "National teams",
      nationalDesc: "Jerseys from national teams",
      clubs: "Clubs",
      clubsDesc: "Club and league jerseys",
      retro: "Retro",
      retroDesc: "Classic and vintage editions",
      soon: "Coming soon",
    },
    hero: {
      eyebrow: "Football heritage, all in one place",
      title: "The collector's catalog",
      subtitle:
        "We compare prices on national team, club, and league jerseys from all over the world. You buy directly wherever you want.",
      cta: "Shop now",
      h1: "Football price comparison:",
      h1Accent: "shirts, boots and gear",
      h1Sub: "We compare {n} products across {s} stores and show the final price at each one.",
      cats: ["Boots", "Clubs", "National teams", "Gloves", "Balls", "Apparel"],
      h1Free: "Free, no sign-up",
      trustShipping: "Price with shipping to your country",
      searchPlaceholder: "Search a shirt, club or era…",
      searchCta: "Search",
      searchTry: "Popular",
    },
    heroSlides: [
      {
        eyebrow: "National teams",
        title: "Your national team's shirt",
        subtitle:
          "Argentina, Brazil, Spain and national team jerseys from all over the world, compared in one place.",
        cta: "Shop national teams",
      },
      {
        eyebrow: "The big clubs",
        title: "The colors you picked as a kid",
        subtitle: "Real Madrid, Boca, Manchester United and hundreds more clubs, at the best real price.",
        cta: "Shop clubs",
      },
      {
        eyebrow: "The retro collection",
        title: "Relics from another era",
        subtitle: "Shirts from 2006 and earlier: second-hand originals and official reissues.",
        cta: "Shop retro",
      },
      {
        eyebrow: "Women's sizing and cuts",
        title: "Made to fit",
        subtitle: "Official jerseys with a women's cut, from stores that actually have stock.",
        cta: "Shop women's",
      },
      {
        eyebrow: "The next generation of fans",
        title: "Future legends",
        subtitle: "Kids jerseys of their idols, in the sizes you need.",
        cta: "Shop kids",
      },
      {
        eyebrow: "Football boots",
        title: "The boots that get you on the pitch",
        subtitle: "Nike, adidas and Puma compared across real stores -- same model, different price.",
        cta: "Shop boots",
      },
      {
        eyebrow: "Goalkeeper gloves",
        title: "For the last line of defense",
        subtitle: "Uhlsport, Reusch and adidas compared across real stores, with price by size.",
        cta: "Shop gloves",
      },
      {
        eyebrow: "Football balls",
        title: "The one that runs the pitch",
        subtitle: "Match and training balls, compared across real stores.",
        cta: "Shop balls",
      },
      {
        eyebrow: "Football tickets",
        title: "Live the match in person",
        subtitle: "Premier League, LaLiga, Champions League and more, with a direct link to the store.",
        cta: "Shop tickets",
      },
      {
        eyebrow: "Football apparel",
        title: "Wear the passion",
        subtitle: "Shorts, jackets, pants and socks compared across real stores.",
        cta: "See apparel",
      },
      {
        eyebrow: "Training",
        title: "Everything for the session",
        subtitle:
          "Training bibs, cones, hurdles, agility ladders and real coaching gear, compared across stores.",
        cta: "See training gear",
      },
    ],
    featured: {
      eyebrow: "Catalog gems",
      title: "Featured jerseys",
    },
    sections: {
      vintage: "Vintage",
    },
    steps: {
      title1: "Search",
      text1: "Type your team, national side, or league.",
      title2: "We compare",
      text2: "We cross-check prices across stores instantly.",
      title3: "You buy",
      text3: "We take you straight to the best deal available.",
    },
    search: {
      label: "Search your national team, club, or league",
      placeholder: "Search a jersey, a squad number, an era... (E.g: Riquelme 2001, Italy 2006, Real Madrid)",
      placeholderBoots: "Search a boot, a brand, a model... (E.g: Predator, Puma Future, Mercurial)",
      placeholderTickets: "Search a match, a team, a stadium... (E.g: Arsenal, Bundesliga, Anfield)",
      placeholderGear: "Search a product, a brand, a club... (E.g: Adidas, Real Madrid, Puma)",
      noResults: 'We couldn\'t find anything for "{query}" yet. We\'re adding more stores every week.',
      allCategories: "All",
      categoryNational: "National teams",
      categoryClubs: "Clubs",
      typeLabel: "Type",
      seasonLabel: "Season",
      ageGroupLabel: "Age",
      ageGroupMen: "Men",
      ageGroupWomen: "Women",
      ageGroupKids: "Kids",
      quickSelectLabel: "Quick picks",
      clearAria: "Clear search",
      resultsCount: "{n} jersey found|{n} jerseys found",
      resultsCountBoots: "{n} pair found|{n} boots found",
      resultsCountAll: "{n} item found|{n} items found",
      sortLabel: "Sort by",
      sortRelevance: "Relevance",
      sortPriceAsc: "Price: low to high",
      sortPriceDesc: "Price: high to low",
      sortNewest: "Newest first",
      sortOldest: "Oldest first",
      filtersButton: "Filters",
      showResults: "Show results",
      brandLabel: "Brand",
      loadMore: "Show more",
      sizeLabel: "Size",
      bootSizeLabel: "Size (EU)",
      bootTierLabel: "Tier / Range",
      bootGroundTypeLabel: "Ground Type",
      colorLabel: "Color",
      colorBlack: "Black",
      colorWhite: "White",
      colorGray: "Gray",
      colorRed: "Red",
      colorOrange: "Orange",
      colorYellow: "Yellow",
      colorGreen: "Green",
      colorTeal: "Teal",
      colorBlue: "Light Blue",
      colorNavy: "Navy",
      colorPurple: "Purple",
      colorPink: "Pink",
      priceRangeLabel: "Price range",
      clearFilters: "Clear filters",
    },
    product: {
      bestPrice: "Best price",
      in: "at",
      outOfStockLabel: "No stock available",
      buy: "Buy",
      soldOut: "Sold out",
      viewStores: "Other stores ({n})",
      hideStores: "Hide stores",
      onlyIn: "Only at {store}",
      comparingStores: "Comparing {n} stores",
      sizesRange: "Sizes {range}",
      cardCompare: "Compare {n} stores",
      cardSaving: "up to -{pct}%",
      shippingIncluded: "shipping incl.",
      shippingNotIncluded: "shipping not incl.",
    },
    detail: {
      backToCatalog: "Back to catalog",
      chooseSize: "Choose your size",
      allSizes: "All stores",
      notAvailableInSize: "Not available in size {size}",
      notAvailableInCountry: "Not available for shipping to {country}",
      allSoldOut: "All offers for this jersey are sold out for now.",
      soldOutTitle: "Sold out right now",
      soldOutAlternatives: "In-stock alternatives from the same team:",
      storesCompared: "{n} stores compared",
      storesComparedOne: "1 store with this size",
      priceHistoryLabel: "Price history (last {n} days)",
      basePrice: "Price",
      shipping: "Shipping",
      total: "Total",
      viewInStore: "View in store",
      photoPlaceholder: "Product photo coming soon",
      currencyNote: "Real price from each store in its original currency. The store may show you a different currency based on your location, but charges this same price.",
      replicaBadge: "Replica (unofficial)",
      marketplaceBadge: "Marketplace",
      marketplaceHint: "Sold by an independent seller on a marketplace: each seller sets the price and condition. Check their feedback before you buy.",
      trustLine: "We compare official and authorised stores, plus marketplaces. We flag every replica and every marketplace seller before you click.",
      trustLink: "How to spot a genuine shirt",
      manufacturerCode: "Manufacturer code",
      bestPriceBadge: "Best price",
      bestOfficialBadge: "Best official",
      retroBadge: "Retro / Collection",
      from: "From",
      viewFullComparison: "View full comparison",
      sameTeamEyebrow: "More from this team",
      sameTeamTitle: "More from this team",
      sameSizeEyebrow: "In your size",
      sameSizeTitle: "Other deals in your size",
      realShippingTo: "Real shipping to {country}",
      importCharges: "Import charges",
      checkingRealShipping: "Calculating real shipping to your country…",
      includedInTotal: "included in the total",
      authenticityGuideLink: "How to tell if it's genuine?",
      pricesUpdatedOn: "Prices updated on {date}",
      priceAlertCtaOff: "🔔 Notify me if the price drops",
      priceAlertCtaOn: "✓ We'll email you if it drops",
      priceAlertPrompt: "Leave your email and we'll tell you if it drops",
      priceAlertPlaceholder: "you@mail.com",
      priceAlertSubmit: "Notify me",
      priceAlertDone: "Done. We'll email you if the price drops.",
      priceAlertConfirm: "Almost done: we've sent you an email. Click the link to turn the alert on.",
      priceAlertError: "Couldn't save that. Try again.",
      savings: "You save {amount} ({pct}%) versus the dearest store",
      savingsVsMedian: "You save {amount} ({pct}%) versus the median price across {n} stores",
      goToStore: "Go to {store}",
      priceMinLine: "Lowest recorded in {days} days: {price}",
      priceBelowMedian: "Today it is {pct}% below its median price",
      priceAboveMedian: "Today it is {pct}% above its median price",
      priceStable: "No price change in {days} days",
      versionPlayer: "Player version",
      versionFan: "Fan version",
    },
    footer: {
      priceStudy: "Price study",
      catalogIndex: "Catalogue index",
      about: "About us",
      contact: "Contact",
      privacy: "Privacy",
      terms: "Terms",
      sizeGuide: "Size Guide",
      authenticity: "Authenticity",
      brazil: "Brazilian Football",
      argentina: "Argentine Football",
      france: "French Football",
      italy: "Italian Football",
      disclaimer:
        "Football Cult is a price comparison site. We don't sell products directly: we redirect you to third-party stores to complete your purchase. Some links are affiliate links, meaning we may earn a commission at no extra cost to you.",
    },
    about: {
      title: "About us",
      p1: "We're a small team of football fans. We got tired of opening twenty tabs every time we wanted a shirt or a pair of boots at the best price, so we built the comparison site we wished we had.",
      p2: "Football Cult is an independent price comparison site. We don't sell anything: no warehouse, no payments, no shipping or returns. When you pick an offer, we send you to the store and you buy there, on its terms.",
      p3: "We're funded by affiliate links: if you buy after clicking one, the store may pay us a small commission, at no extra cost to you. No store pays to be listed or to appear first.",
      howTitle: "How we pick the offers",
      how: [
        "We only group offers for the same product: same team, season and kit for shirts; same manufacturer code or EAN for boots and gear. Player and fan versions are kept apart.",
        "We rank by final price: price plus shipping to the country you choose in the selector. Commission never changes the order.",
        "Prices are refreshed every night from the stores' catalogues, and eBay shipping is checked live.",
        "We flag unofficial replicas and marketplace sellers before you click.",
      ],
      p4: "If you spot a wrong price, a photo that doesn't match or a store we should add, write to us from the Contact page or with the report button on each product.",
      legalNote: "The legally required details of the site owner are in the",
      legalLink: "Legal notice",
      moneyLink: "How we make money",
    },
    sizeGuide: {
      title: "Size Guide",
      intro: "Football jerseys don't fit like everyday clothing — most have an athletic cut made for playing, not daily wear. Before you buy, it's worth keeping these points in mind.",
      fitTitle: "Authentic vs. replica: the cut isn't the same",
      fitText: "The 'authentic' version (what players actually wear, sometimes called 'match' or under each brand's own tech name) has a body-hugging cut. The 'replica' or fan version has a looser, more comfortable everyday cut. If you prefer it roomier, look for replica; if you want the real match fit, look for authentic — either way it won't always match your usual T-shirt size.",
      measureTitle: "The safest way to choose: compare, don't guess",
      measureText: "Instead of relying only on your usual size, measure a jersey you already own and fits well (chest width armpit to armpit, and length shoulder to hip) and compare those measurements to the size chart each store publishes on its own product page.",
      brandsTitle: "Every brand sizes differently",
      brandsText: "Nike, Adidas, Puma and the rest don't use exactly the same sizing between them — an M from one brand isn't necessarily the same as an M from another. Always check the specific size chart for that store and brand before confirming your purchase.",
      kidsTitle: "Kids sizing",
      kidsText: "Kids' sizing usually runs by age or height (e.g. 8 years, 128 cm) instead of S/M/L, and these conversions also vary by brand — same rule applies: compare against something they already own before choosing.",
      note: "Every product page filters to the sizes actually available per store — but the final fit depends on the store and brand, not on Football Cult. When in doubt, the store's own size chart is always the most reliable source.",
    },
    authenticity: {
      title: "How to Verify Authenticity",
      intro: "Football Cult doesn't sell directly — we redirect you to the real store to complete your purchase there. That means the authenticity of what you buy depends on the store, not on us — but we can help you spot real signals before you decide.",
      termsTitle: "'Authentic' and 'replica' aren't the same thing",
      termsText: "'Authentic' (or 'match') is the version with the technology and cut players actually wear on the pitch, officially licensed by the club or federation. 'Replica' is the fan version — also officially licensed in the vast majority of cases, but cut and made for everyday wear, not playing. Neither one is a counterfeit — they're two different official products at different prices.",
      redFlagsTitle: "Signs something isn't what it claims to be",
      redFlagsText: "A price well below every other offer for the same product, generic photos that don't match the real crest/sponsor, no size chart of its own, or a store domain you don't recognize and can't find anywhere else — these are the most common signs of an unreliable seller. Always buy through the link that takes you directly to the store, and never share your payment details anywhere else.",
      ourBadgeTitle: "How we flag it on the site",
      ourBadgeText: "When we identify that a specific offer comes from a store that exclusively sells unofficial replicas, we mark that offer with a 'Replica (unofficial)' label directly on it — so you know before you click, not after.",
      note: "If what you receive doesn't match what you saw on Football Cult, the claim goes directly to the store where you bought it — we don't process payments or shipping. You can use the 'Report product' button on any listing to let us know something doesn't match, so we can look into it.",
    },
    brazil: {
      title: "Brazilian Football",
      intro: "At Football Cult we compare jersey prices for the Brazilian national team and fourteen clubs from the country, including five official club stores integrated directly into our catalog.",
      storesTitle: "Official stores we've integrated",
      storesText: "We've added five official Brazilian club stores through Rakuten Advertising: Santos Store, Inter Store (Internacional), Cruzeiro Store, Shop Timão (Corinthians), and Loja PST (Sport Recife). An offer from one of these stores is a direct purchase from the club's own store, not a reseller.",
      clubsTitle: "What we cover",
      clubsText: "Beyond the national team (Brazil), we compare jerseys from Flamengo, Palmeiras, Santos, Corinthians, Grêmio, São Paulo, Cruzeiro, Atlético Mineiro, Internacional, Vasco da Gama, Fluminense, Sport Recife, Botafogo, and Bahia — from both the official club stores and other online stores that also sell licensed merchandise.",
      heritageTitle: "Jerseys with history",
      heritageText: "Some Brazilian national team jerseys in the catalog carry the \"Shirt's Chronicle\" label, with real context about the match they were worn in and a cited source — like the shirt from the 1994 World Cup final in the United States.",
      note: "Football Cult doesn't sell directly — we redirect you to the store to complete your purchase there. For the five official club stores, that means buying directly from Santos, Internacional, Cruzeiro, Corinthians, or Sport Recife — not from an unofficial reseller.",
    },
    argentina: {
      title: "Argentine Football",
      intro: "At Football Cult we compare jersey prices for the Argentine national team, from the retro archive to the current home kit, across {n} different products in the catalog.",
      comparisonTitle: "Where price comparison is real",
      comparisonText: "The 2026 home jersey is the most-compared item in the Argentine catalog: the same jersey appears across {a} different stores, and the away kit across {b}. Beyond the main kits, the catalog also covers kids' sizes, goalkeeper, training, and pre-match jerseys.",
      retroTitle: "A retro archive back to 1982",
      retroText: "We've added retro Argentina jerseys from 1982 to today, including both the home and away editions worn during the Qatar 2022 title win.",
      heritageTitle: "Jerseys with history",
      heritageText: "The Qatar 2022 home jersey in the catalog carries the \"Shirt's Chronicle\" label, citing the actual match it was worn in — the final on 18 December 2022 against France, decided on penalties.",
      note: "Football Cult doesn't sell directly — we redirect you to the store to complete your purchase there. Beyond the European stores, we compare shops that sell in Argentina and in pesos: Newsport, Open Sports, Sporting, Sportotal, Dexter, Stock Center, Nike, Boca Shop and Tienda River. Puma's official Argentine store (ar.puma.com) is also integrated into the catalog for Independiente, the club whose kits Puma makes.",
    },
    france: {
      title: "French Football",
      intro: "At Football Cult we compare jersey prices for the French national team, with {n} products in the catalog, from the retro archive to the current home kit.",
      comparisonTitle: "Where price comparison is real",
      comparisonText: "The 2026 home jersey is the most-compared item in the French catalog: the same jersey appears across {a} different stores, and the away kit across {b}. The catalog also covers goalkeeper, training, pre-match, and kids' jerseys.",
      retroTitle: "A retro archive back to 1950",
      retroText: "We've added retro France jerseys from 1950 to today, including pieces from both of their World Cup wins.",
      heritageTitle: "Jerseys with history",
      heritageText: "The catalog carries two jerseys with the \"Shirt's Chronicle\" label from France's two World Cup wins: the 1998 shirt (a 3-0 win over Brazil, with a Zidane brace) and the 2018 shirt (a 4-2 win over Croatia, with Mbappé becoming only the second teenager, after Pelé, to score in a final).",
      note: "Football Cult doesn't sell directly — we redirect you to the store to complete your purchase there.",
    },
    italy: {
      title: "Italian Football",
      intro: "At Football Cult we compare jersey prices for the Italian national team, with {n} products in the catalog, from the retro archive to the current home kit.",
      comparisonTitle: "Where price comparison is real",
      comparisonText: "The 2026 home and away jerseys are the most-compared items in the Italian catalog: each one appears across {a} different stores. The catalog also covers goalkeeper, training, several pre-match versions, and kids' jerseys.",
      retroTitle: "A retro archive back to 1970",
      retroText: "We've added retro Italy jerseys from 1970 to today, including pieces from their 1994 and 2006 World Cup finals.",
      heritageTitle: "Jerseys with history",
      heritageText: "The catalog carries two jerseys with the \"Shirt's Chronicle\" label from two Italy World Cup finals: the 1994 shirt (a 0-0 draw with Brazil, remembered for Roberto Baggio's missed penalty) and the 2006 shirt (a 1-1 draw with France, decided on penalties after Zidane was sent off for headbutting Materazzi).",
      note: "Football Cult doesn't sell directly — we redirect you to the store to complete your purchase there.",
    },
    retroGuideLink: "What counts as retro? Read the guide",
    priceDrop: {
      eyebrow: "Price tracker",
      title: "Price drops in every store, eBay included",
      badge: "Down {n}%",
      filterLabel: "Price drops",
      channelCta: "Today's price drops, on your phone",
      channelLink: "Follow the channel",
    },
    heritage: {
      eyebrow: "From the archive",
      title: "The Shirt's Chronicle",
      sourceLabel: "Source",
    },
    contact: {
      title: "Contact",
      p1: "Found an outdated price, a store we should add, or have a question? Get in touch.",
      emailLabel: "Email",
      nameLabel: "Name",
      namePlaceholder: "Your name",
      messageLabel: "Message",
      messagePlaceholder: "Tell us what you found or what you need...",
      submit: "Send message",
      submitting: "Sending...",
      success: "Done! We got your message, we'll get back to you soon.",
      error: "Couldn't send it. Try again in a bit.",
      orEmail: "Or email us directly at:",
    },
    privacy: {
      title: "Privacy Policy",
      updated: "Last updated: [fill in before publishing].",
      intro:
        'Football Cult ("we") operates this website. This page explains what information we collect and how we use it.',
      collectTitle: "Information we collect",
      collectText:
        "We may collect basic usage data (pages visited, searches performed) through cookies or analytics tools, and your email address if you contact us or sign up for price alerts.",
      affiliateTitle: "Affiliate links",
      affiliateText:
        "This site participates in affiliate programs (such as Awin, CJ Affiliate, or Rakuten Advertising). This means some links to third-party stores are affiliate links: if you buy through them, the store may share transaction information (not your personal data) with us to calculate the corresponding commission.",
      thirdPartyTitle: "Third parties",
      thirdPartyText:
        "We don't sell your personal information to third parties. The stores we redirect you to have their own privacy policies, which we recommend reviewing before buying.",
      contactTitle: "Contact",
      contactText: "For any questions about this policy, write to us at",
    },
    terms: {
      title: "Terms & Conditions",
      updated: "Last updated: [fill in before publishing].",
      whatTitle: "What is Football Cult",
      whatText:
        "Football Cult is a price comparison service. We don't sell products, don't process payments, and are not party to the purchase contract between the user and the selected store.",
      accuracyTitle: "Price accuracy",
      accuracyText:
        "We do our best to keep prices up to date, but we don't guarantee they reflect the final price at checkout (they may vary by stock, size, shipping costs, or store changes). The valid final price is always the one shown by the store at checkout.",
      ordersTitle: "Orders, shipping and returns",
      ordersText:
        "Any question about your order, shipping, return, or warranty should be directed to the store where you bought it, since they process the sale.",
      affiliateTitle: "Affiliate links",
      affiliateText:
        "Football Cult participates in affiliate programs and may earn a commission from purchases made through our links, at no extra cost to the user.",
    },
    notFound: {
      title: "Offside",
      text: "We couldn't find this page. The link may be broken or the jersey may no longer be in the catalog.",
      cta: "Back to catalog",
    },
    recentlyViewed: {
      title: "Recently viewed",
      empty: "You haven't viewed any jerseys yet.",
    },
    share: {
      button: "Share",
      copied: "Link copied!",
    },
    reportProduct: {
      button: "Report product",
      modalTitle: "Report this product",
      modalIntro: "Tell us what's wrong so we can review it.",
      reasonLabel: "Reason",
      reasonWrongPhoto: "The photo doesn't match",
      reasonWrongPrice: "The price is wrong",
      reasonWrongName: "The name or team is wrong",
      reasonBrokenLink: "The store link is broken",
      reasonOther: "Other",
      detailsLabel: "Tell us more (optional)",
      detailsPlaceholder: "Describe the issue...",
      submit: "Send report",
      submitting: "Sending...",
      success: "Thanks! We got your report.",
      error: "Couldn't send the report. Please try again.",
      cancel: "Cancel",
    },
    compare: {
      add: "Compare",
      remove: "Remove from comparison",
      barTitle: "Comparing",
      viewComparison: "View comparison",
      clearAll: "Clear",
      maxReached: "You can compare up to 3 products",
      pageTitle: "Compare products",
      empty: "You haven't added any products to compare yet.",
      store: "Store",
      price: "Price",
      shippingCost: "Shipping",
      taxes: "Taxes",
      taxesIncluded: "Included",
      freeShipping: "Free",
      shippingToCheck: "calculated at the store",
      total: "Total",
      sellersLabel: "Sellers",
      noSellers: "No offers available",
      sizes: "Sizes",
      viewProduct: "View product",
    },
    botas: {
      navLabel: "Boots",
      exploreSections: "Explore by section",
      pageTitle: "Football boots",
      pageSubtitle: "{n} real models from approved stores.",
      badge: "Boots",
      from: "From",
      bestPrice: "Best price",
      shippingIncluded: "shipping included.",
      sizesEU: "EU sizes",
      freeShipping: "free shipping",
      shippingCost: "shipping",
      viewOffer: "View offer",
      differentPhotosNote: "Each store has its own real product photo -- tap one to view it larger.",
      shippingCalculatedAtStore: "shipping calculated at the store",
      sectionAll: "All",
      sectionJerseys: "Jerseys",
      sectionBoots: "Boots",
      tiers: { "1+": "Tier 1+ (Super Elite)", "1": "Tier 1 (Elite)", "2": "Tier 2 (Semi-pro)", "3": "Tier 3 (Amateur)", "4": "Tier 4 (Entry level)" },
      grounds: { FG: { label: "FG · Firm", description: "Firm Ground: dry or slightly damp, compact natural grass." }, AG: { label: "AG · Artificial", description: "Artificial Grass: modern synthetic turf (3G/4G)." }, SG: { label: "SG · Soft", description: "Soft Ground: very wet, muddy natural grass." }, TF: { label: "TF · Turf", description: "Turf: synthetic carpet, polished concrete or hard dirt pitches." }, MG: { label: "MG · Multi", description: "Multi-Ground: hybrid for hard natural grass and artificial turf." }, IC: { label: "IC · Futsal", description: "Indoor Court (Futsal): indoor hall with wooden or smooth synthetic floor; flat rubber sole." } },
      ageAdult: "Adult",
    },
    guantes: {
      navLabel: "Gloves",
      pageTitle: "Goalkeeper gloves",
      pageSubtitle: "{n} real models from approved stores.",
      badge: "Gloves",
      sizeLabel: "Size",
    },
    pelotas: {
      navLabel: "Balls",
      pageTitle: "Football balls",
      pageSubtitle: "{n} real models from approved stores.",
      badge: "Balls",
      sizeLabel: "Size",
    },
    tickets: {
      navLabel: "Tickets",
      pageTitle: "Football tickets",
      pageH1: "Football tickets: price comparison",
      pageSubtitle: "{n} real matches with tickets available.",
      clubLabel: "Club",
      leagueLabel: "League",
      venueLabel: "Stadium",
      cityLabel: "City",
      dateLabel: "Date",
      dateFromLabel: "From",
      dateToLabel: "To",
      soonestFirst: "Date: soonest first",
      latestFirst: "Date: latest first",
      singleSourceList: "For now prices come from Football TicketNet; there is no other store to compare yet.",
      partialSourceList: "{n} matches have prices from two stores to compare; the rest are from Football TicketNet only.",
      singleSourceDetail: "Price from {store}; there is no other store to compare yet.",
      sameShopNote: "The UK and US versions are the same store: the same price in another currency, not a comparison.",
    },
    ropa: {
      navLabel: "Apparel",
      pageTitle: "Football apparel & accessories",
      pageSubtitle: "{n} real items from approved stores.",
      typeLabel: "Type",
      types: { shorts: "Shorts", jacket: "Jackets", pants: "Pants", socks: "Socks", sweatshirt: "Sweatshirts", polo: "Polos", set: "Sets", tshirt: "T-shirts", shinguards: "Shin guards", bag: "Bags", armband: "Captain armbands", baselayer: "Base layers & compression" },
    },
    entrenamiento: {
      navLabel: "Training",
      pageTitle: "Training equipment",
      pageSubtitle: "{n} real items from approved stores.",
      typeLabel: "Type",
      types: { conos: "Cones", petos: "Training bibs", redes: "Nets", elasticos: "Resistance bands", material: "Assorted gear", tactica: "Tactic boards", silbatos: "Whistles", aros: "Agility hoops", vallas: "Hurdles", escaleras: "Agility ladders", marcadores: "Floor markers", porterias: "Goal accessories", infladores: "Ball pumps" },
    },
  },
  fr: {
    brand: "Football Cult",
    brandTagline: "Comparateur de maillots, crampons et équipement.",
    nav: {
      search: "Recherche",
      categories: "Catégories",
      catalog: "Catalogue",
      about: "À propos",
      contact: "Contact",
      login: "Se connecter",
      favorites: "Favoris",
      shipTo: "Livraison vers",
    },
    countryPanel: {
      title: "Vous achetez depuis où ?",
      note: "Nous filtrons les boutiques qui livrent dans votre pays et affichons les prix dans votre devise (conversion approximative).",
      notAvailable: "Aucune boutique ne livre encore ce produit dans ce pays.",
      searchPlaceholder: "Rechercher un pays...",
      noMatches: "Nous n'avons pas trouvé ce pays.",
    },
    favoritesPanel: {
      empty: "Vous n'avez encore rien enregistré. Touchez le cœur sur une fiche pour l'enregistrer ici.",
      title: "Vos favoris",
      viewAll: "Voir tous les favoris",
    },
    favoritesPage: {
      title: "Vos favoris",
      empty: "Vous n'avez encore rien enregistré.",
      browse: "Explorer le catalogue",
      priceAlertNote: "Nous vous préviendrons par mail si un maillot favori baisse de prix.",
    },
    loginPanel: {
      title: "Votre compte",
      text: "Connectez-vous pour enregistrer vos favoris et y accéder depuis n'importe quel appareil.",
      googleCta: "Continuer avec Google",
      or: "ou",
      emailPlaceholder: "Votre email",
      emailCta: "Envoyer le lien de connexion",
      emailSending: "Envoi en cours...",
      emailSent: "Nous vous avons envoyé un lien de connexion. Vérifiez vos mails.",
      emailError: "Impossible d'envoyer le lien. Réessayez.",
      signedInAs: "Connecté en tant que",
      signOut: "Se déconnecter",
      favoritesGateTitle: "Connectez-vous pour enregistrer des favoris",
      favoritesGateText: "Pour ajouter des produits aux favoris et les voir sur n'importe quel appareil, vous devez d'abord vous connecter.",
    },
    categoriesMenu: {
      national: "Sélections nationales",
      nationalDesc: "Maillots des équipes nationales",
      clubs: "Clubs",
      clubsDesc: "Maillots de clubs et de championnats",
      retro: "Rétro",
      retroDesc: "Éditions classiques et vintage",
      soon: "Bientôt disponible",
    },
    hero: {
      eyebrow: "Le patrimoine du football, tout au même endroit",
      title: "Le catalogue du collectionneur",
      subtitle:
        "Nous comparons les prix des maillots de sélections, de clubs et de championnats du monde entier. Vous achetez directement où vous voulez.",
      cta: "Acheter maintenant",
      h1: "Comparateur de prix foot :",
      h1Accent: "maillots, crampons et équipement",
      h1Sub: "Nous comparons {n} produits dans {s} boutiques et affichons le prix final de chacune.",
      cats: ["Crampons", "Clubs", "Sélections", "Gants", "Ballons", "Vêtements"],
      h1Free: "Gratuit, sans inscription",
      trustShipping: "Prix avec livraison chez vous",
      searchPlaceholder: "Maillot, club ou époque…",
      searchCta: "Chercher",
      searchTry: "Populaires",
    },
    heroSlides: [
      {
        eyebrow: "Sélections nationales",
        title: "Le maillot de votre sélection",
        subtitle:
          "Argentine, Brésil, Espagne et les sélections du monde entier, comparées au même endroit.",
        cta: "Voir les sélections",
      },
      {
        eyebrow: "Les grands clubs",
        title: "Les couleurs que vous portiez enfant",
        subtitle: "Real Madrid, Boca, Manchester United et des centaines d'autres clubs, au meilleur prix réel.",
        cta: "Voir les clubs",
      },
      {
        eyebrow: "La collection rétro",
        title: "Des reliques d'une autre époque",
        subtitle: "Maillots de 2006 et avant : originaux d'époque d'occasion et rééditions officielles.",
        cta: "Voir la collection rétro",
      },
      {
        eyebrow: "Coupes et tailles femme",
        title: "Fait pour vous",
        subtitle: "Maillots officiels coupe femme, chez des boutiques qui ont vraiment du stock.",
        cta: "Voir la collection femme",
      },
      {
        eyebrow: "La prochaine génération de supporters",
        title: "Futures légendes",
        subtitle: "Les maillots enfant de leurs idoles, dans les tailles qu'il vous faut.",
        cta: "Voir la collection enfant",
      },
      {
        eyebrow: "Chaussures de football",
        title: "Les crampons qui vous mènent sur le terrain",
        subtitle: "Nike, adidas et Puma comparés entre boutiques réelles -- même modèle, prix différent.",
        cta: "Voir les chaussures",
      },
      {
        eyebrow: "Gants de gardien",
        title: "Pour celui qui défend",
        subtitle: "Uhlsport, Reusch et adidas comparés entre boutiques réelles, avec prix par taille.",
        cta: "Voir les gants",
      },
      {
        eyebrow: "Ballons de football",
        title: "Celui qui mène le jeu",
        subtitle: "Ballons de match et d'entraînement, comparés entre boutiques réelles.",
        cta: "Voir les ballons",
      },
      {
        eyebrow: "Billets de football",
        title: "Vivez le match en direct",
        subtitle: "Premier League, LaLiga, Ligue des Champions et plus, avec lien direct vers la boutique.",
        cta: "Voir les billets",
      },
      {
        eyebrow: "Vêtements de football",
        title: "Pour porter la passion",
        subtitle: "Shorts, vestes, pantalons et chaussettes comparés entre boutiques réelles.",
        cta: "Voir les vêtements",
      },
      {
        eyebrow: "Entraînement",
        title: "Tout pour la séance",
        subtitle:
          "Chasubles, cônes, haies, échelles de rythme et matériel d'entraînement réel, comparés entre boutiques.",
        cta: "Voir le matériel",
      },
    ],
    featured: {
      eyebrow: "Pépites du catalogue",
      title: "Maillots en vedette",
    },
    sections: {
      vintage: "Vintage",
    },
    steps: {
      title1: "Recherchez",
      text1: "Tapez votre club, votre sélection ou votre championnat.",
      title2: "Nous comparons",
      text2: "Nous vérifions les prix entre boutiques instantanément.",
      title3: "Vous achetez",
      text3: "Nous vous emmenons directement vers la meilleure offre disponible.",
    },
    search: {
      label: "Recherchez votre sélection, club ou championnat",
      placeholder: "Recherchez un maillot, un numéro, une époque... (Ex : Riquelme 2001, Italie 2006, Real Madrid)",
      placeholderBoots: "Recherchez une chaussure, une marque, un modèle... (Ex : Predator, Puma Future, Mercurial)",
      placeholderTickets: "Recherchez un match, une équipe, un stade... (Ex : Paris Saint-Germain, Bundesliga, Anfield)",
      placeholderGear: "Recherchez un produit, une marque, un club... (Ex : Adidas, Real Madrid, Puma)",
      noResults: 'Nous n\'avons encore rien trouvé pour "{query}". Nous ajoutons de nouvelles boutiques chaque semaine.',
      allCategories: "Tout",
      categoryNational: "Sélections nationales",
      categoryClubs: "Clubs",
      typeLabel: "Type",
      seasonLabel: "Saison",
      ageGroupLabel: "Âge",
      ageGroupMen: "Homme",
      ageGroupWomen: "Femme",
      ageGroupKids: "Enfant",
      quickSelectLabel: "Sélection rapide",
      clearAria: "Effacer la recherche",
      resultsCount: "{n} maillot trouvé|{n} maillots trouvés",
      resultsCountBoots: "{n} chaussure trouvée|{n} chaussures trouvées",
      resultsCountAll: "{n} article trouvé|{n} articles trouvés",
      sortLabel: "Trier par",
      sortRelevance: "Pertinence",
      sortPriceAsc: "Prix : croissant",
      sortPriceDesc: "Prix : décroissant",
      sortNewest: "Plus récent",
      sortOldest: "Plus ancien",
      filtersButton: "Filtres",
      showResults: "Voir les résultats",
      brandLabel: "Marque",
      loadMore: "Voir plus",
      sizeLabel: "Taille",
      bootSizeLabel: "Pointure (EU)",
      bootTierLabel: "Niveau / Gamme",
      bootGroundTypeLabel: "Type de Crampons",
      colorLabel: "Couleur",
      colorBlack: "Noir",
      colorWhite: "Blanc",
      colorGray: "Gris",
      colorRed: "Rouge",
      colorOrange: "Orange",
      colorYellow: "Jaune",
      colorGreen: "Vert",
      colorTeal: "Turquoise",
      colorBlue: "Bleu ciel",
      colorNavy: "Bleu marine",
      colorPurple: "Violet",
      colorPink: "Rose",
      priceRangeLabel: "Fourchette de prix",
      clearFilters: "Effacer les filtres",
    },
    product: {
      bestPrice: "Meilleur prix",
      in: "chez",
      outOfStockLabel: "Aucun stock disponible",
      buy: "Acheter",
      soldOut: "Épuisé",
      viewStores: "Autres boutiques ({n})",
      hideStores: "Masquer les boutiques",
      onlyIn: "Seulement chez {store}",
      comparingStores: "Comparaison de {n} boutiques",
      sizesRange: "Tailles {range}",
      cardCompare: "Compare {n} boutiques",
      cardSaving: "jusqu'à -{pct}%",
      shippingIncluded: "livraison incl.",
      shippingNotIncluded: "livraison non incl.",
    },
    detail: {
      backToCatalog: "Retour au catalogue",
      chooseSize: "Choisissez votre taille",
      allSizes: "Toutes les boutiques",
      notAvailableInSize: "Non disponible en taille {size}",
      notAvailableInCountry: "Livraison non disponible vers {country}",
      allSoldOut: "Toutes les offres pour ce maillot sont épuisées pour le moment.",
      soldOutTitle: "Épuisé pour le moment",
      soldOutAlternatives: "Alternatives du même club en stock :",
      storesCompared: "{n} boutiques comparées",
      storesComparedOne: "1 boutique dans cette taille",
      priceHistoryLabel: "Évolution du prix (derniers {n} jours)",
      basePrice: "Prix",
      shipping: "Livraison",
      total: "Total",
      viewInStore: "Voir dans la boutique",
      photoPlaceholder: "Photo du produit bientôt disponible",
      currencyNote: "Prix réel de chaque boutique dans sa devise d'origine. La boutique peut vous afficher une autre devise selon votre localisation, mais facture ce même prix.",
      replicaBadge: "Réplique (non officielle)",
      marketplaceBadge: "Marketplace",
      marketplaceHint: "Vendu par un vendeur indépendant sur une marketplace : chaque vendeur fixe le prix et l'état. Vérifiez ses avis avant d'acheter.",
      trustLine: "Nous comparons des boutiques officielles et agréées, ainsi que des marketplaces. Nous signalons chaque réplique et chaque vendeur de marketplace avant que vous cliquiez.",
      trustLink: "Comment reconnaître un maillot authentique",
      manufacturerCode: "Référence fabricant",
      bestPriceBadge: "Meilleur prix",
      bestOfficialBadge: "Meilleur officiel",
      retroBadge: "Rétro / Collection",
      from: "À partir de",
      viewFullComparison: "Voir la comparaison complète",
      sameTeamEyebrow: "Plus de cette équipe",
      sameTeamTitle: "Plus de cette équipe",
      sameSizeEyebrow: "Dans votre taille",
      sameSizeTitle: "D'autres offres dans votre taille",
      realShippingTo: "Livraison réelle vers {country}",
      importCharges: "Frais d'importation",
      checkingRealShipping: "Calcul de la livraison réelle vers votre pays…",
      includedInTotal: "inclus dans le total",
      authenticityGuideLink: "Comment savoir si c'est authentique ?",
      pricesUpdatedOn: "Prix mis à jour le {date}",
      priceAlertCtaOff: "🔔 Prévenez-moi si le prix baisse",
      priceAlertCtaOn: "✓ On vous préviendra par mail",
      priceAlertPrompt: "Laissez votre e-mail et on vous prévient si ça baisse",
      priceAlertPlaceholder: "vous@mail.com",
      priceAlertSubmit: "Me prévenir",
      priceAlertDone: "C'est fait. On vous écrit si le prix baisse.",
      priceAlertConfirm: "Presque fini : nous vous avons envoyé un e-mail. Cliquez sur le lien pour activer l'alerte.",
      priceAlertError: "Enregistrement impossible. Réessayez.",
      savings: "Vous économisez {amount} ({pct}%) face à la boutique la plus chère",
      savingsVsMedian: "Vous économisez {amount} ({pct}%) par rapport au prix médian de {n} boutiques",
      goToStore: "Aller chez {store}",
      priceMinLine: "Plus bas enregistré en {days} jours : {price}",
      priceBelowMedian: "Aujourd'hui {pct}% sous son prix médian",
      priceAboveMedian: "Aujourd'hui {pct}% au-dessus de son prix médian",
      priceStable: "Aucun changement de prix depuis {days} jours",
      versionPlayer: "Version joueur",
      versionFan: "Version supporter",
    },
    footer: {
      priceStudy: "Étude des prix",
      catalogIndex: "Index du catalogue",
      about: "À propos",
      contact: "Contact",
      privacy: "Confidentialité",
      terms: "Conditions",
      sizeGuide: "Guide des tailles",
      authenticity: "Authenticité",
      brazil: "Football brésilien",
      argentina: "Football argentin",
      france: "Football français",
      italy: "Football italien",
      disclaimer:
        "Football Cult est un site de comparaison de prix. Nous ne vendons pas de produits directement : nous vous redirigeons vers des boutiques tierces pour finaliser votre achat. Certains liens sont des liens d'affiliation, ce qui signifie que nous pouvons percevoir une commission sans coût supplémentaire pour vous.",
    },
    about: {
      title: "À propos de nous",
      p1: "Nous sommes une petite équipe de passionnés de football. Lassés d'ouvrir vingt onglets chaque fois que nous cherchions un maillot ou des crampons au meilleur prix, nous avons créé le comparateur que nous aurions aimé avoir.",
      p2: "Football Cult est un comparateur de prix indépendant. Nous ne vendons rien : pas d'entrepôt, pas de paiement, ni livraison ni retours. Quand vous choisissez une offre, nous vous envoyons vers la boutique et l'achat se fait chez elle, selon ses conditions.",
      p3: "Nous nous finançons grâce à des liens d'affiliation : si vous achetez après avoir cliqué sur l'un d'eux, la boutique peut nous verser une petite commission, sans aucun coût supplémentaire pour vous. Aucune boutique ne paie pour apparaître ni pour être en tête.",
      howTitle: "Comment nous choisissons les offres",
      how: [
        "Nous ne regroupons que les offres du même produit : même équipe, saison et maillot pour les maillots ; même référence fabricant ou EAN pour les crampons et l'équipement. Les versions joueur et supporter restent séparées.",
        "Nous classons par prix final : prix plus livraison vers le pays choisi dans le sélecteur. La commission ne change jamais l'ordre.",
        "Les prix sont mis à jour chaque nuit à partir des catalogues des boutiques, et la livraison eBay est vérifiée en direct.",
        "Nous signalons les répliques non officielles et les vendeurs de marketplace avant que vous cliquiez.",
      ],
      p4: "Si vous voyez un prix erroné, une photo qui ne correspond pas ou une boutique que nous devrions ajouter, écrivez-nous depuis la page Contact ou avec le bouton de signalement de chaque fiche.",
      legalNote: "Les informations légales sur le titulaire du site figurent dans les",
      legalLink: "Mentions légales",
      moneyLink: "Comment nous gagnons de l'argent",
    },
    sizeGuide: {
      title: "Guide des Tailles",
      intro: "Les maillots de football ne se taillent pas comme les vêtements du quotidien : la plupart ont une coupe sportive, pensée pour jouer, pas pour un usage courant. Avant d'acheter, voici quelques points à garder en tête.",
      fitTitle: "Authentique vs. réplique : la coupe n'est pas la même",
      fitText: "La version « authentique » (celle que portent les joueurs, parfois appelée « match » ou sous le nom de technologie propre à chaque marque) a une coupe ajustée au corps. La version « réplique » ou supporter a une coupe plus ample, plus confortable au quotidien. Si vous la préférez plus large, cherchez la réplique ; si vous voulez la coupe match réelle, cherchez l'authentique — dans les deux cas, cela ne correspond pas toujours à votre taille habituelle de t-shirt.",
      measureTitle: "La façon la plus sûre de choisir : comparer, ne pas deviner",
      measureText: "Plutôt que de vous fier uniquement à votre taille habituelle, mesurez un maillot que vous possédez déjà et qui vous va bien (largeur de poitrine d'aisselle à aisselle, et longueur épaule-hanche) et comparez ces mesures au guide des tailles que chaque boutique publie sur sa propre fiche produit.",
      brandsTitle: "Chaque marque taille différemment",
      brandsText: "Nike, Adidas, Puma et les autres marques n'utilisent pas exactement le même système de tailles entre elles — un M d'une marque n'est pas forcément identique au M d'une autre. Vérifiez toujours le guide des tailles spécifique à la boutique et à la marque avant de confirmer votre achat.",
      kidsTitle: "Tailles enfant",
      kidsText: "Les vêtements enfant sont généralement taillés par âge ou par taille en cm (par exemple 8 ans, 128 cm) plutôt qu'en S/M/L, et ces conversions varient aussi selon la marque — même règle : comparez avec un vêtement que l'enfant possède déjà avant de choisir.",
      note: "Chaque fiche produit filtre les tailles réellement disponibles par boutique — mais la coupe finale dépend de la boutique et de la marque, pas de Football Cult. En cas de doute, le guide des tailles de la boutique elle-même reste toujours la source la plus fiable.",
    },
    authenticity: {
      title: "Comment Vérifier l'Authenticité",
      intro: "Football Cult ne vend pas directement : nous vous redirigeons vers la vraie boutique pour finaliser votre achat là-bas. L'authenticité de ce que vous achetez dépend donc de la boutique, pas de nous — mais nous pouvons vous aider à repérer les vrais signaux avant de décider.",
      termsTitle: "« Authentique » et « réplique » ne sont pas la même chose",
      termsText: "« Authentique » (ou « match ») est la version avec la technologie et la coupe que portent réellement les joueurs sur le terrain, sous licence officielle du club ou de la fédération. « Réplique » est la version supporter — également sous licence officielle dans la grande majorité des cas, mais coupée et fabriquée pour un usage quotidien, pas pour jouer. Aucune des deux n'est une contrefaçon — ce sont deux produits officiels différents, à des prix différents.",
      redFlagsTitle: "Signes que quelque chose n'est pas ce qu'il prétend être",
      redFlagsText: "Un prix nettement inférieur à toutes les autres offres pour le même produit, des photos génériques qui ne correspondent pas au vrai blason/sponsor, l'absence de guide des tailles propre, ou un nom de domaine de boutique que vous ne reconnaissez pas et qu'on ne trouve nulle part ailleurs — ce sont les signes les plus courants d'un vendeur peu fiable. Achetez toujours via le lien qui vous mène directement à la boutique, et ne partagez jamais vos données de paiement ailleurs.",
      ourBadgeTitle: "Comment on le signale sur le site",
      ourBadgeText: "Quand on identifie qu'une offre précise provient d'une boutique qui vend exclusivement des répliques non officielles, on marque cette offre avec l'étiquette « Réplique (non officielle) » directement dessus — comme ça vous le savez avant de cliquer, pas après.",
      note: "Si ce que vous recevez ne correspond pas à ce que vous avez vu sur Football Cult, la réclamation se fait directement auprès de la boutique où vous avez acheté — nous ne traitons ni les paiements ni les livraisons. Vous pouvez utiliser le bouton « Signaler le produit » sur n'importe quelle fiche pour nous prévenir qu'un élément ne correspond pas, afin qu'on puisse vérifier.",
    },
    brazil: {
      title: "Football brésilien",
      intro: "Sur Football Cult, nous comparons les prix des maillots de la sélection brésilienne et de quatorze clubs du pays, dont cinq boutiques officielles de club intégrées directement à notre catalogue.",
      storesTitle: "Boutiques officielles intégrées",
      storesText: "Nous avons intégré cinq boutiques officielles de clubs brésiliens via Rakuten Advertising : Santos Store, Inter Store (Internacional), Cruzeiro Store, Shop Timão (Corinthians) et Loja PST (Sport Recife). Une offre venant de ces boutiques est un achat direct auprès de la boutique officielle du club, pas d'un revendeur.",
      clubsTitle: "Ce que nous couvrons",
      clubsText: "Au-delà de la sélection (Brésil), nous comparons les maillots de Flamengo, Palmeiras, Santos, Corinthians, Grêmio, São Paulo, Cruzeiro, Atlético Mineiro, Internacional, Vasco da Gama, Fluminense, Sport Recife, Botafogo et Bahia, aussi bien dans les boutiques officielles que dans d'autres boutiques en ligne qui vendent aussi des produits sous licence.",
      heritageTitle: "Des maillots chargés d'histoire",
      heritageText: "Certains maillots de la sélection brésilienne du catalogue portent le label « La Chronique du Maillot », avec le contexte réel du match dans lequel ils ont été portés et une source citée — comme le maillot de la finale de la Coupe du Monde 1994 aux États-Unis.",
      note: "Football Cult ne vend pas directement : nous vous redirigeons vers la boutique pour finaliser votre achat là-bas. Pour les cinq boutiques officielles de club, cela signifie acheter directement auprès de Santos, Internacional, Cruzeiro, Corinthians ou Sport Recife — pas auprès d'un revendeur non officiel.",
    },
    argentina: {
      title: "Football argentin",
      intro: "Sur Football Cult, nous comparons les prix des maillots de la sélection argentine, de l'archive rétro au maillot domicile actuel, sur {n} produits différents du catalogue.",
      comparisonTitle: "Là où la comparaison de prix est réelle",
      comparisonText: "Le maillot domicile 2026 est l'article le plus comparé du catalogue argentin : le même maillot apparaît dans {a} boutiques différentes, et le maillot extérieur dans {b}. Au-delà des maillots principaux, le catalogue couvre aussi les tailles enfant, gardien, entraînement et avant-match.",
      retroTitle: "Une archive rétro remontant à 1982",
      retroText: "Nous avons ajouté des maillots rétro de l'Argentine de 1982 à aujourd'hui, y compris les deux éditions (domicile et extérieur) portées lors du sacre au Qatar 2022.",
      heritageTitle: "Des maillots chargés d'histoire",
      heritageText: "Le maillot domicile du Qatar 2022 du catalogue porte le label « La Chronique du Maillot », avec le contexte réel du match dans lequel il a été porté — la finale du 18 décembre 2022 face à la France, décidée aux tirs au but.",
      note: "Football Cult ne vend pas directement : nous vous redirigeons vers la boutique pour finaliser votre achat là-bas. Au-delà des boutiques européennes, nous comparons des boutiques qui vendent en Argentine et en pesos : Newsport, Open Sports, Sporting, Sportotal, Dexter, Stock Center, Nike, Boca Shop et Tienda River. La boutique officielle argentine de Puma (ar.puma.com) est aussi intégrée au catalogue pour les maillots de l'Independiente, le club dont Puma équipe les joueurs.",
    },
    france: {
      title: "Football français",
      intro: "Sur Football Cult, nous comparons les prix des maillots de l'équipe de France, avec {n} produits au catalogue, de l'archive rétro au maillot domicile actuel.",
      comparisonTitle: "Là où la comparaison de prix est réelle",
      comparisonText: "Le maillot domicile 2026 est l'article le plus comparé du catalogue français : le même maillot apparaît dans {a} boutiques différentes, et le maillot extérieur dans {b}. Le catalogue couvre aussi gardien, entraînement, avant-match et tailles enfant.",
      retroTitle: "Une archive rétro remontant à 1950",
      retroText: "Nous avons ajouté des maillots rétro de la France de 1950 à aujourd'hui, avec des pièces de ses deux titres mondiaux.",
      heritageTitle: "Des maillots chargés d'histoire",
      heritageText: "Le catalogue compte deux maillots portant le label « La Chronique du Maillot » issus des deux Coupes du Monde remportées par la France : celui de 1998 (3-0 face au Brésil, doublé de Zidane) et celui de 2018 (4-2 face à la Croatie, avec Mbappé devenu le deuxième adolescent, après Pelé, à marquer en finale).",
      note: "Football Cult ne vend pas directement : nous vous redirigeons vers la boutique pour finaliser votre achat là-bas.",
    },
    italy: {
      title: "Football italien",
      intro: "Sur Football Cult, nous comparons les prix des maillots de l'équipe d'Italie, avec {n} produits au catalogue, de l'archive rétro au maillot domicile actuel.",
      comparisonTitle: "Là où la comparaison de prix est réelle",
      comparisonText: "Les maillots domicile et extérieur 2026 sont les articles les plus comparés du catalogue italien : chacun apparaît dans {a} boutiques différentes. Le catalogue couvre aussi gardien, entraînement, plusieurs versions avant-match et tailles enfant.",
      retroTitle: "Une archive rétro remontant à 1970",
      retroText: "Nous avons ajouté des maillots rétro de l'Italie de 1970 à aujourd'hui, avec des pièces de ses finales de Coupe du Monde 1994 et 2006.",
      heritageTitle: "Des maillots chargés d'histoire",
      heritageText: "Le catalogue compte deux maillots portant le label « La Chronique du Maillot » issus de deux finales de Coupe du Monde de l'Italie : celui de 1994 (0-0 face au Brésil, resté dans les mémoires pour le penalty manqué de Roberto Baggio) et celui de 2006 (1-1 face à la France, décidé aux tirs au but après l'expulsion de Zidane pour son coup de tête sur Materazzi).",
      note: "Football Cult ne vend pas directement : nous vous redirigeons vers la boutique pour finaliser votre achat là-bas.",
    },
    retroGuideLink: "Qu'est-ce qui compte comme rétro ? Lire le guide",
    priceDrop: {
      eyebrow: "Suivi des prix",
      title: "Baisses dans toutes les boutiques, eBay compris",
      badge: "-{n}%",
      filterLabel: "Baisses de prix",
      channelCta: "Les baisses de prix du jour, sur votre téléphone",
      channelLink: "Suivre le canal",
    },
    heritage: {
      eyebrow: "Depuis les archives",
      title: "La Chronique du Maillot",
      sourceLabel: "Source",
    },
    contact: {
      title: "Contact",
      p1: "Vous avez trouvé un prix obsolète, une boutique à ajouter, ou vous avez une question ? Contactez-nous.",
      emailLabel: "Email",
      nameLabel: "Nom",
      namePlaceholder: "Votre nom",
      messageLabel: "Message",
      messagePlaceholder: "Dites-nous ce que vous avez trouvé ou ce dont vous avez besoin...",
      submit: "Envoyer le message",
      submitting: "Envoi en cours...",
      success: "C'est fait ! Nous avons reçu votre message, nous vous répondrons bientôt.",
      error: "Impossible d'envoyer le message. Réessayez dans un instant.",
      orEmail: "Ou écrivez-nous directement à :",
    },
    privacy: {
      title: "Politique de confidentialité",
      updated: "Dernière mise à jour : [à compléter avant publication].",
      intro:
        'Football Cult (« nous ») exploite ce site web. Cette page explique quelles informations nous collectons et comment nous les utilisons.',
      collectTitle: "Informations que nous collectons",
      collectText:
        "Nous pouvons collecter des données d'utilisation basiques (pages visitées, recherches effectuées) via des cookies ou des outils d'analyse, ainsi que votre adresse email si vous nous contactez ou vous inscrivez aux alertes de prix.",
      affiliateTitle: "Liens d'affiliation",
      affiliateText:
        "Ce site participe à des programmes d'affiliation (comme Awin, CJ Affiliate ou Rakuten Advertising). Cela signifie que certains liens vers des boutiques tierces sont des liens d'affiliation : si vous achetez via ceux-ci, la boutique peut nous communiquer des informations sur la transaction (pas vos données personnelles) afin de calculer la commission correspondante.",
      thirdPartyTitle: "Tiers",
      thirdPartyText:
        "Nous ne vendons pas vos informations personnelles à des tiers. Les boutiques vers lesquelles nous vous redirigeons ont leurs propres politiques de confidentialité, que nous vous recommandons de consulter avant d'acheter.",
      contactTitle: "Contact",
      contactText: "Pour toute question concernant cette politique, écrivez-nous à",
    },
    terms: {
      title: "Conditions générales",
      updated: "Dernière mise à jour : [à compléter avant publication].",
      whatTitle: "Qu'est-ce que Football Cult",
      whatText:
        "Football Cult est un service de comparaison de prix. Nous ne vendons pas de produits, ne traitons pas les paiements, et ne sommes pas partie au contrat d'achat entre l'utilisateur et la boutique sélectionnée.",
      accuracyTitle: "Exactitude des prix",
      accuracyText:
        "Nous faisons de notre mieux pour maintenir les prix à jour, mais nous ne garantissons pas qu'ils reflètent le prix final au moment du paiement (ils peuvent varier selon le stock, la taille, les frais de livraison ou des changements côté boutique). Le prix final valable est toujours celui affiché par la boutique au moment du paiement.",
      ordersTitle: "Commandes, livraison et retours",
      ordersText:
        "Toute question concernant votre commande, la livraison, un retour ou une garantie doit être adressée à la boutique où vous avez acheté, puisque c'est elle qui traite la vente.",
      affiliateTitle: "Liens d'affiliation",
      affiliateText:
        "Football Cult participe à des programmes d'affiliation et peut percevoir une commission sur les achats effectués via nos liens, sans coût supplémentaire pour l'utilisateur.",
    },
    notFound: {
      title: "Hors-jeu",
      text: "Nous n'avons pas trouvé cette page. Le lien est peut-être cassé ou le maillot n'est peut-être plus au catalogue.",
      cta: "Retour au catalogue",
    },
    recentlyViewed: {
      title: "Vus récemment",
      empty: "Vous n'avez encore consulté aucun maillot.",
    },
    share: {
      button: "Partager",
      copied: "Lien copié !",
    },
    reportProduct: {
      button: "Signaler le produit",
      modalTitle: "Signaler ce produit",
      modalIntro: "Dites-nous ce qui ne va pas pour que nous puissions vérifier.",
      reasonLabel: "Motif",
      reasonWrongPhoto: "La photo ne correspond pas",
      reasonWrongPrice: "Le prix est incorrect",
      reasonWrongName: "Le nom ou l'équipe est incorrect",
      reasonBrokenLink: "Le lien vers la boutique est cassé",
      reasonOther: "Autre",
      detailsLabel: "Précisez (facultatif)",
      detailsPlaceholder: "Décrivez le problème...",
      submit: "Envoyer le signalement",
      submitting: "Envoi en cours...",
      success: "Merci ! Nous avons bien reçu votre signalement.",
      error: "Impossible d'envoyer le signalement. Réessayez.",
      cancel: "Annuler",
    },
    compare: {
      add: "Comparer",
      remove: "Retirer de la comparaison",
      barTitle: "Comparaison",
      viewComparison: "Voir la comparaison",
      clearAll: "Effacer",
      maxReached: "Vous pouvez comparer jusqu'à 3 produits",
      pageTitle: "Comparer les produits",
      empty: "Vous n'avez encore ajouté aucun produit à comparer.",
      store: "Boutique",
      price: "Prix",
      shippingCost: "Livraison",
      taxes: "Taxes",
      taxesIncluded: "Incluses",
      freeShipping: "Gratuite",
      shippingToCheck: "calculée sur le site",
      total: "Total",
      sellersLabel: "Vendeurs",
      noSellers: "Aucune offre disponible",
      sizes: "Tailles",
      viewProduct: "Voir le produit",
    },
    botas: {
      navLabel: "Chaussures",
      exploreSections: "Explorer par section",
      pageTitle: "Chaussures de football",
      pageSubtitle: "{n} modèles réels des boutiques approuvées.",
      badge: "Chaussures",
      from: "À partir de",
      bestPrice: "Meilleur prix",
      shippingIncluded: "livraison incluse.",
      sizesEU: "Tailles EU",
      freeShipping: "livraison gratuite",
      shippingCost: "livraison",
      viewOffer: "Voir l'offre",
      differentPhotosNote: "Chaque boutique a sa propre photo réelle du produit -- appuyez sur une pour l'agrandir.",
      shippingCalculatedAtStore: "livraison calculée sur le site",
      sectionAll: "Tout",
      sectionJerseys: "Maillots",
      sectionBoots: "Chaussures",
      tiers: { "1+": "Tier 1+ (Super Élite)", "1": "Tier 1 (Élite)", "2": "Tier 2 (Semi-pro)", "3": "Tier 3 (Amateur)", "4": "Tier 4 (Débutant)" },
      grounds: { FG: { label: "FG · Terrain sec", description: "Firm Ground (Terrain Ferme) : pelouse naturelle sèche ou légèrement humide et compacte." }, AG: { label: "AG · Synthétique", description: "Artificial Grass (Gazon Synthétique) : gazon synthétique moderne (3G/4G)." }, SG: { label: "SG · Terrain gras", description: "Soft Ground (Terrain Souple) : pelouse naturelle très humide, boueuse ou détrempée." }, TF: { label: "TF · Turf/Moquette", description: "Turf / Moquette : moquette synthétique, béton lisse ou terrains en terre battue dure." }, MG: { label: "MG · Multi-terrain", description: "Multi-Ground (Terrain Multiple) : hybride pelouse naturelle dure et gazon artificiel." }, IC: { label: "IC · Futsal", description: "Indoor Court (Futsal) : salle couverte en parquet ou sol synthétique lisse ; semelle plate en caoutchouc." } },
      ageAdult: "Adulte",
    },
    guantes: {
      navLabel: "Gants",
      pageTitle: "Gants de gardien",
      pageSubtitle: "{n} modèles réels des boutiques approuvées.",
      badge: "Gants",
      sizeLabel: "Taille",
    },
    pelotas: {
      navLabel: "Ballons",
      pageTitle: "Ballons de football",
      pageSubtitle: "{n} modèles réels des boutiques approuvées.",
      badge: "Ballons",
      sizeLabel: "Taille",
    },
    tickets: {
      navLabel: "Billets",
      pageTitle: "Billets de football",
      pageH1: "Comparateur de billets de foot",
      pageSubtitle: "{n} matchs réels avec billets disponibles.",
      clubLabel: "Club",
      leagueLabel: "Ligue",
      venueLabel: "Stade",
      cityLabel: "Ville",
      dateLabel: "Date",
      dateFromLabel: "Du",
      dateToLabel: "Au",
      soonestFirst: "Date : les plus proches d'abord",
      latestFirst: "Date : les plus lointaines d'abord",
      singleSourceList: "Pour l'instant, les prix viennent de Football TicketNet ; il n'y a pas encore d'autre boutique à comparer.",
      partialSourceList: "{n} matchs ont le prix de deux boutiques à comparer ; les autres viennent uniquement de Football TicketNet.",
      singleSourceDetail: "Prix de {store} ; il n'y a pas encore d'autre boutique à comparer.",
      sameShopNote: "Les versions UK et US sont la même boutique : le même prix dans une autre devise, pas une comparaison.",
    },
    ropa: {
      navLabel: "Vêtements",
      pageTitle: "Vêtements et accessoires de football",
      pageSubtitle: "{n} articles réels de boutiques approuvées.",
      typeLabel: "Type",
      types: { shorts: "Shorts", jacket: "Vestes", pants: "Pantalons", socks: "Chaussettes", sweatshirt: "Sweats", polo: "Polos", set: "Ensembles", tshirt: "T-shirts", shinguards: "Protège-tibias", bag: "Sacs", armband: "Brassards de capitaine", baselayer: "Sous-vêtements techniques" },
    },
    entrenamiento: {
      navLabel: "Entraînement",
      pageTitle: "Matériel d'entraînement",
      pageSubtitle: "{n} articles réels de boutiques approuvées.",
      typeLabel: "Type",
      types: { conos: "Cônes", petos: "Chasubles", redes: "Filets", elasticos: "Bandes de résistance", material: "Matériel divers", tactica: "Tableaux tactiques", silbatos: "Sifflets", aros: "Cerceaux", vallas: "Haies", escaleras: "Échelles de rythme", marcadores: "Marquage au sol", porterias: "Accessoires de but", infladores: "Pompes" },
    },
  },
  it: {
    brand: "Football Cult",
    brandTagline: "Comparatore di maglie, scarpe e attrezzatura.",
    nav: {
      search: "Cerca",
      categories: "Categorie",
      catalog: "Catalogo",
      about: "Chi siamo",
      contact: "Contatti",
      login: "Accedi",
      favorites: "Preferiti",
      shipTo: "Spedire a",
    },
    countryPanel: {
      title: "Da dove compri?",
      note: "Filtriamo i negozi che spediscono nel tuo paese e mostriamo i prezzi nella tua valuta (conversione approssimativa).",
      notAvailable: "Nessun negozio spedisce ancora questo prodotto in questo paese.",
      searchPlaceholder: "Cerca un paese...",
      noMatches: "Non abbiamo trovato questo paese.",
    },
    favoritesPanel: {
      empty: "Non hai ancora salvato nulla. Tocca il cuore su una scheda per salvarla qui.",
      title: "I tuoi preferiti",
      viewAll: "Vedi tutti i preferiti",
    },
    favoritesPage: {
      title: "I tuoi preferiti",
      empty: "Non hai ancora salvato nulla.",
      browse: "Esplora il catalogo",
      priceAlertNote: "Ti avviseremo via email se una maglia preferita scende di prezzo.",
    },
    loginPanel: {
      title: "Il tuo account",
      text: "Accedi per salvare i tuoi preferiti e accedervi da qualsiasi dispositivo.",
      googleCta: "Continua con Google",
      or: "oppure",
      emailPlaceholder: "La tua email",
      emailCta: "Invia link di accesso",
      emailSending: "Invio in corso...",
      emailSent: "Ti abbiamo inviato un link di accesso. Controlla la tua email.",
      emailError: "Non siamo riusciti a inviare il link. Riprova.",
      signedInAs: "Accesso effettuato come",
      signOut: "Esci",
      favoritesGateTitle: "Accedi per salvare i preferiti",
      favoritesGateText: "Per aggiungere prodotti ai preferiti e vederli su qualsiasi dispositivo, devi prima accedere.",
    },
    categoriesMenu: {
      national: "Nazionali",
      nationalDesc: "Maglie delle nazionali",
      clubs: "Club",
      clubsDesc: "Maglie di club e campionati",
      retro: "Retrò",
      retroDesc: "Edizioni classiche e vintage",
      soon: "Prossimamente",
    },
    hero: {
      eyebrow: "L'eredità del calcio, tutta in un posto solo",
      title: "Il catalogo del collezionista",
      subtitle:
        "Confrontiamo i prezzi delle maglie di nazionali, club e campionati di tutto il mondo. Acquisti direttamente dove vuoi.",
      cta: "Acquista ora",
      h1: "Confronto prezzi calcio:",
      h1Accent: "maglie, scarpe e materiale",
      h1Sub: "Confrontiamo {n} prodotti in {s} negozi e mostriamo il prezzo finale in ognuno.",
      cats: ["Scarpe", "Club", "Nazionali", "Guanti", "Palloni", "Abbigliamento"],
      h1Free: "Gratis, senza registrazione",
      trustShipping: "Prezzo con spedizione nel tuo paese",
      searchPlaceholder: "Maglia, club o epoca…",
      searchCta: "Cerca",
      searchTry: "I più cercati",
    },
    heroSlides: [
      {
        eyebrow: "Nazionali",
        title: "La maglia della tua nazionale",
        subtitle:
          "Argentina, Brasile, Spagna e le nazionali di tutto il mondo, confrontate in un unico posto.",
        cta: "Vedi le nazionali",
      },
      {
        eyebrow: "I grandi club",
        title: "I colori che sceglievi da bambino",
        subtitle: "Real Madrid, Boca, Manchester United e centinaia di altri club, al miglior prezzo reale.",
        cta: "Vedi i club",
      },
      {
        eyebrow: "La collezione retrò",
        title: "Reliquie di un'altra epoca",
        subtitle: "Maglie del 2006 e precedenti: originali d'epoca usate e riedizioni ufficiali.",
        cta: "Vedi il retrò",
      },
      {
        eyebrow: "Taglie e vestibilità donna",
        title: "Fatta su misura",
        subtitle: "Maglie ufficiali con vestibilità donna, da negozi che hanno davvero disponibilità.",
        cta: "Vedi la collezione donna",
      },
      {
        eyebrow: "La prossima generazione di tifosi",
        title: "Future leggende",
        subtitle: "Le maglie bambino dei loro idoli, nelle taglie di cui hai bisogno.",
        cta: "Vedi la collezione bambino",
      },
      {
        eyebrow: "Scarpe da calcio",
        title: "Gli scarpini che ti portano in campo",
        subtitle: "Nike, adidas e Puma confrontati tra negozi reali -- stesso modello, prezzo diverso.",
        cta: "Vedi le scarpe",
      },
      {
        eyebrow: "Guanti da portiere",
        title: "Per chi difende",
        subtitle: "Uhlsport, Reusch e adidas confrontati tra negozi reali, con prezzo per taglia.",
        cta: "Vedi i guanti",
      },
      {
        eyebrow: "Palloni da calcio",
        title: "Quello che comanda in campo",
        subtitle: "Palloni ufficiali e da allenamento, confrontati tra negozi reali.",
        cta: "Vedi i palloni",
      },
      {
        eyebrow: "Biglietti di calcio",
        title: "Vivi la partita dal vivo",
        subtitle: "Premier League, LaLiga, Champions League e altro, con link diretto al negozio.",
        cta: "Vedi i biglietti",
      },
      {
        eyebrow: "Abbigliamento da calcio",
        title: "Per vestire la passione",
        subtitle: "Shorts, giacche, pantaloni e calzettoni confrontati tra negozi reali.",
        cta: "Vedi abbigliamento",
      },
      {
        eyebrow: "Allenamento",
        title: "Tutto per l'allenamento",
        subtitle:
          "Casacche, coni, ostacoli, scale di agilità e materiale da allenamento reale, confrontati tra negozi.",
        cta: "Vedi materiale",
      },
    ],
    featured: {
      eyebrow: "Perle del catalogo",
      title: "Maglie in evidenza",
    },
    sections: {
      vintage: "Vintage",
    },
    steps: {
      title1: "Cerca",
      text1: "Digita la tua squadra, nazionale o campionato.",
      title2: "Confrontiamo",
      text2: "Verifichiamo i prezzi tra i negozi all'istante.",
      title3: "Acquisti",
      text3: "Ti portiamo direttamente alla migliore offerta disponibile.",
    },
    search: {
      label: "Cerca la tua nazionale, club o campionato",
      placeholder: "Cerca una maglia, un numero, un'epoca... (Es: Riquelme 2001, Italia 2006, Real Madrid)",
      placeholderBoots: "Cerca uno scarpino, un marchio, un modello... (Es: Predator, Puma Future, Mercurial)",
      placeholderTickets: "Cerca una partita, una squadra, uno stadio... (Es: Juventus, Bundesliga, Anfield)",
      placeholderGear: "Cerca un prodotto, un marchio, un club... (Es: Adidas, Real Madrid, Puma)",
      noResults: 'Non abbiamo ancora trovato nulla per "{query}". Aggiungiamo nuovi negozi ogni settimana.',
      allCategories: "Tutte",
      categoryNational: "Nazionali",
      categoryClubs: "Club",
      typeLabel: "Tipo",
      seasonLabel: "Stagione",
      ageGroupLabel: "Età",
      ageGroupMen: "Uomo",
      ageGroupWomen: "Donna",
      ageGroupKids: "Bambino",
      quickSelectLabel: "Scelte rapide",
      clearAria: "Cancella ricerca",
      resultsCount: "{n} maglia trovata|{n} maglie trovate",
      resultsCountBoots: "{n} scarpino trovato|{n} scarpini trovati",
      resultsCountAll: "{n} articolo trovato|{n} articoli trovati",
      sortLabel: "Ordina per",
      sortRelevance: "Rilevanza",
      sortPriceAsc: "Prezzo: dal più basso",
      sortPriceDesc: "Prezzo: dal più alto",
      sortNewest: "Più recenti",
      sortOldest: "Più vecchie",
      filtersButton: "Filtri",
      showResults: "Mostra risultati",
      brandLabel: "Marca",
      loadMore: "Mostra altro",
      sizeLabel: "Taglia",
      bootSizeLabel: "Taglia (EU)",
      bootTierLabel: "Livello / Gamma",
      bootGroundTypeLabel: "Tipo di Tacchetti",
      colorLabel: "Colore",
      colorBlack: "Nero",
      colorWhite: "Bianco",
      colorGray: "Grigio",
      colorRed: "Rosso",
      colorOrange: "Arancione",
      colorYellow: "Giallo",
      colorGreen: "Verde",
      colorTeal: "Verde acqua",
      colorBlue: "Azzurro",
      colorNavy: "Blu navy",
      colorPurple: "Viola",
      colorPink: "Rosa",
      priceRangeLabel: "Fascia di prezzo",
      clearFilters: "Cancella filtri",
    },
    product: {
      bestPrice: "Miglior prezzo",
      in: "su",
      outOfStockLabel: "Nessuna disponibilità",
      buy: "Acquista",
      soldOut: "Esaurito",
      viewStores: "Altri negozi ({n})",
      hideStores: "Nascondi negozi",
      onlyIn: "Solo su {store}",
      comparingStores: "Confronto tra {n} negozi",
      sizesRange: "Taglie {range}",
      cardCompare: "Confronta {n} negozi",
      cardSaving: "fino a -{pct}%",
      shippingIncluded: "spedizione incl.",
      shippingNotIncluded: "spedizione non incl.",
    },
    detail: {
      backToCatalog: "Torna al catalogo",
      chooseSize: "Scegli la tua taglia",
      allSizes: "Tutti i negozi",
      notAvailableInSize: "Non disponibile in taglia {size}",
      notAvailableInCountry: "Spedizione non disponibile verso {country}",
      allSoldOut: "Tutte le offerte per questa maglia sono esaurite per ora.",
      soldOutTitle: "Esaurita in questo momento",
      soldOutAlternatives: "Alternative della stessa squadra disponibili:",
      storesCompared: "{n} negozi confrontati",
      storesComparedOne: "1 negozio con questa taglia",
      priceHistoryLabel: "Andamento del prezzo (ultimi {n} giorni)",
      basePrice: "Prezzo",
      shipping: "Spedizione",
      total: "Totale",
      viewInStore: "Vedi nel negozio",
      photoPlaceholder: "Foto del prodotto in arrivo",
      currencyNote: "Prezzo reale di ogni negozio nella sua valuta originale. Il negozio potrebbe mostrarti un'altra valuta in base alla tua posizione, ma addebita questo stesso prezzo.",
      replicaBadge: "Replica (non ufficiale)",
      marketplaceBadge: "Marketplace",
      marketplaceHint: "Venduto da un venditore indipendente su un marketplace: prezzo e condizioni li decide ogni venditore. Controlla i suoi feedback prima di comprare.",
      trustLine: "Confrontiamo negozi ufficiali e autorizzati, e anche marketplace. Segnaliamo ogni replica e ogni venditore di marketplace prima che tu clicchi.",
      trustLink: "Come riconoscere una maglia originale",
      manufacturerCode: "Codice produttore",
      bestPriceBadge: "Miglior prezzo",
      bestOfficialBadge: "Miglior ufficiale",
      retroBadge: "Retrò / Collezione",
      from: "Da",
      viewFullComparison: "Vedi il confronto completo",
      sameTeamEyebrow: "Altro di questa squadra",
      sameTeamTitle: "Altro di questa squadra",
      sameSizeEyebrow: "Nella tua taglia",
      sameSizeTitle: "Altre offerte nella tua taglia",
      realShippingTo: "Spedizione reale verso {country}",
      importCharges: "Oneri doganali",
      checkingRealShipping: "Calcolo della spedizione reale verso il tuo paese…",
      includedInTotal: "incluso nel totale",
      authenticityGuideLink: "Come capire se è originale?",
      pricesUpdatedOn: "Prezzi aggiornati il {date}",
      priceAlertCtaOff: "🔔 Avvisami se il prezzo scende",
      priceAlertCtaOn: "✓ Ti avviseremo via email",
      priceAlertPrompt: "Lasciaci la tua email e ti avvisiamo se scende",
      priceAlertPlaceholder: "tua@mail.com",
      priceAlertSubmit: "Avvisami",
      priceAlertDone: "Fatto. Ti scriviamo se il prezzo scende.",
      priceAlertConfirm: "Quasi fatto: ti abbiamo inviato un'email. Clicca sul link per attivare l'avviso.",
      priceAlertError: "Non è stato possibile salvare. Riprova.",
      savings: "Risparmi {amount} ({pct}%) rispetto al negozio più caro",
      savingsVsMedian: "Risparmi {amount} ({pct}%) rispetto al prezzo mediano di {n} negozi",
      goToStore: "Vai a {store}",
      priceMinLine: "Minimo registrato in {days} giorni: {price}",
      priceBelowMedian: "Oggi è il {pct}% sotto il suo prezzo mediano",
      priceAboveMedian: "Oggi è il {pct}% sopra il suo prezzo mediano",
      priceStable: "Nessuna variazione di prezzo da {days} giorni",
      versionPlayer: "Versione giocatore",
      versionFan: "Versione tifoso",
    },
    footer: {
      priceStudy: "Studio sui prezzi",
      catalogIndex: "Indice del catalogo",
      about: "Chi siamo",
      contact: "Contatti",
      privacy: "Privacy",
      terms: "Termini",
      sizeGuide: "Guida alle taglie",
      authenticity: "Autenticità",
      brazil: "Calcio brasiliano",
      argentina: "Calcio argentino",
      france: "Calcio francese",
      italy: "Calcio italiano",
      disclaimer:
        "Football Cult è un sito di comparazione prezzi. Non vendiamo prodotti direttamente: ti reindirizziamo verso negozi di terze parti per completare l'acquisto. Alcuni link sono link di affiliazione, il che significa che potremmo guadagnare una commissione senza costi aggiuntivi per te.",
    },
    about: {
      title: "Chi siamo",
      p1: "Siamo una piccola squadra di appassionati di calcio. Stanchi di aprire venti schede ogni volta che cercavamo una maglia o delle scarpe al prezzo migliore, abbiamo creato il comparatore che avremmo voluto avere.",
      p2: "Football Cult è un comparatore di prezzi indipendente. Non vendiamo nulla: niente magazzino, niente pagamenti, né spedizioni né resi. Quando scegli un'offerta ti portiamo al negozio e l'acquisto avviene lì, alle sue condizioni.",
      p3: "Ci finanziamo con link di affiliazione: se acquisti dopo aver cliccato su uno di essi, il negozio può riconoscerci una piccola commissione, senza alcun costo aggiuntivo per te. Nessun negozio paga per comparire o per essere primo.",
      howTitle: "Come scegliamo le offerte",
      how: [
        "Raggruppiamo solo offerte dello stesso prodotto: stessa squadra, stagione e divisa per le maglie; stesso codice produttore o EAN per scarpe e attrezzatura. Versione giocatore e versione tifoso restano separate.",
        "Ordiniamo per prezzo finale: prezzo più spedizione verso il paese scelto nel selettore. La commissione non cambia mai l'ordine.",
        "Aggiorniamo i prezzi ogni notte dai cataloghi dei negozi, e la spedizione eBay viene verificata in tempo reale.",
        "Segnaliamo le repliche non ufficiali e i venditori dei marketplace prima che tu clicchi.",
      ],
      p4: "Se vedi un prezzo sbagliato, una foto che non corrisponde o un negozio che dovremmo aggiungere, scrivici dalla pagina Contatti o con il pulsante di segnalazione di ogni scheda.",
      legalNote: "I dati del titolare del sito richiesti dalla legge sono nelle",
      legalLink: "Note legali",
      moneyLink: "Come guadagniamo",
    },
    sizeGuide: {
      title: "Guida alle Taglie",
      intro: "Le maglie da calcio non vestono come i normali capi di abbigliamento: la maggior parte ha un taglio sportivo, pensato per giocare, non per l'uso quotidiano. Prima di acquistare, vale la pena tenere a mente questi punti.",
      fitTitle: "Autentica vs. replica: il taglio non è lo stesso",
      fitText: "La versione 'autentica' (quella indossata dai giocatori, a volte chiamata 'match' o con il nome tecnologico proprio di ogni marca) ha un taglio aderente al corpo. La versione 'replica' o da tifoso ha un taglio più ampio, più comodo per l'uso quotidiano. Se la preferisci più larga, cerca la replica; se vuoi la vestibilità match reale, cerca l'autentica — in entrambi i casi non sempre corrisponde alla tua taglia abituale di maglietta.",
      measureTitle: "Il modo più sicuro per scegliere: confrontare, non indovinare",
      measureText: "Invece di affidarti solo alla tua taglia abituale, misura una maglia che possiedi già e che ti sta bene (larghezza del petto da ascella ad ascella, e lunghezza da spalla ad anca) e confronta queste misure con la tabella taglie che ogni negozio pubblica nella propria pagina prodotto.",
      brandsTitle: "Ogni marca ha una taglia diversa",
      brandsText: "Nike, Adidas, Puma e le altre marche non usano esattamente la stessa numerazione tra loro — una taglia M di una marca potrebbe non corrispondere alla M di un'altra. Controlla sempre la tabella taglie specifica del negozio e della marca prima di confermare l'acquisto.",
      kidsTitle: "Taglie bambino",
      kidsText: "L'abbigliamento per bambini è solitamente numerato per età o altezza (ad esempio 8 anni, 128 cm) invece che S/M/L, e anche queste conversioni variano da marca a marca — stessa regola: confronta con un capo che il bambino possiede già prima di scegliere.",
      note: "In ogni scheda prodotto filtriamo le taglie realmente disponibili per negozio — ma la vestibilità finale dipende dal negozio e dalla marca, non da Football Cult. In caso di dubbio, la tabella taglie del negozio stesso è sempre la fonte più affidabile.",
    },
    authenticity: {
      title: "Come Verificare l'Autenticità",
      intro: "Football Cult non vende direttamente: ti reindirizziamo al negozio reale per completare l'acquisto lì. Per questo l'autenticità di ciò che acquisti dipende dal negozio, non da noi — ma possiamo aiutarti a individuare segnali reali prima di decidere.",
      termsTitle: "'Autentica' e 'replica' non sono la stessa cosa",
      termsText: "'Autentica' (o 'match') è la versione con la tecnologia e il taglio che i giocatori indossano realmente in campo, su licenza ufficiale del club o della federazione. 'Replica' è la versione da tifoso — anch'essa su licenza ufficiale nella grande maggioranza dei casi, ma tagliata e realizzata per l'uso quotidiano, non per giocare. Nessuna delle due è una contraffazione — sono due prodotti ufficiali diversi, a prezzi diversi.",
      redFlagsTitle: "Segnali che qualcosa non è quello che dichiara di essere",
      redFlagsText: "Un prezzo molto più basso di tutte le altre offerte per lo stesso prodotto, foto generiche che non corrispondono allo stemma/sponsor reali, l'assenza di una tabella taglie propria, o un dominio del negozio che non riconosci e non trovi da nessun'altra parte — sono i segnali più comuni di un venditore poco affidabile. Acquista sempre tramite il link che ti porta direttamente al negozio, e non condividere mai i tuoi dati di pagamento altrove.",
      ourBadgeTitle: "Come lo segnaliamo sul sito",
      ourBadgeText: "Quando identifichiamo che un'offerta specifica proviene da un negozio che vende esclusivamente repliche non ufficiali, contrassegniamo quell'offerta con l'etichetta 'Replica (non ufficiale)' direttamente su di essa — così lo sai prima di cliccare, non dopo.",
      note: "Se ciò che ricevi non corrisponde a quanto visto su Football Cult, il reclamo va direttamente al negozio dove hai acquistato — noi non gestiamo pagamenti né spedizioni. Puoi usare il pulsante 'Segnala prodotto' su qualsiasi scheda per avvisarci che qualcosa non corrisponde, così possiamo verificare.",
    },
    brazil: {
      title: "Calcio brasiliano",
      intro: "Su Football Cult confrontiamo i prezzi delle maglie della nazionale brasiliana e di quattordici club del paese, tra cui cinque negozi ufficiali di club integrati direttamente nel nostro catalogo.",
      storesTitle: "Negozi ufficiali integrati",
      storesText: "Abbiamo integrato cinque negozi ufficiali di club brasiliani tramite Rakuten Advertising: Santos Store, Inter Store (Internacional), Cruzeiro Store, Shop Timão (Corinthians) e Loja PST (Sport Recife). Un'offerta da questi negozi è un acquisto diretto presso il negozio ufficiale del club, non da un rivenditore.",
      clubsTitle: "Cosa copriamo",
      clubsText: "Oltre alla nazionale (Brasile), confrontiamo le maglie di Flamengo, Palmeiras, Santos, Corinthians, Grêmio, São Paulo, Cruzeiro, Atlético Mineiro, Internacional, Vasco da Gama, Fluminense, Sport Recife, Botafogo e Bahia, sia dai negozi ufficiali sia da altri negozi online che vendono anche prodotti su licenza.",
      heritageTitle: "Maglie con una storia",
      heritageText: "Alcune maglie della nazionale brasiliana nel catalogo portano l'etichetta \"La Cronaca della Maglia\", con il contesto reale della partita in cui sono state indossate e una fonte citata — come la maglia della finale dei Mondiali del 1994 negli Stati Uniti.",
      note: "Football Cult non vende direttamente: ti reindirizziamo al negozio per completare l'acquisto lì. Per i cinque negozi ufficiali di club, questo significa comprare direttamente da Santos, Internacional, Cruzeiro, Corinthians o Sport Recife — non da un rivenditore non ufficiale.",
    },
    argentina: {
      title: "Calcio argentino",
      intro: "Su Football Cult confrontiamo i prezzi delle maglie della nazionale argentina, dall'archivio retro alla maglia attuale, su {n} prodotti diversi del catalogo.",
      comparisonTitle: "Dove il confronto di prezzo è reale",
      comparisonText: "La maglia titolare 2026 è l'articolo più confrontato del catalogo argentino: la stessa maglia compare in {a} negozi diversi, e quella da trasferta in {b}. Oltre alle maglie principali, il catalogo copre anche taglie bambino, portiere, allenamento e pre-partita.",
      retroTitle: "Un archivio retro fino al 1982",
      retroText: "Abbiamo aggiunto maglie retro dell'Argentina dal 1982 a oggi, incluse entrambe le edizioni (titolare e trasferta) indossate nella conquista del Qatar 2022.",
      heritageTitle: "Maglie con una storia",
      heritageText: "La maglia titolare del Qatar 2022 nel catalogo porta l'etichetta \"La Cronaca della Maglia\", con il contesto reale della partita in cui è stata indossata — la finale del 18 dicembre 2022 contro la Francia, decisa ai rigori.",
      note: "Football Cult non vende direttamente: ti reindirizziamo al negozio per completare l'acquisto lì. Oltre ai negozi europei, confrontiamo negozi che vendono in Argentina e in pesos: Newsport, Open Sports, Sporting, Sportotal, Dexter, Stock Center, Nike, Boca Shop e Tienda River. Anche il negozio ufficiale argentino di Puma (ar.puma.com) è integrato nel catalogo per le maglie dell'Independiente, il club di cui Puma è sponsor tecnico.",
    },
    france: {
      title: "Calcio francese",
      intro: "Su Football Cult confrontiamo i prezzi delle maglie della nazionale francese, con {n} prodotti nel catalogo, dall'archivio retro alla maglia attuale.",
      comparisonTitle: "Dove il confronto di prezzo è reale",
      comparisonText: "La maglia titolare 2026 è l'articolo più confrontato del catalogo francese: la stessa maglia compare in {a} negozi diversi, e quella da trasferta in {b}. Il catalogo copre anche portiere, allenamento, pre-partita e taglie bambino.",
      retroTitle: "Un archivio retro fino al 1950",
      retroText: "Abbiamo aggiunto maglie retro della Francia dal 1950 a oggi, incluse pezzi dei suoi due Mondiali vinti.",
      heritageTitle: "Maglie con una storia",
      heritageText: "Il catalogo ha due maglie con l'etichetta \"La Cronaca della Maglia\" dei due Mondiali vinti dalla Francia: quella del 1998 (3-0 sul Brasile, doppietta di Zidane) e quella del 2018 (4-2 sulla Croazia, con Mbappé diventato il secondo adolescente, dopo Pelé, a segnare in una finale).",
      note: "Football Cult non vende direttamente: ti reindirizziamo al negozio per completare l'acquisto lì.",
    },
    italy: {
      title: "Calcio italiano",
      intro: "Su Football Cult confrontiamo i prezzi delle maglie della nazionale italiana, con {n} prodotti nel catalogo, dall'archivio retro alla maglia attuale.",
      comparisonTitle: "Dove il confronto di prezzo è reale",
      comparisonText: "Le maglie titolare e da trasferta 2026 sono gli articoli più confrontati del catalogo italiano: ciascuna compare in {a} negozi diversi. Il catalogo copre anche portiere, allenamento, diverse versioni pre-partita e taglie bambino.",
      retroTitle: "Un archivio retro fino al 1970",
      retroText: "Abbiamo aggiunto maglie retro dell'Italia dal 1970 a oggi, incluse pezzi delle sue finali mondiali del 1994 e del 2006.",
      heritageTitle: "Maglie con una storia",
      heritageText: "Il catalogo ha due maglie con l'etichetta \"La Cronaca della Maglia\" di due finali mondiali dell'Italia: quella del 1994 (0-0 contro il Brasile, ricordata per il rigore sbagliato da Roberto Baggio) e quella del 2006 (1-1 contro la Francia, decisa ai rigori dopo l'espulsione di Zidane per la testata a Materazzi).",
      note: "Football Cult non vende direttamente: ti reindirizziamo al negozio per completare l'acquisto lì.",
    },
    retroGuideLink: "Che cosa conta come retrò? Leggi la guida",
    priceDrop: {
      eyebrow: "Monitoraggio prezzi",
      title: "Ribassi in tutti i negozi, eBay compreso",
      badge: "-{n}%",
      filterLabel: "Prezzi in calo",
      channelCta: "I cali di prezzo di oggi, sul telefono",
      channelLink: "Segui il canale",
    },
    heritage: {
      eyebrow: "Dall'archivio",
      title: "La Cronaca della Maglia",
      sourceLabel: "Fonte",
    },
    contact: {
      title: "Contatti",
      p1: "Hai trovato un prezzo non aggiornato, un negozio da aggiungere, o hai una domanda? Scrivici.",
      emailLabel: "Email",
      nameLabel: "Nome",
      namePlaceholder: "Il tuo nome",
      messageLabel: "Messaggio",
      messagePlaceholder: "Raccontaci cosa hai trovato o di cosa hai bisogno...",
      submit: "Invia messaggio",
      submitting: "Invio in corso...",
      success: "Fatto! Abbiamo ricevuto il tuo messaggio, ti risponderemo presto.",
      error: "Non siamo riusciti a inviarlo. Riprova tra poco.",
      orEmail: "Oppure scrivici direttamente a:",
    },
    privacy: {
      title: "Informativa sulla privacy",
      updated: "Ultimo aggiornamento: [da completare prima della pubblicazione].",
      intro:
        'Football Cult ("noi") gestisce questo sito web. Questa pagina spiega quali informazioni raccogliamo e come le utilizziamo.',
      collectTitle: "Informazioni che raccogliamo",
      collectText:
        "Potremmo raccogliere dati di utilizzo di base (pagine visitate, ricerche effettuate) tramite cookie o strumenti di analisi, e il tuo indirizzo email se ci contatti o ti iscrivi agli avvisi di prezzo.",
      affiliateTitle: "Link di affiliazione",
      affiliateText:
        "Questo sito partecipa a programmi di affiliazione (come Awin, CJ Affiliate o Rakuten Advertising). Ciò significa che alcuni link verso negozi di terze parti sono link di affiliazione: se acquisti tramite essi, il negozio potrebbe condividere con noi informazioni sulla transazione (non i tuoi dati personali) per calcolare la relativa commissione.",
      thirdPartyTitle: "Terze parti",
      thirdPartyText:
        "Non vendiamo le tue informazioni personali a terze parti. I negozi verso cui ti reindirizziamo hanno le proprie informative sulla privacy, che ti consigliamo di consultare prima di acquistare.",
      contactTitle: "Contatti",
      contactText: "Per qualsiasi domanda su questa informativa, scrivici a",
    },
    terms: {
      title: "Termini e Condizioni",
      updated: "Ultimo aggiornamento: [da completare prima della pubblicazione].",
      whatTitle: "Cos'è Football Cult",
      whatText:
        "Football Cult è un servizio di comparazione prezzi. Non vendiamo prodotti, non elaboriamo pagamenti e non siamo parte del contratto di acquisto tra l'utente e il negozio selezionato.",
      accuracyTitle: "Accuratezza dei prezzi",
      accuracyText:
        "Facciamo del nostro meglio per mantenere i prezzi aggiornati, ma non garantiamo che riflettano il prezzo finale al momento del pagamento (possono variare in base a disponibilità, taglia, costi di spedizione o modifiche da parte del negozio). Il prezzo finale valido è sempre quello mostrato dal negozio al momento del pagamento.",
      ordersTitle: "Ordini, spedizioni e resi",
      ordersText:
        "Qualsiasi domanda sul tuo ordine, spedizione, reso o garanzia deve essere indirizzata al negozio presso cui hai acquistato, poiché è lui a gestire la vendita.",
      affiliateTitle: "Link di affiliazione",
      affiliateText:
        "Football Cult partecipa a programmi di affiliazione e potrebbe guadagnare una commissione dagli acquisti effettuati tramite i nostri link, senza costi aggiuntivi per l'utente.",
    },
    notFound: {
      title: "Fuorigioco",
      text: "Non abbiamo trovato questa pagina. Il link potrebbe essere interrotto oppure la maglia potrebbe non essere più nel catalogo.",
      cta: "Torna al catalogo",
    },
    recentlyViewed: {
      title: "Visti di recente",
      empty: "Non hai ancora visualizzato nessuna maglia.",
    },
    share: {
      button: "Condividi",
      copied: "Link copiato!",
    },
    reportProduct: {
      button: "Segnala prodotto",
      modalTitle: "Segnala questo prodotto",
      modalIntro: "Dicci cosa non va così possiamo verificarlo.",
      reasonLabel: "Motivo",
      reasonWrongPhoto: "La foto non corrisponde",
      reasonWrongPrice: "Il prezzo è sbagliato",
      reasonWrongName: "Il nome o la squadra sono sbagliati",
      reasonBrokenLink: "Il link al negozio è interrotto",
      reasonOther: "Altro",
      detailsLabel: "Dicci di più (facoltativo)",
      detailsPlaceholder: "Descrivi il problema...",
      submit: "Invia segnalazione",
      submitting: "Invio in corso...",
      success: "Grazie! Abbiamo ricevuto la tua segnalazione.",
      error: "Non siamo riusciti a inviare la segnalazione. Riprova.",
      cancel: "Annulla",
    },
    compare: {
      add: "Confronta",
      remove: "Rimuovi dal confronto",
      barTitle: "Confronto",
      viewComparison: "Vedi confronto",
      clearAll: "Cancella",
      maxReached: "Puoi confrontare fino a 3 prodotti",
      pageTitle: "Confronta prodotti",
      empty: "Non hai ancora aggiunto nessun prodotto da confrontare.",
      store: "Negozio",
      price: "Prezzo",
      shippingCost: "Spedizione",
      taxes: "Tasse",
      taxesIncluded: "Incluse",
      freeShipping: "Gratuita",
      shippingToCheck: "calcolata sul sito",
      total: "Totale",
      sellersLabel: "Venditori",
      noSellers: "Nessuna offerta disponibile",
      sizes: "Taglie",
      viewProduct: "Vedi prodotto",
    },
    botas: {
      navLabel: "Scarpini",
      exploreSections: "Esplora per sezione",
      pageTitle: "Scarpini da calcio",
      pageSubtitle: "{n} modelli reali dai negozi approvati.",
      badge: "Scarpini",
      from: "Da",
      bestPrice: "Miglior prezzo",
      shippingIncluded: "spedizione inclusa.",
      sizesEU: "Taglie EU",
      freeShipping: "spedizione gratuita",
      shippingCost: "spedizione",
      viewOffer: "Vedi offerta",
      differentPhotosNote: "Ogni negozio ha la propria foto reale del prodotto -- tocca una per ingrandirla.",
      shippingCalculatedAtStore: "spedizione calcolata sul sito",
      sectionAll: "Tutto",
      sectionJerseys: "Maglie",
      sectionBoots: "Scarpini",
      tiers: { "1+": "Tier 1+ (Super Élite)", "1": "Tier 1 (Élite)", "2": "Tier 2 (Semipro)", "3": "Tier 3 (Amatoriale)", "4": "Tier 4 (Base)" },
      grounds: { FG: { label: "FG · Compatto", description: "Firm Ground (Terreno Fermo): erba naturale asciutta o leggermente umida e compatta." }, AG: { label: "AG · Sintetico", description: "Artificial Grass (Erba Sintetica): erba sintetica moderna (3G/4G)." }, SG: { label: "SG · Morbido", description: "Soft Ground (Terreno Morbido): erba naturale molto bagnata o fangosa." }, TF: { label: "TF · Turf", description: "Turf / Moquette: moquette sintetica, cemento levigato o campi in terra battuta dura." }, MG: { label: "MG · Multi", description: "Multi-Ground (Terreno Multiplo): ibrido tra erba naturale dura ed erba artificiale." }, IC: { label: "IC · Futsal", description: "Indoor Court (Calcio a 5): palestra coperta con parquet o fondo sintetico liscio; suola piatta in gomma." } },
      ageAdult: "Adulto",
    },
    guantes: {
      navLabel: "Guanti",
      pageTitle: "Guanti da portiere",
      pageSubtitle: "{n} modelli reali dai negozi approvati.",
      badge: "Guanti",
      sizeLabel: "Taglia",
    },
    pelotas: {
      navLabel: "Palloni",
      pageTitle: "Palloni da calcio",
      pageSubtitle: "{n} modelli reali dai negozi approvati.",
      badge: "Palloni",
      sizeLabel: "Taglia",
    },
    tickets: {
      navLabel: "Biglietti",
      pageTitle: "Biglietti di calcio",
      pageH1: "Biglietti di calcio: confronto prezzi",
      pageSubtitle: "{n} partite reali con biglietti disponibili.",
      clubLabel: "Club",
      leagueLabel: "Campionato",
      venueLabel: "Stadio",
      cityLabel: "Città",
      dateLabel: "Data",
      dateFromLabel: "Da",
      dateToLabel: "A",
      soonestFirst: "Data: più vicine prima",
      latestFirst: "Data: più lontane prima",
      singleSourceList: "Per ora i prezzi sono di Football TicketNet; non c'è ancora un altro negozio con cui confrontarli.",
      partialSourceList: "{n} partite hanno il prezzo di due negozi da confrontare; le altre solo di Football TicketNet.",
      singleSourceDetail: "Prezzo di {store}; non c'è ancora un altro negozio con cui confrontarlo.",
      sameShopNote: "Le versioni UK e US sono lo stesso negozio: stesso prezzo in un'altra valuta, non un confronto.",
    },
    ropa: {
      navLabel: "Abbigliamento",
      pageTitle: "Abbigliamento e accessori da calcio",
      pageSubtitle: "{n} capi reali da negozi approvati.",
      typeLabel: "Tipo",
      types: { shorts: "Shorts", jacket: "Giacche", pants: "Pantaloni", socks: "Calzettoni", sweatshirt: "Felpe", polo: "Polo", set: "Completi", tshirt: "Magliette", shinguards: "Parastinchi", bag: "Borse e zaini", armband: "Fasce da capitano", baselayer: "Intimo tecnico e compressione" },
    },
    entrenamiento: {
      navLabel: "Allenamento",
      pageTitle: "Materiale da allenamento",
      pageSubtitle: "{n} articoli reali da negozi approvati.",
      typeLabel: "Tipo",
      types: { conos: "Coni", petos: "Casacche", redes: "Reti", elasticos: "Elastici di resistenza", material: "Materiale vario", tactica: "Lavagne tattiche", silbatos: "Fischietti", aros: "Cerchi", vallas: "Ostacoli", escaleras: "Scale di agilità", marcadores: "Segnaposto", porterias: "Accessori porta", infladores: "Pompe" },
    },
  },
};
