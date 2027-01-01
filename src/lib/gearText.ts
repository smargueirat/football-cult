import type { HubLocale } from "@/data/teamMeta";
import { bootTitle } from "@/lib/bootText";

// Los feeds de Foot-Store y Sport is Good traen el título del producto en
// el idioma de la tienda, y solo existen en castellano y francés. Después
// de fundir las fichas espejo (merge_mirror_locales en mine_gear.py) queda
// un catálogo mayormente en castellano con una cola en francés, que en
// /en /pt /it no se entiende y en /es se lee mal.
//
// La parte traducible es solo el PREFIJO: el sustantivo del producto antes
// de la marca ("Pantalón corto" en "Pantalón corto Nike Dri-FIT - Noir") y
// el color del final. Marca, modelo y códigos se dejan intactos: son el
// nombre real del artículo y es lo que el usuario va a ver en la tienda
// cuando haga clic (mismo criterio que mantener el nombre real de la
// tienda, 2026-09-16).
//
// Es un glosario curado a partir del vocabulario que realmente aparece en
// el catálogo, no una traducción automática: cubre el 82% de los prefijos
// (47% de los productos; el resto ya empieza por la marca) y el 100% de
// los colores; lo que no está se muestra tal cual
// venía. De paso corrige traducciones malas del propio feed español
// ("Cono de accionamiento" por cono de entrenamiento, "Sudor" por sudadera,
// "silbato de zorro" por silbato Fox, "Casulla" por peto).


// Prefijo canónico (sin acentos, en minúsculas) -> nombre por idioma.
const TERMS: Record<string, Record<HubLocale, string>> = {
  // Botas (2026-12-17): el H1 de la ficha salía en español en /it, /fr...
  "botas de futbol": { es: "Botas de fútbol", en: "Football boots", pt: "Chuteiras", fr: "Chaussures de football", it: "Scarpe da calcio" },
  "botas de futbol sala": { es: "Botas de fútbol sala", en: "Futsal shoes", pt: "Chuteiras de futsal", fr: "Chaussures de futsal", it: "Scarpe da calcetto" },
  // adidas Chile (2026-10-07): títulos en español de Chile, se conservan los nombres reales.
  "guantes de arquero": { es: "Guantes de portero", en: "Goalkeeper gloves", pt: "Luvas de guarda-redes", fr: "Gants de gardien", it: "Guanti da portiere" },
  "guantes arquero": { es: "Guantes de portero", en: "Goalkeeper gloves", pt: "Luvas de guarda-redes", fr: "Gants de gardien", it: "Guanti da portiere" },
  "pelota": { es: "Balón", en: "Football", pt: "Bola de futebol", fr: "Ballon de football", it: "Pallone da calcio" },
  "pelota de entrenamiento": { es: "Balón de entrenamiento", en: "Training football", pt: "Bola de treino", fr: "Ballon d'entraînement", it: "Pallone da allenamento" },
  "camiseta termica": { es: "Camiseta térmica", en: "Base layer top", pt: "Camisola térmica", fr: "Sous-maillot thermique", it: "Maglia termica" },
  "minipelota": { es: "Minibalón", en: "Mini football", pt: "Mini bola", fr: "Mini ballon", it: "Mini pallone" },
  "canilleras": { es: "Canilleras", en: "Shin guards", pt: "Caneleiras", fr: "Protège-tibias", it: "Parastinchi" },
  "shorts": { es: "Shorts", en: "Shorts", pt: "Calção", fr: "Short", it: "Pantaloncini" },
  "shorts cortos": { es: "Shorts cortos", en: "Shorts", pt: "Calção curto", fr: "Short court", it: "Pantaloncini corti" },
  "shorts locales": { es: "Shorts locales", en: "Home shorts", pt: "Calção principal", fr: "Short domicile", it: "Pantaloncini home" },
  "shorts local": { es: "Shorts local", en: "Home shorts", pt: "Calção principal", fr: "Short domicile", it: "Pantaloncini home" },
  "shorts visitantes": { es: "Shorts visitantes", en: "Away shorts", pt: "Calção alternativo", fr: "Short extérieur", it: "Pantaloncini away" },
  "shorts terceros": { es: "Shorts terceros", en: "Third shorts", pt: "Calção third", fr: "Short third", it: "Pantaloncini third" },
  "shorts tercer uniforme": { es: "Shorts tercer uniforme", en: "Third shorts", pt: "Calção third", fr: "Short third", it: "Pantaloncini third" },
  "polera": { es: "Polera", en: "T-shirt", pt: "T-shirt", fr: "T-shirt", it: "Maglietta" },
  "polera con cuello": { es: "Polera con cuello", en: "Polo shirt", pt: "Polo", fr: "Polo", it: "Polo" },
  "polera cuello camisero": { es: "Polera cuello camisero", en: "Collared shirt", pt: "Polo", fr: "Polo", it: "Polo" },
  "poleron": { es: "Polerón", en: "Sweatshirt", pt: "Sweatshirt", fr: "Sweat", it: "Felpa" },
  "chaqueta deportiva": { es: "Chaqueta deportiva", en: "Sports jacket", pt: "Casaco desportivo", fr: "Veste de sport", it: "Giacca sportiva" },
  "chaqueta de invierno": { es: "Chaqueta de invierno", en: "Winter jacket", pt: "Casaco de inverno", fr: "Veste d'hiver", it: "Giacca invernale" },
  "chaqueta para todo tipo de clima": { es: "Chaqueta para todo tipo de clima", en: "All-weather jacket", pt: "Casaco para qualquer clima", fr: "Veste tous temps", it: "Giacca per ogni clima" },
  "chaqueta anthem local": { es: "Chaqueta anthem local", en: "Home anthem jacket", pt: "Casaco anthem principal", fr: "Veste anthem domicile", it: "Giacca anthem home" },
  "chaqueta anthem visitante": { es: "Chaqueta anthem visitante", en: "Away anthem jacket", pt: "Casaco anthem alternativo", fr: "Veste anthem extérieur", it: "Giacca anthem away" },
  "chaqueta tiro all weather": { es: "Chaqueta Tiro All Weather", en: "Tiro All Weather jacket", pt: "Casaco Tiro All Weather", fr: "Veste Tiro All Weather", it: "Giacca Tiro All Weather" },
  "pantalones de presentacion": { es: "Pantalones de presentación", en: "Presentation trousers", pt: "Calças de apresentação", fr: "Pantalon de présentation", it: "Pantaloni da presentazione" },
  "maleta deportiva": { es: "Maleta deportiva", en: "Sports holdall", pt: "Mala desportiva", fr: "Sac de sport", it: "Borsone sportivo" },
  "bolso deportivo": { es: "Bolso deportivo", en: "Sports bag", pt: "Saco de desporto", fr: "Sac de sport", it: "Borsa sportiva" },
  "bolso para zapatos": { es: "Bolso para zapatos", en: "Shoe bag", pt: "Saco para sapatos", fr: "Sac à chaussures", it: "Borsa porta scarpe" },
  "mochila deportiva": { es: "Mochila deportiva", en: "Sports backpack", pt: "Mochila desportiva", fr: "Sac à dos de sport", it: "Zaino sportivo" },
  // adidas México y Colombia (2026-10-28): "balón", "playera", "chamarra", "buzo"...
  "balon": { es: "Balón", en: "Football", pt: "Bola de futebol", fr: "Ballon de football", it: "Pallone da calcio" },
  "balon de entrenamiento": { es: "Balón de entrenamiento", en: "Training football", pt: "Bola de treino", fr: "Ballon d'entraînement", it: "Pallone da allenamento" },
  "minibalon": { es: "Minibalón", en: "Mini football", pt: "Mini bola", fr: "Mini ballon", it: "Mini pallone" },
  "mini balon": { es: "Minibalón", en: "Mini football", pt: "Mini bola", fr: "Mini ballon", it: "Mini pallone" },
  "guantes de entrenamiento para portero": { es: "Guantes de entrenamiento para portero", en: "Goalkeeper training gloves", pt: "Luvas de treino de guarda-redes", fr: "Gants de gardien d'entraînement", it: "Guanti da portiere da allenamento" },
  "playera": { es: "Playera", en: "T-shirt", pt: "T-shirt", fr: "T-shirt", it: "Maglietta" },
  "playera polo": { es: "Playera polo", en: "Polo shirt", pt: "Polo", fr: "Polo", it: "Polo" },
  "pants": { es: "Pants", en: "Tracksuit bottoms", pt: "Calças de fato de treino", fr: "Pantalon de survêtement", it: "Pantaloni della tuta" },
  "pants de entrenamiento": { es: "Pants de entrenamiento", en: "Training trousers", pt: "Calças de treino", fr: "Pantalon d'entraînement", it: "Pantaloni da allenamento" },
  "pants de training": { es: "Pants de entrenamiento", en: "Training trousers", pt: "Calças de treino", fr: "Pantalon d'entraînement", it: "Pantaloni da allenamento" },
  "top de entrenamiento": { es: "Top de entrenamiento", en: "Training top", pt: "Top de treino", fr: "Haut d'entraînement", it: "Top da allenamento" },
  "chamarra": { es: "Chamarra", en: "Jacket", pt: "Casaco", fr: "Veste", it: "Giacca" },
  "chamarra deportiva": { es: "Chamarra deportiva", en: "Sports jacket", pt: "Casaco desportivo", fr: "Veste de sport", it: "Giacca sportiva" },
  "buzo": { es: "Buzo", en: "Sweatshirt", pt: "Sweatshirt", fr: "Sweat", it: "Felpa" },
  "buzo con capucha": { es: "Buzo con capucha", en: "Hoodie", pt: "Sweat com capuz", fr: "Sweat à capuche", it: "Felpa con cappuccio" },
  "buzo de entrenamiento": { es: "Buzo de entrenamiento", en: "Training sweatshirt", pt: "Sweatshirt de treino", fr: "Sweat d'entraînement", it: "Felpa da allenamento" },
  "canguro": { es: "Canguro", en: "Hoodie", pt: "Sweat com capuz", fr: "Sweat à capuche", it: "Felpa con cappuccio" },
  "conjunto deportivo": { es: "Conjunto deportivo", en: "Tracksuit", pt: "Fato de treino", fr: "Survêtement", it: "Tuta" },
  "camiseta de entrenamiento": { es: "Camiseta de entrenamiento", en: "Training shirt", pt: "Camisa de treino", fr: "Maillot d'entraînement", it: "Maglia da allenamento" },
  "morral": { es: "Morral", en: "Backpack", pt: "Mochila", fr: "Sac à dos", it: "Zaino" },
  "tula": { es: "Tula", en: "Sports bag", pt: "Saco de desporto", fr: "Sac de sport", it: "Borsa sportiva" },
  "tula deportiva": { es: "Tula deportiva", en: "Sports bag", pt: "Saco de desporto", fr: "Sac de sport", it: "Borsa sportiva" },
  "top de training": { es: "Top de entrenamiento", en: "Training top", pt: "Top de treino", fr: "Haut d'entraînement", it: "Top da allenamento" },
  "pantalones de entrenamiento": { es: "Pantalones de entrenamiento", en: "Training trousers", pt: "Calças de treino", fr: "Pantalon d'entraînement", it: "Pantaloni da allenamento" },
  "pantalones deportivos": { es: "Pantalones deportivos", en: "Sports trousers", pt: "Calças desportivas", fr: "Pantalon de sport", it: "Pantaloni sportivi" },
  "rompevientos": { es: "Rompevientos", en: "Windbreaker", pt: "Corta-vento", fr: "Coupe-vent", it: "Giacca a vento" },
  "cangurera": { es: "Cangurera", en: "Waist bag", pt: "Bolsa de cintura", fr: "Sac banane", it: "Marsupio" },
  "guayera": { es: "Guayera", en: "Boot bag", pt: "Saco para chuteiras", fr: "Sac à chaussures", it: "Borsa porta scarpe" },
  "accesorio de marcado cuadrado en el suelo": { es: "Marcador cuadrado de suelo", en: "Square ground marker", pt: "Marcador quadrado de solo", fr: "Marquage carré au sol", it: "Marcatore quadrato da terra" },
  "accesorio de marcaje de esquina en el suelo": { es: "Marcador de esquina de suelo", en: "Corner ground marker", pt: "Marcador de canto de solo", fr: "Marquage d'angle au sol", it: "Marcatore d'angolo da terra" },
  "accesorio de marcaje en el suelo": { es: "Marcador de suelo", en: "Ground marker", pt: "Marcador de solo", fr: "Marquage au sol", it: "Marcatore da terra" },
  "accesorio para porterias de futbol": { es: "Accesorio para porterías", en: "Goal accessory", pt: "Acessório para balizas", fr: "Accessoire de but", it: "Accessorio per porte" },
  "accessoire but de football": { es: "Accesorio para porterías", en: "Goal accessory", pt: "Acessório para balizas", fr: "Accessoire de but", it: "Accessorio per porte" },
  "accessorio de marcaje de mano en el suelo": { es: "Marcador de suelo", en: "Ground marker", pt: "Marcador de solo", fr: "Marquage au sol", it: "Marcatore da terra" },
  "actuacion breve": { es: "Pantalón corto de competición", en: "Performance shorts", pt: "Calção de competição", fr: "Short performance", it: "Pantaloncini performance" },
  "aro": { es: "Aro", en: "Hoop", pt: "Arco", fr: "Cerceau", it: "Cerchio" },
  "aro con peso": { es: "Aro con peso", en: "Weighted hoop", pt: "Arco com peso", fr: "Cerceau avec poids", it: "Cerchio con peso" },
  "aro magnetico con peso y contador": { es: "Aro magnético con peso y contador", en: "Weighted magnetic hoop with counter", pt: "Arco magnético com peso e contador", fr: "Cerceau magnétique avec poids et compteur", it: "Cerchio magnetico con peso e contatore" },
  "ballon de football": { es: "Balón de fútbol", en: "Football", pt: "Bola de futebol", fr: "Ballon de football", it: "Pallone da calcio" },
  "balon de futbol": { es: "Balón de fútbol", en: "Football", pt: "Bola de futebol", fr: "Ballon de football", it: "Pallone da calcio" },
  "balones de futbol": { es: "Balón de fútbol", en: "Football", pt: "Bola de futebol", fr: "Ballon de football", it: "Pallone da calcio" },
  "banda de resistencia": { es: "Banda de resistencia", en: "Resistance band", pt: "Banda de resistência", fr: "Bande de résistance", it: "Banda di resistenza" },
  "banda de resistencia de tela": { es: "Banda de resistencia de tela", en: "Fabric resistance band", pt: "Banda de resistência em tecido", fr: "Bande de résistance en tissu", it: "Banda di resistenza in tessuto" },
  "banda de resistencia en tpe": { es: "Banda de resistencia de TPE", en: "TPE resistance band", pt: "Banda de resistência em TPE", fr: "Bande de résistance en TPE", it: "Banda di resistenza in TPE" },
  "banda de resistencia terapeutica": { es: "Banda de resistencia terapéutica", en: "Therapy resistance band", pt: "Banda de resistência terapêutica", fr: "Bande de résistance thérapeutique", it: "Banda di resistenza terapeutica" },
  "banda elastica individual": { es: "Banda elástica individual", en: "Single resistance band", pt: "Banda elástica individual", fr: "Bande élastique simple", it: "Banda elastica singola" },
  "banda elastica multiple": { es: "Banda elástica múltiple", en: "Multi-loop resistance band", pt: "Banda elástica múltipla", fr: "Multi-bande de résistance", it: "Banda elastica multipla" },
  "bandas de resistencia": { es: "Bandas de resistencia", en: "Resistance bands", pt: "Bandas de resistência", fr: "Bandes de résistance", it: "Bande di resistenza" },
  "bandas elasticas": { es: "Bandas elásticas", en: "Resistance bands", pt: "Bandas elásticas", fr: "Bandes élastiques", it: "Bande elastiche" },
  "bandas elasticas de fitness": { es: "Bandas elásticas de fitness", en: "Fitness resistance bands", pt: "Bandas elásticas de fitness", fr: "Bandes élastiques de fitness", it: "Bande elastiche da fitness" },
  "bande de resistance": { es: "Banda de resistencia", en: "Resistance band", pt: "Banda de resistência", fr: "Bande de résistance", it: "Banda di resistenza" },
  "bande de resistance en tissu": { es: "Banda de resistencia de tela", en: "Fabric resistance band", pt: "Banda de resistência em tecido", fr: "Bande de résistance en tissu", it: "Banda di resistenza in tessuto" },
  "bandes de resistance": { es: "Bandas de resistencia", en: "Resistance bands", pt: "Bandas de resistência", fr: "Bandes de résistance", it: "Bande di resistenza" },
  "bandes elastique": { es: "Bandas elásticas", en: "Elastic bands", pt: "Bandas elásticas", fr: "Bandes élastiques", it: "Bande elastiche" },
  "bas": { es: "Calcetines", en: "Socks", pt: "Meias", fr: "Chaussettes", it: "Calzettoni" },
  "bolsa": { es: "Bolsa", en: "Bag", pt: "Saco", fr: "Sac", it: "Borsa" },
  "bolsa basica": { es: "Bolsa básica", en: "Basic bag", pt: "Saco básico", fr: "Sac basique", it: "Borsa basic" },
  "bolsa de deporte": { es: "Bolsa de deporte", en: "Sports bag", pt: "Saco de desporto", fr: "Sac de sport", it: "Borsa sportiva" },
  "bolsa para balones": { es: "Bolsa para balones", en: "Ball bag", pt: "Saco para bolas", fr: "Sac à ballons", it: "Sacca porta palloni" },
  "bomba": { es: "Hinchador", en: "Pump", pt: "Bomba", fr: "Pompe", it: "Pompa" },
  "brassard": { es: "Brazalete", en: "Armband", pt: "Braçadeira", fr: "Brassard", it: "Fascia" },
  "brassard capitaine": { es: "Brazalete de capitán", en: "Captain's armband", pt: "Braçadeira de capitão", fr: "Brassard de capitaine", it: "Fascia da capitano" },
  "brassard de capitaine": { es: "Brazalete de capitán", en: "Captain's armband", pt: "Braçadeira de capitão", fr: "Brassard de capitaine", it: "Fascia da capitano" },
  "brassard de capitaine avec velcro": { es: "Brazalete de capitán con velcro", en: "Velcro captain's armband", pt: "Braçadeira de capitão com velcro", fr: "Brassard de capitaine à velcro", it: "Fascia da capitano con velcro" },
  "brazalete de capitan": { es: "Brazalete de capitán", en: "Captain's armband", pt: "Braçadeira de capitão", fr: "Brassard de capitaine", it: "Fascia da capitano" },
  "brazalete de capitan con velcro": { es: "Brazalete de capitán con velcro", en: "Velcro captain's armband", pt: "Braçadeira de capitão com velcro", fr: "Brassard de capitaine à velcro", it: "Fascia da capitano con velcro" },
  "caja de 25 implantes de marcaje": { es: "Caja de 25 discos de marcaje", en: "Box of 25 marking discs", pt: "Caixa de 25 discos de marcação", fr: "Boîte de 25 plots de marquage", it: "Scatola da 25 dischi di marcatura" },
  "calcetines": { es: "Calcetines", en: "Socks", pt: "Meias", fr: "Chaussettes", it: "Calzettoni" },
  "calcetines cortos": { es: "Calcetines cortos", en: "Ankle socks", pt: "Meias curtas", fr: "Chaussettes courtes", it: "Calzini corti" },
  "calcetines de 3 rayas": { es: "Calcetines de 3 rayas", en: "3-stripe socks", pt: "Meias de 3 riscas", fr: "Chaussettes 3 bandes", it: "Calzettoni a 3 strisce" },
  "calcetines de futbol": { es: "Calcetines de fútbol", en: "Football socks", pt: "Meias de futebol", fr: "Chaussettes de football", it: "Calzettoni da calcio" },
  "calcetines tecnicos antideslizantes": { es: "Calcetines técnicos antideslizantes", en: "Non-slip technical socks", pt: "Meias técnicas antiderrapantes", fr: "Chaussettes techniques antidérapantes", it: "Calzettoni tecnici antiscivolo" },
  "camiseta": { es: "Camiseta", en: "Shirt", pt: "Camisa", fr: "Maillot", it: "Maglia" },
  "camiseta de aficionado": { es: "Camiseta de aficionado", en: "Fan T-shirt", pt: "T-shirt de adepto", fr: "T-shirt de supporter", it: "T-shirt da tifoso" },
  "camiseta de compresion": { es: "Camiseta de compresión", en: "Compression shirt", pt: "Camisa de compressão", fr: "Maillot de compression", it: "Maglia a compressione" },
  "camiseta de manga larga": { es: "Camiseta de manga larga", en: "Long-sleeve shirt", pt: "Camisa de manga comprida", fr: "Maillot manches longues", it: "Maglia a maniche lunghe" },
  "camiseta interior de manga larga": { es: "Camiseta interior de manga larga", en: "Long-sleeve base layer", pt: "Camisa interior de manga comprida", fr: "Sous-maillot manches longues", it: "Maglia intima a maniche lunghe" },
  "camiseta interior manga larga": { es: "Camiseta interior de manga larga", en: "Long-sleeve base layer", pt: "Camisa interior de manga comprida", fr: "Sous-maillot manches longues", it: "Maglia intima a maniche lunghe" },
  "camiseta promo": { es: "Camiseta promocional", en: "Promo shirt", pt: "Camisa promocional", fr: "Maillot promo", it: "Maglia promo" },
  "carta tactica": { es: "Pizarra táctica", en: "Tactics board", pt: "Quadro tático", fr: "Tableau tactique", it: "Lavagna tattica" },
  "casulla": { es: "Peto", en: "Training bib", pt: "Colete de treino", fr: "Chasuble", it: "Casacca" },
  "casulla de nailon": { es: "Peto de nailon", en: "Nylon training bib", pt: "Colete de treino em nylon", fr: "Chasuble en nylon", it: "Casacca in nylon" },
  "cerceau avec poids": { es: "Aro con peso", en: "Weighted hoop", pt: "Arco com peso", fr: "Cerceau avec poids", it: "Cerchio con peso" },
  "cerceau magnetique avec poids et compteur": { es: "Aro magnético con peso y contador", en: "Weighted magnetic hoop with counter", pt: "Arco magnético com peso e contador", fr: "Cerceau magnétique avec poids et compteur", it: "Cerchio magnetico con peso e contatore" },
  "chaleco": { es: "Chaleco", en: "Gilet", pt: "Colete", fr: "Gilet", it: "Gilet" },
  "chaleco de entrenamiento para adultos": { es: "Peto de entrenamiento de adulto", en: "Adult training bib", pt: "Colete de treino de adulto", fr: "Chasuble d'entraînement adulte", it: "Casacca da allenamento adulto" },
  "chaleco extensible": { es: "Peto elástico", en: "Stretch training bib", pt: "Colete de treino elástico", fr: "Chasuble extensible", it: "Casacca elastica" },
  "chaleco numerado del 1 al 10": { es: "Peto numerado del 1 al 10", en: "Training bib numbered 1 to 10", pt: "Colete numerado de 1 a 10", fr: "Chasuble numéroté de 1 à 10", it: "Casacca numerata da 1 a 10" },
  "chaleco numerado del 11 al 15": { es: "Peto numerado del 11 al 15", en: "Training bib numbered 11 to 15", pt: "Colete numerado de 11 a 15", fr: "Chasuble numéroté de 11 à 15", it: "Casacca numerata da 11 a 15" },
  "chaleco numerado del 16 al 20": { es: "Peto numerado del 16 al 20", en: "Training bib numbered 16 to 20", pt: "Colete numerado de 16 a 20", fr: "Chasuble numéroté de 16 à 20", it: "Casacca numerata da 16 a 20" },
  "chalecos numerados": { es: "Petos numerados", en: "Numbered training bibs", pt: "Coletes numerados", fr: "Chasubles numérotés", it: "Casacche numerate" },
  "chaqueta": { es: "Chaqueta", en: "Jacket", pt: "Casaco", fr: "Veste", it: "Giacca" },
  "chaqueta con capucha": { es: "Chaqueta con capucha", en: "Hooded jacket", pt: "Casaco com capuz", fr: "Veste à capuche", it: "Giacca con cappuccio" },
  "chaqueta con cremallera 1/4": { es: "Chaqueta con cremallera 1/4", en: "Quarter-zip jacket", pt: "Casaco com fecho 1/4", fr: "Veste 1/4 zip", it: "Giacca con zip 1/4" },
  "chaqueta de chandal": { es: "Chaqueta de chándal", en: "Track jacket", pt: "Casaco de fato de treino", fr: "Veste de survêtement", it: "Giacca della tuta" },
  "chaqueta de chandal con 1/2 cremallera": { es: "Chaqueta de chándal con media cremallera", en: "Half-zip track jacket", pt: "Casaco de fato de treino com meio fecho", fr: "Veste de survêtement 1/2 zip", it: "Giacca della tuta con mezza zip" },
  "chaqueta de chandal con capucha": { es: "Chaqueta de chándal con capucha", en: "Hooded track jacket", pt: "Casaco de fato de treino com capuz", fr: "Veste de survêtement à capuche", it: "Giacca della tuta con cappuccio" },
  "chaqueta de chandal de entrenamiento con cremallera estampada": { es: "Chaqueta de chándal estampada con cremallera", en: "Printed zip track jacket", pt: "Casaco de fato de treino estampado com fecho", fr: "Veste de survêtement imprimée zippée", it: "Giacca della tuta stampata con zip" },
  "chaqueta de entrenamiento con cremallera 1/4 en estampado": { es: "Chaqueta de entrenamiento estampada con cremallera 1/4", en: "Printed quarter-zip training jacket", pt: "Casaco de treino estampado com fecho 1/4", fr: "Veste d'entraînement imprimée 1/4 zip", it: "Giacca da allenamento stampata con zip 1/4" },
  "chaqueta de presentacion": { es: "Chaqueta de presentación", en: "Presentation jacket", pt: "Casaco de apresentação", fr: "Veste de présentation", it: "Giacca da presentazione" },
  "chaqueta deportiva mujer": { es: "Chaqueta deportiva de mujer", en: "Women's sports jacket", pt: "Casaco desportivo de mulher", fr: "Veste de sport femme", it: "Giacca sportiva da donna" },
  "chaqueta impermeable": { es: "Chaqueta impermeable", en: "Waterproof jacket", pt: "Casaco impermeável", fr: "Veste imperméable", it: "Giacca impermeabile" },
  "chasuble": { es: "Peto", en: "Training bib", pt: "Colete de treino", fr: "Chasuble", it: "Casacca" },
  "chasuble calada simple": { es: "Peto de malla simple", en: "Simple mesh bib", pt: "Colete de rede simples", fr: "Chasuble calée simple", it: "Casacca in rete semplice" },
  "chasuble de botellas recicladas": { es: "Peto de botellas recicladas", en: "Recycled-bottle training bib", pt: "Colete de garrafas recicladas", fr: "Chasuble en bouteilles recyclées", it: "Casacca in bottiglie riciclate" },
  "chasuble en bouteille recyclees": { es: "Peto de botellas recicladas", en: "Recycled-bottle training bib", pt: "Colete de garrafas recicladas", fr: "Chasuble en bouteilles recyclées", it: "Casacca in bottiglie riciclate" },
  "chasuble en mesh": { es: "Peto de malla", en: "Mesh training bib", pt: "Colete de treino em rede", fr: "Chasuble en mesh", it: "Casacca in rete" },
  "chaussettes": { es: "Calcetines", en: "Socks", pt: "Meias", fr: "Chaussettes", it: "Calzettoni" },
  "chaussettes 3 stripe": { es: "Calcetines de 3 rayas", en: "3-stripe socks", pt: "Meias de 3 riscas", fr: "Chaussettes 3 bandes", it: "Calzettoni a 3 strisce" },
  "chaussettes de football": { es: "Calcetines de fútbol", en: "Football socks", pt: "Meias de futebol", fr: "Chaussettes de football", it: "Calzettoni da calcio" },
  "chubasquero": { es: "Chubasquero", en: "Rain jacket", pt: "Corta-vento impermeável", fr: "Coupe-vent imperméable", it: "Giacca antipioggia" },
  "cobertura": { es: "Funda", en: "Cover", pt: "Cobertura", fr: "Housse", it: "Copertura" },
  "cojin de pelota": { es: "Cojín para balón", en: "Ball cushion", pt: "Almofada para bola", fr: "Coussin de ballon", it: "Cuscino per pallone" },
  "cone a trous": { es: "Cono con agujeros", en: "Cone with holes", pt: "Cone com furos", fr: "Cône à trous", it: "Cono forato" },
  "cone d'entrainement": { es: "Cono de entrenamiento", en: "Training cone", pt: "Cone de treino", fr: "Cône d'entraînement", it: "Cono da allenamento" },
  "cone d'entrainement avec trous": { es: "Cono de entrenamiento con agujeros", en: "Training cone with holes", pt: "Cone de treino com furos", fr: "Cône d'entraînement à trous", it: "Cono da allenamento forato" },
  "cone d'entrainement soucoupe avec manches": { es: "Cono plano con varillas", en: "Saucer cone with poles", pt: "Cone chato com varetas", fr: "Cône soucoupe avec manches", it: "Cono piatto con aste" },
  "cone d'entrainement souples mini": { es: "Mini conos blandos", en: "Mini soft cones", pt: "Mini cones flexíveis", fr: "Mini cônes souples", it: "Mini coni morbidi" },
  "conjunto de arbitro": { es: "Conjunto de árbitro", en: "Referee kit", pt: "Conjunto de árbitro", fr: "Ensemble arbitre", it: "Completo da arbitro" },
  "conjunto de camisa y pantalon corto": { es: "Conjunto de camiseta y pantalón corto", en: "Shirt and shorts kit", pt: "Conjunto de camisa e calção", fr: "Ensemble maillot et short", it: "Completo maglia e pantaloncini" },
  "conjunto de camiseta de entrenamiento y pantalon corto": { es: "Conjunto de camiseta de entrenamiento y pantalón corto", en: "Training shirt and shorts kit", pt: "Conjunto de camisa de treino e calção", fr: "Ensemble maillot d'entraînement et short", it: "Completo maglia da allenamento e pantaloncini" },
  "conjunto de camiseta de manga larga y pantalon corto de portero": { es: "Conjunto de portero de manga larga", en: "Long-sleeve goalkeeper kit", pt: "Conjunto de guarda-redes de manga comprida", fr: "Ensemble gardien manches longues", it: "Completo da portiere a maniche lunghe" },
  "conjunto de camiseta y pantalon corto": { es: "Conjunto de camiseta y pantalón corto", en: "Shirt and shorts kit", pt: "Conjunto de camisa e calção", fr: "Ensemble maillot et short", it: "Completo maglia e pantaloncini" },
  "conjunto de camiseta y pantalon pantalon corto": { es: "Conjunto de camiseta y pantalón corto", en: "Shirt and shorts kit", pt: "Conjunto de camisa e calção", fr: "Ensemble maillot et short", it: "Completo maglia e pantaloncini" },
  "conjunto de camiseta, pantalon corto y calcetas": { es: "Conjunto de camiseta, pantalón corto y calcetines", en: "Shirt, shorts and socks kit", pt: "Conjunto de camisa, calção e meias", fr: "Ensemble maillot, short et chaussettes", it: "Completo maglia, pantaloncini e calzettoni" },
  "conjunto de camiseta, pantalon y medias de portero": { es: "Conjunto completo de portero", en: "Full goalkeeper kit", pt: "Conjunto completo de guarda-redes", fr: "Ensemble complet gardien", it: "Completo integrale da portiere" },
  "conjunto de polo y pantalon pantalon corto": { es: "Conjunto de polo y pantalón corto", en: "Polo and shorts kit", pt: "Conjunto de polo e calção", fr: "Ensemble polo et short", it: "Completo polo e pantaloncini" },
  "conjunto de portero": { es: "Conjunto de portero", en: "Goalkeeper kit", pt: "Conjunto de guarda-redes", fr: "Ensemble gardien", it: "Completo da portiere" },
  "conjunto de traje de bano para mujer": { es: "Conjunto de baño de mujer", en: "Women's swim set", pt: "Conjunto de banho de mulher", fr: "Ensemble de bain femme", it: "Completo da bagno da donna" },
  "conjunto de trajes de bano": { es: "Conjunto de baño", en: "Swim set", pt: "Conjunto de banho", fr: "Ensemble de bain", it: "Completo da bagno" },
  "conjunto guardian": { es: "Conjunto de portero", en: "Goalkeeper kit", pt: "Conjunto de guarda-redes", fr: "Ensemble gardien", it: "Completo da portiere" },
  "conjunto portero": { es: "Conjunto de portero", en: "Goalkeeper kit", pt: "Conjunto de guarda-redes", fr: "Ensemble gardien", it: "Completo da portiere" },
  "cono con agujeros": { es: "Cono con agujeros", en: "Cone with holes", pt: "Cone com furos", fr: "Cône à trous", it: "Cono forato" },
  "cono de accionamiento": { es: "Cono de entrenamiento", en: "Training cone", pt: "Cone de treino", fr: "Cône d'entraînement", it: "Cono da allenamento" },
  "cono de arrastre con asas": { es: "Cono de arrastre con asas", en: "Drag cone with handles", pt: "Cone de arrasto com pegas", fr: "Cône de traction avec poignées", it: "Cono da trascinamento con maniglie" },
  "cono de entrenamiento": { es: "Cono de entrenamiento", en: "Training cone", pt: "Cone de treino", fr: "Cône d'entraînement", it: "Cono da allenamento" },
  "cono de entrenamiento con agujeros": { es: "Cono de entrenamiento con agujeros", en: "Training cone with holes", pt: "Cone de treino com furos", fr: "Cône d'entraînement à trous", it: "Cono da allenamento forato" },
  "cono de entrenamiento del platillo": { es: "Cono plano de entrenamiento", en: "Saucer training cone", pt: "Cone chato de treino", fr: "Cône soucoupe d'entraînement", it: "Cono piatto da allenamento" },
  "cono de entrenamiento semirrigido": { es: "Cono de entrenamiento semirrígido", en: "Semi-rigid training cone", pt: "Cone de treino semirrígido", fr: "Cône d'entraînement semi-rigide", it: "Cono da allenamento semirigido" },
  "conos de entrenamiento suaves mini": { es: "Mini conos blandos", en: "Mini soft cones", pt: "Mini cones flexíveis", fr: "Mini cônes souples", it: "Mini coni morbidi" },
  "cortavientos": { es: "Cortavientos", en: "Windbreaker", pt: "Corta-vento", fr: "Coupe-vent", it: "Giacca antivento" },
  "corto": { es: "Pantalón corto", en: "Shorts", pt: "Calção", fr: "Short", it: "Pantaloncini" },
  "coupe-vent": { es: "Cortavientos", en: "Windbreaker", pt: "Corta-vento", fr: "Coupe-vent", it: "Giacca antivento" },
  "coussin de balle": { es: "Cojín para balón", en: "Ball cushion", pt: "Almofada para bola", fr: "Coussin de ballon", it: "Cuscino per pallone" },
  "cuissard": { es: "Malla corta", en: "Compression shorts", pt: "Calções de compressão", fr: "Cuissard", it: "Pantaloncini a compressione" },
  "disco de marcado": { es: "Disco de marcaje", en: "Marking disc", pt: "Disco de marcação", fr: "Disque de marquage", it: "Disco di marcatura" },
  "disque de marquage": { es: "Disco de marcaje", en: "Marking disc", pt: "Disco de marcação", fr: "Disque de marquage", it: "Disco di marcatura" },
  "ensemble gardien": { es: "Conjunto de portero", en: "Goalkeeper kit", pt: "Conjunto de guarda-redes", fr: "Ensemble gardien", it: "Completo da portiere" },
  "ensemble gardien de but": { es: "Conjunto de portero", en: "Goalkeeper kit", pt: "Conjunto de guarda-redes", fr: "Ensemble gardien de but", it: "Completo da portiere" },
  "ensemble gardien de but maillot manches longues et short": { es: "Conjunto de portero de manga larga", en: "Long-sleeve goalkeeper kit", pt: "Conjunto de guarda-redes de manga comprida", fr: "Ensemble gardien manches longues", it: "Completo da portiere a maniche lunghe" },
  "ensemble maillot et short": { es: "Conjunto de camiseta y pantalón corto", en: "Shirt and shorts kit", pt: "Conjunto de camisa e calção", fr: "Ensemble maillot et short", it: "Completo maglia e pantaloncini" },
  "ensemble t-shirt et short": { es: "Conjunto de camiseta y pantalón corto", en: "T-shirt and shorts kit", pt: "Conjunto de t-shirt e calção", fr: "Ensemble t-shirt et short", it: "Completo t-shirt e pantaloncini" },
  "equipo de entrenamiento": { es: "Equipo de entrenamiento", en: "Training equipment", pt: "Equipamento de treino", fr: "Matériel d'entraînement", it: "Attrezzatura da allenamento" },
  "escala ritmica": { es: "Escalera de agilidad", en: "Agility ladder", pt: "Escada de agilidade", fr: "Échelle de rythme", it: "Scala per agilità" },
  "espinilleras": { es: "Espinilleras", en: "Shin guards", pt: "Caneleiras", fr: "Protège-tibias", it: "Parastinchi" },
  "futbol formativo": { es: "Fútbol base", en: "Youth football", pt: "Futebol de formação", fr: "Football des jeunes", it: "Calcio giovanile" },
  "gants de gardien": { es: "Guantes de portero", en: "Goalkeeper gloves", pt: "Luvas de guarda-redes", fr: "Gants de gardien", it: "Guanti da portiere" },
  "guantes de portero": { es: "Guantes de portero", en: "Goalkeeper gloves", pt: "Luvas de guarda-redes", fr: "Gants de gardien", it: "Guanti da portiere" },
  "haut d'entrainement 1/4 zip": { es: "Top de entrenamiento con cremallera 1/4", en: "Quarter-zip training top", pt: "Top de treino com fecho 1/4", fr: "Haut d'entraînement 1/4 zip", it: "Top da allenamento con zip 1/4" },
  "hinchador para hinchar balones": { es: "Hinchador de balones", en: "Ball pump", pt: "Bomba para bolas", fr: "Pompe à ballon", it: "Pompa per palloni" },
  "implantes por unidad": { es: "Disco de marcaje suelto", en: "Single marking disc", pt: "Disco de marcação avulso", fr: "Plot de marquage à l'unité", it: "Disco di marcatura singolo" },
  "implants a l'unite": { es: "Disco de marcaje suelto", en: "Single marking disc", pt: "Disco de marcação avulso", fr: "Plot de marquage à l'unité", it: "Disco di marcatura singolo" },
  "kit": { es: "Kit", en: "Kit", pt: "Kit", fr: "Kit", it: "Kit" },
  "kit de 25 implantes de marcapasos": { es: "Kit de 25 discos de marcaje", en: "Kit of 25 marking discs", pt: "Kit de 25 discos de marcação", fr: "Kit de 25 plots de marquage", it: "Kit da 25 dischi di marcatura" },
  "legging": { es: "Mallas", en: "Leggings", pt: "Leggings", fr: "Legging", it: "Leggings" },
  "lo de 5 chasubles numeroteees de 11 a 15": { es: "Lote de 5 petos numerados del 11 al 15", en: "Set of 5 training bibs numbered 11 to 15", pt: "Conjunto de 5 coletes numerados de 11 a 15", fr: "Lot de 5 chasubles numérotés de 11 à 15", it: "Set di 5 casacche numerate da 11 a 15" },
  "lo de 5 chasubles numeroteees de 16 a 20": { es: "Lote de 5 petos numerados del 16 al 20", en: "Set of 5 training bibs numbered 16 to 20", pt: "Conjunto de 5 coletes numerados de 16 a 20", fr: "Lot de 5 chasubles numérotés de 16 à 20", it: "Set di 5 casacche numerate da 16 a 20" },
  "lot de 5 chasubles numerotees de 11 a 15": { es: "Lote de 5 petos numerados del 11 al 15", en: "Set of 5 training bibs numbered 11 to 15", pt: "Conjunto de 5 coletes numerados de 11 a 15", fr: "Lot de 5 chasubles numérotés de 11 à 15", it: "Set di 5 casacche numerate da 11 a 15" },
  "lot de 5 chasubles numerotees de 16 a 20": { es: "Lote de 5 petos numerados del 16 al 20", en: "Set of 5 training bibs numbered 16 to 20", pt: "Conjunto de 5 coletes numerados de 16 a 20", fr: "Lot de 5 chasubles numérotés de 16 à 20", it: "Set di 5 casacche numerate da 16 a 20" },
  "lot de 5 chasubles numerotes de 11 a 15": { es: "Lote de 5 petos numerados del 11 al 15", en: "Set of 5 training bibs numbered 11 to 15", pt: "Conjunto de 5 coletes numerados de 11 a 15", fr: "Lot de 5 chasubles numérotés de 11 à 15", it: "Set di 5 casacche numerate da 11 a 15" },
  "lot de 5 chasubles numerotes de 16 a 20": { es: "Lote de 5 petos numerados del 16 al 20", en: "Set of 5 training bibs numbered 16 to 20", pt: "Conjunto de 5 coletes numerados de 16 a 20", fr: "Lot de 5 chasubles numérotés de 16 à 20", it: "Set di 5 casacche numerate da 16 a 20" },
  "lot de 5 chasubles numerotes du 11 a 15": { es: "Lote de 5 petos numerados del 11 al 15", en: "Set of 5 training bibs numbered 11 to 15", pt: "Conjunto de 5 coletes numerados de 11 a 15", fr: "Lot de 5 chasubles numérotés de 11 à 15", it: "Set di 5 casacche numerate da 11 a 15" },
  "lot de 5 chasubles numerotes du 16 a 20": { es: "Lote de 5 petos numerados del 16 al 20", en: "Set of 5 training bibs numbered 16 to 20", pt: "Conjunto de 5 coletes numerados de 16 a 20", fr: "Lot de 5 chasubles numérotés de 16 à 20", it: "Set di 5 casacche numerate da 16 a 20" },
  "lot de 5 chasubles numerotes du 16 au 20": { es: "Lote de 5 petos numerados del 16 al 20", en: "Set of 5 training bibs numbered 16 to 20", pt: "Conjunto de 5 coletes numerados de 16 a 20", fr: "Lot de 5 chasubles numérotés de 16 à 20", it: "Set di 5 casacche numerate da 16 a 20" },
  "lot de 6 chaussettes": { es: "Pack de 6 pares de calcetines", en: "Pack of 6 socks", pt: "Pack de 6 meias", fr: "Lot de 6 chaussettes", it: "Confezione da 6 calzettoni" },
  "lote de 5 petos numerados del 1 al 5": { es: "Lote de 5 petos numerados del 1 al 5", en: "Set of 5 training bibs numbered 1 to 5", pt: "Conjunto de 5 coletes numerados de 1 a 5", fr: "Lot de 5 chasubles numérotés de 1 à 5", it: "Set di 5 casacche numerate da 1 a 5" },
  "lote de 5 petos numerados del 11 al 15": { es: "Lote de 5 petos numerados del 11 al 15", en: "Set of 5 training bibs numbered 11 to 15", pt: "Conjunto de 5 coletes numerados de 11 a 15", fr: "Lot de 5 chasubles numérotés de 11 à 15", it: "Set di 5 casacche numerate da 11 a 15" },
  "lote de 5 petos numerados del 16 al 20": { es: "Lote de 5 petos numerados del 16 al 20", en: "Set of 5 training bibs numbered 16 to 20", pt: "Conjunto de 5 coletes numerados de 16 a 20", fr: "Lot de 5 chasubles numérotés de 16 à 20", it: "Set di 5 casacche numerate da 16 a 20" },
  "lote de 5 petos numerados del 6 al 10": { es: "Lote de 5 petos numerados del 6 al 10", en: "Set of 5 training bibs numbered 6 to 10", pt: "Conjunto de 5 coletes numerados de 6 a 10", fr: "Lot de 5 chasubles numérotés de 6 à 10", it: "Set di 5 casacche numerate da 6 a 10" },
  "lote de 6 petos": { es: "Lote de 6 petos", en: "Set of 6 training bibs", pt: "Conjunto de 6 coletes", fr: "Lot de 6 chasubles", it: "Set di 6 casacche" },
  "maillot": { es: "Camiseta", en: "Shirt", pt: "Camisa", fr: "Maillot", it: "Maglia" },
  "maillot de compression": { es: "Camiseta de compresión", en: "Compression shirt", pt: "Camisa de compressão", fr: "Maillot de compression", it: "Maglia a compressione" },
  "malla": { es: "Mallas", en: "Leggings", pt: "Leggings", fr: "Legging", it: "Leggings" },
  "mallas": { es: "Mallas", en: "Leggings", pt: "Leggings", fr: "Legging", it: "Leggings" },
  "mallas cortas": { es: "Mallas cortas", en: "Short leggings", pt: "Leggings curtos", fr: "Legging court", it: "Leggings corti" },
  "manchon jambe": { es: "Manguito de pierna", en: "Leg sleeve", pt: "Manguito de perna", fr: "Manchon de jambe", it: "Manicotto per gamba" },
  "mango de la bomba": { es: "Mango de hinchador", en: "Pump handle", pt: "Punho de bomba", fr: "Poignée de pompe", it: "Impugnatura per pompa" },
  "manguito para pierna": { es: "Manguito de pierna", en: "Leg sleeve", pt: "Manguito de perna", fr: "Manchon de jambe", it: "Manicotto per gamba" },
  "manguitos para pierna": { es: "Manguitos de pierna", en: "Leg sleeves", pt: "Manguitos de perna", fr: "Manchons de jambe", it: "Manicotti per gamba" },
  "marcadores": { es: "Conos de marcaje", en: "Markers", pt: "Marcadores", fr: "Marqueurs", it: "Marcatori" },
  "marqueurs": { es: "Conos de marcaje", en: "Markers", pt: "Marcadores", fr: "Marqueurs", it: "Marcatori" },
  "material de entrenamiento": { es: "Material de entrenamiento", en: "Training equipment", pt: "Material de treino", fr: "Matériel d'entraînement", it: "Materiale da allenamento" },
  "material de entrenamiento para manos": { es: "Material de entrenamiento de manos", en: "Hand training equipment", pt: "Material de treino de mãos", fr: "Matériel d'entraînement des mains", it: "Materiale da allenamento per le mani" },
  "materiel d'entrainement": { es: "Equipo de entrenamiento", en: "Training equipment", pt: "Equipamento de treino", fr: "Matériel d'entraînement", it: "Attrezzatura da allenamento" },
  "materiel d'entrainement pour les mains": { es: "Material de entrenamiento de manos", en: "Hand training equipment", pt: "Material de treino de mãos", fr: "Matériel d'entraînement des mains", it: "Materiale da allenamento per le mani" },
  "medias": { es: "Medias", en: "Socks", pt: "Meias", fr: "Chaussettes", it: "Calzettoni" },
  "medias sin pies": { es: "Medias sin pie", en: "Footless socks", pt: "Meias sem pé", fr: "Chaussettes sans pieds", it: "Calzettoni senza piede" },
  "mini banda de resistencia": { es: "Mini banda de resistencia", en: "Mini resistance band", pt: "Mini banda de resistência", fr: "Mini bande de résistance", it: "Mini banda di resistenza" },
  "mini bande de resistance": { es: "Mini banda de resistencia", en: "Mini resistance band", pt: "Mini banda de resistência", fr: "Mini bande de résistance", it: "Mini banda di resistenza" },
  "mochila": { es: "Mochila", en: "Backpack", pt: "Mochila", fr: "Sac à dos", it: "Zaino" },
  "multi-bande de resistance": { es: "Banda elástica múltiple", en: "Multi-loop resistance band", pt: "Banda elástica múltipla", fr: "Multi-bande de résistance", it: "Banda elastica multipla" },
  "pack de 6 calcetines de futbol": { es: "Pack de 6 pares de calcetines de fútbol", en: "Pack of 6 football socks", pt: "Pack de 6 meias de futebol", fr: "Lot de 6 chaussettes de football", it: "Confezione da 6 calzettoni da calcio" },
  "paires de chaussettes": { es: "Pares de calcetines", en: "Pairs of socks", pt: "Pares de meias", fr: "Paires de chaussettes", it: "Paia di calzettoni" },
  "pantalon": { es: "Pantalón", en: "Trousers", pt: "Calças", fr: "Pantalon", it: "Pantaloni" },
  "pantalon corto": { es: "Pantalón corto", en: "Shorts", pt: "Calção", fr: "Short", it: "Pantaloncini" },
  "pantalon corto de compresion": { es: "Pantalón corto de compresión", en: "Compression shorts", pt: "Calção de compressão", fr: "Short de compression", it: "Pantaloncini a compressione" },
  "pantalon corto de entrenamiento": { es: "Pantalón corto de entrenamiento", en: "Training shorts", pt: "Calção de treino", fr: "Short d'entraînement", it: "Pantaloncini da allenamento" },
  "pantalon corto de portero": { es: "Pantalón corto de portero", en: "Goalkeeper shorts", pt: "Calção de guarda-redes", fr: "Short de gardien", it: "Pantaloncini da portiere" },
  "pantalon corto largo": { es: "Pantalón corto largo", en: "Long shorts", pt: "Calção comprido", fr: "Short long", it: "Pantaloncini lunghi" },
  "pantalon corto partido": { es: "Pantalón corto de partido", en: "Match shorts", pt: "Calção de jogo", fr: "Short de match", it: "Pantaloncini da partita" },
  "pantalon corto portero": { es: "Pantalón corto de portero", en: "Goalkeeper shorts", pt: "Calção de guarda-redes", fr: "Short de gardien", it: "Pantaloncini da portiere" },
  "pantalon de chandal": { es: "Pantalón de chándal", en: "Tracksuit bottoms", pt: "Calças de fato de treino", fr: "Pantalon de survêtement", it: "Pantaloni della tuta" },
  "pantalon de entrenamiento": { es: "Pantalón de entrenamiento", en: "Training trousers", pt: "Calças de treino", fr: "Pantalon d'entraînement", it: "Pantaloni da allenamento" },
  "pantalon largo": { es: "Pantalón largo", en: "Long trousers", pt: "Calças compridas", fr: "Pantalon long", it: "Pantaloni lunghi" },
  "pantalon largo de portero": { es: "Pantalón largo de portero", en: "Goalkeeper trousers", pt: "Calças de guarda-redes", fr: "Pantalon de gardien", it: "Pantaloni da portiere" },
  "pantalon de calentamiento": { es: "Pantalón de calentamiento", en: "Warm-up trousers", pt: "Calças de aquecimento", fr: "Pantalon d'échauffement", it: "Pantaloni da riscaldamento" },
  "sudadera de entrenamiento": { es: "Sudadera de entrenamiento", en: "Training sweatshirt", pt: "Sweatshirt de treino", fr: "Sweat d'entraînement", it: "Felpa da allenamento" },
  "chubasquero de entrenamiento": { es: "Chubasquero de entrenamiento", en: "Training rain jacket", pt: "Corta-vento de treino", fr: "Coupe-vent d'entraînement", it: "Giacca antipioggia da allenamento" },
  "chandal": { es: "Chándal", en: "Tracksuit", pt: "Fato de treino", fr: "Survêtement", it: "Tuta" },
  "pantalon de presentacion": { es: "Pantalón de presentación", en: "Presentation trousers", pt: "Calças de apresentação", fr: "Pantalon de présentation", it: "Pantaloni da presentazione" },
  "pantalon de survetement": { es: "Pantalón de chándal", en: "Tracksuit bottoms", pt: "Calças de fato de treino", fr: "Pantalon de survêtement", it: "Pantaloni della tuta" },
  "pantalones cortos": { es: "Pantalón corto", en: "Shorts", pt: "Calção", fr: "Short", it: "Pantaloncini" },
  "pantalones cortos con micro rayas": { es: "Pantalón corto de microrayas", en: "Micro-stripe shorts", pt: "Calção de micro-riscas", fr: "Short micro-rayures", it: "Pantaloncini a micro righe" },
  "paquete de 10 conos de entrenamiento redondos": { es: "Pack de 10 conos redondos", en: "Pack of 10 round cones", pt: "Pack de 10 cones redondos", fr: "Lot de 10 cônes ronds", it: "Confezione da 10 coni tondi" },
  "paquete de 5 balones": { es: "Pack de 5 balones", en: "Pack of 5 balls", pt: "Pack de 5 bolas", fr: "Lot de 5 ballons", it: "Confezione da 5 palloni" },
  "parka": { es: "Parka", en: "Parka", pt: "Parka", fr: "Parka", it: "Parka" },
  "peto": { es: "Peto", en: "Training bib", pt: "Colete de treino", fr: "Chasuble", it: "Casacca" },
  "peto de malla": { es: "Peto de malla", en: "Mesh training bib", pt: "Colete de treino em rede", fr: "Chasuble en mesh", it: "Casacca in rete" },
  "peto numerado del 11 al 15": { es: "Peto numerado del 11 al 15", en: "Training bib numbered 11 to 15", pt: "Colete numerado de 11 a 15", fr: "Chasuble numéroté de 11 à 15", it: "Casacca numerata da 11 a 15" },
  "peto numerado del 16 al 20": { es: "Peto numerado del 16 al 20", en: "Training bib numbered 16 to 20", pt: "Colete numerado de 16 a 20", fr: "Chasuble numéroté de 16 à 20", it: "Casacca numerata da 16 a 20" },
  "peto reversible": { es: "Peto reversible", en: "Reversible training bib", pt: "Colete de treino reversível", fr: "Chasuble réversible", it: "Casacca reversibile" },
  "petos": { es: "Petos", en: "Training bibs", pt: "Coletes de treino", fr: "Chasubles", it: "Casacche" },
  "plumifero": { es: "Plumífero", en: "Padded jacket", pt: "Casaco acolchoado", fr: "Doudoune", it: "Piumino" },
  "plumifero largo": { es: "Plumífero largo", en: "Long padded jacket", pt: "Casaco acolchoado comprido", fr: "Doudoune longue", it: "Piumino lungo" },
  "polo": { es: "Polo", en: "Polo shirt", pt: "Polo", fr: "Polo", it: "Polo" },
  "porteria de futbol": { es: "Portería de fútbol", en: "Football goal", pt: "Baliza de futebol", fr: "But de football", it: "Porta da calcio" },
  "protege-tibias": { es: "Espinilleras", en: "Shin guards", pt: "Caneleiras", fr: "Protège-tibias", it: "Parastinchi" },
  "puno": { es: "Muñequera", en: "Wristband", pt: "Punho", fr: "Poignet", it: "Polsino" },
  "red": { es: "Red", en: "Net", pt: "Rede", fr: "Filet", it: "Rete" },
  "red de futbol": { es: "Red de fútbol", en: "Football net", pt: "Rede de futebol", fr: "Filet de football", it: "Rete da calcio" },
  "redes": { es: "Redes", en: "Nets", pt: "Redes", fr: "Filets", it: "Reti" },
  "resistencia elastica": { es: "Banda elástica", en: "Resistance band", pt: "Banda elástica", fr: "Bande élastique", it: "Banda elastica" },
  "sac a dos": { es: "Mochila", en: "Backpack", pt: "Mochila", fr: "Sac à dos", it: "Zaino" },
  "sac de sport": { es: "Bolsa de deporte", en: "Sports bag", pt: "Saco de desporto", fr: "Sac de sport", it: "Borsa sportiva" },
  "seto antilesion": { es: "Valla blanda de entrenamiento", en: "Soft training hurdle", pt: "Barreira macia de treino", fr: "Haie souple d'entraînement", it: "Ostacolo morbido da allenamento" },
  "short": { es: "Pantalón corto", en: "Shorts", pt: "Calção", fr: "Short", it: "Pantaloncini" },
  "short de partido confort": { es: "Pantalón corto de partido confort", en: "Comfort match shorts", pt: "Calção de jogo confort", fr: "Short de match confort", it: "Pantaloncini da partita comfort" },
  "short micro-stripe": { es: "Pantalón corto de microrayas", en: "Micro-stripe shorts", pt: "Calção de micro-riscas", fr: "Short micro-rayures", it: "Pantaloncini a micro righe" },
  "short slippe": { es: "Pantalón corto slip", en: "Brief shorts", pt: "Calção slip", fr: "Short slippé", it: "Pantaloncini slip" },
  "silbato": { es: "Silbato", en: "Whistle", pt: "Apito", fr: "Sifflet", it: "Fischietto" },
  "silbato con cuerda": { es: "Silbato con cuerda", en: "Whistle with lanyard", pt: "Apito com cordão", fr: "Sifflet avec cordon", it: "Fischietto con cordino" },
  "silbato de zorro": { es: "Silbato Fox", en: "Fox whistle", pt: "Apito Fox", fr: "Sifflet Fox", it: "Fischietto Fox" },
  "sudadera": { es: "Sudadera", en: "Sweatshirt", pt: "Sweatshirt", fr: "Sweatshirt", it: "Felpa" },
  "sudadera con capucha": { es: "Sudadera con capucha", en: "Hoodie", pt: "Sweat com capuz", fr: "Sweat à capuche", it: "Felpa con cappuccio" },
  "sudadera con capucha y cremallera": { es: "Sudadera con capucha y cremallera", en: "Zip hoodie", pt: "Sweat com capuz e fecho", fr: "Sweat à capuche zippé", it: "Felpa con cappuccio e zip" },
  "sudadera de cuello redondo": { es: "Sudadera de cuello redondo", en: "Crew-neck sweatshirt", pt: "Sweatshirt de gola redonda", fr: "Sweatshirt col rond", it: "Felpa girocollo" },
  "sudadera de entrenamiento con cremallera 1/4": { es: "Sudadera de entrenamiento con cremallera 1/4", en: "Quarter-zip training sweatshirt", pt: "Sweatshirt de treino com fecho 1/4", fr: "Sweatshirt d'entraînement 1/4 zip", it: "Felpa da allenamento con zip 1/4" },
  "sudor": { es: "Sudadera", en: "Sweatshirt", pt: "Sweatshirt", fr: "Sweatshirt", it: "Felpa" },
  "sweat": { es: "Sudadera", en: "Sweatshirt", pt: "Sweatshirt", fr: "Sweatshirt", it: "Felpa" },
  "sweat a capuche": { es: "Sudadera con capucha", en: "Hoodie", pt: "Sweat com capuz", fr: "Sweat à capuche", it: "Felpa con cappuccio" },
  "sweatshirt": { es: "Sudadera", en: "Sweatshirt", pt: "Sweatshirt", fr: "Sweatshirt", it: "Felpa" },
  "sweatshirt 1/4 zip": { es: "Sudadera con cremallera 1/4", en: "Quarter-zip sweatshirt", pt: "Sweatshirt com fecho 1/4", fr: "Sweatshirt 1/4 zip", it: "Felpa con zip 1/4" },
  "sweatshirt a capuche": { es: "Sudadera con capucha", en: "Hoodie", pt: "Sweat com capuz", fr: "Sweat à capuche", it: "Felpa con cappuccio" },
  "sweatshirt a capuche zippe": { es: "Sudadera con capucha y cremallera", en: "Zip hoodie", pt: "Sweat com capuz e fecho", fr: "Sweat à capuche zippé", it: "Felpa con cappuccio e zip" },
  "t-shirt": { es: "Camiseta", en: "T-shirt", pt: "T-shirt", fr: "T-shirt", it: "T-shirt" },
  "t-shirt manches longues": { es: "Camiseta de manga larga", en: "Long-sleeve t-shirt", pt: "T-shirt de manga comprida", fr: "T-shirt manches longues", it: "T-shirt a maniche lunghe" },
  "top de entrenamiento con 1/4 de cremallera": { es: "Top de entrenamiento con cremallera 1/4", en: "Quarter-zip training top", pt: "Top de treino com fecho 1/4", fr: "Haut d'entraînement 1/4 zip", it: "Top da allenamento con zip 1/4" },
  "veste": { es: "Chaqueta", en: "Jacket", pt: "Casaco", fr: "Veste", it: "Giacca" },
  "veste de presentation": { es: "Chaqueta de presentación", en: "Presentation jacket", pt: "Casaco de apresentação", fr: "Veste de présentation", it: "Giacca da presentazione" },
  "veste de survetement": { es: "Chaqueta de chándal", en: "Track jacket", pt: "Casaco de fato de treino", fr: "Veste de survêtement", it: "Giacca della tuta" },
  "veste de survetement zippee": { es: "Chaqueta de chándal con cremallera", en: "Zip track jacket", pt: "Casaco de fato de treino com fecho", fr: "Veste de survêtement zippée", it: "Giacca della tuta con zip" },
  "veste impermeable": { es: "Chaqueta impermeable", en: "Waterproof jacket", pt: "Casaco impermeável", fr: "Veste imperméable", it: "Giacca impermeabile" },
  "maillot de ciclismo": { es: "Camiseta", en: "Shirt", pt: "Camisa", fr: "Maillot", it: "Maglia" },
  "camiseta de ciclismo": { es: "Camiseta", en: "Shirt", pt: "Camisa", fr: "Maillot", it: "Maglia" },
  "camisa": { es: "Camiseta", en: "Shirt", pt: "Camisa", fr: "Maillot", it: "Maglia" },
  "jersey": { es: "Camiseta", en: "Shirt", pt: "Camisa", fr: "Maillot", it: "Maglia" },
  "camiseta de futbol": { es: "Camiseta", en: "Shirt", pt: "Camisa", fr: "Maillot", it: "Maglia" },
  "camiseta vintage": { es: "Camiseta vintage", en: "Vintage shirt", pt: "Camisa vintage", fr: "Maillot vintage", it: "Maglia vintage" },
  "maillot de ciclismo de rayas": { es: "Camiseta a rayas", en: "Striped shirt", pt: "Camisa às riscas", fr: "Maillot à rayures", it: "Maglia a righe" },
};

// Modificadores que van pegados al final del prefijo.
const SUFFIXES: Record<string, Record<HubLocale, string>> = {
  "para bebes": { es: "de bebé", en: "Baby", pt: "de bebê", fr: "bébé", it: "per neonati" },
  "nino": { es: "infantil", en: "Kids'", pt: "para criança", fr: "enfant", it: "per bambini" },
  "sin cordones": { es: "sin cordones", en: "laceless", pt: "sem cadarços", fr: "sans lacets", it: "senza lacci" },
  "a capuche": { es: "con capucha", en: "Hooded", pt: "com capuz", fr: "à capuche", it: "con cappuccio" },
  "a rayas": { es: "a rayas", en: "Striped", pt: "às riscas", fr: "à rayures", it: "a righe" },
  "a rayures": { es: "a rayas", en: "Striped", pt: "às riscas", fr: "à rayures", it: "a righe" },
  "arbitre": { es: "de árbitro", en: "Referee", pt: "de árbitro", fr: "d'arbitre", it: "da arbitro" },
  "avec poids": { es: "con peso", en: "Weighted", pt: "com peso", fr: "avec poids", it: "con peso" },
  "con capucha": { es: "con capucha", en: "Hooded", pt: "com capuz", fr: "à capuche", it: "con cappuccio" },
  "con peso": { es: "con peso", en: "Weighted", pt: "com peso", fr: "avec poids", it: "con peso" },
  "d'entrainement": { es: "de entrenamiento", en: "Training", pt: "de treino", fr: "d'entraînement", it: "da allenamento" },
  "de algodon": { es: "de algodón", en: "Cotton", pt: "de algodão", fr: "en coton", it: "in cotone" },
  "de arbitro": { es: "de árbitro", en: "Referee", pt: "de árbitro", fr: "d'arbitre", it: "da arbitro" },
  "de compresion": { es: "de compresión", en: "Compression", pt: "de compressão", fr: "de compression", it: "a compressione" },
  "de compression": { es: "de compresión", en: "Compression", pt: "de compressão", fr: "de compression", it: "a compressione" },
  "de entrenamiento": { es: "de entrenamiento", en: "Training", pt: "de treino", fr: "d'entraînement", it: "da allenamento" },
  "de football": { es: "de fútbol", en: "Football", pt: "de futebol", fr: "de football", it: "da calcio" },
  "de futbol": { es: "de fútbol", en: "Football", pt: "de futebol", fr: "de football", it: "da calcio" },
  "de gardien": { es: "de portero", en: "Goalkeeper", pt: "de guarda-redes", fr: "de gardien", it: "da portiere" },
  "de malla": { es: "de malla", en: "Mesh", pt: "em rede", fr: "en mesh", it: "in rete" },
  "de mujer": { es: "de mujer", en: "women's", pt: "de mulher", fr: "femme", it: "da donna" },
  "de portero": { es: "de portero", en: "Goalkeeper", pt: "de guarda-redes", fr: "de gardien", it: "da portiere" },
  "en mesh": { es: "de malla", en: "Mesh", pt: "em rede", fr: "en mesh", it: "in rete" },
  "enfant": { es: "infantil", en: "Kids'", pt: "para criança", fr: "enfant", it: "per bambini" },
  "femme": { es: "de mujer", en: "women's", pt: "de mulher", fr: "femme", it: "da donna" },
  "fluo": { es: "fluorescente", en: "Fluorescent", pt: "fluorescente", fr: "fluo", it: "fluorescente" },
  "fluorescente": { es: "fluorescente", en: "Fluorescent", pt: "fluorescente", fr: "fluo", it: "fluorescente" },
  "mujer": { es: "de mujer", en: "women's", pt: "de mulher", fr: "femme", it: "da donna" },
  "para mujer": { es: "de mujer", en: "women's", pt: "de mulher", fr: "femme", it: "da donna" },
  "para ninos": { es: "infantil", en: "Kids'", pt: "para criança", fr: "enfant", it: "per bambini" },
  "reversible": { es: "reversible", en: "Reversible", pt: "reversível", fr: "réversible", it: "reversibile" },
  "manga larga": { es: "de manga larga", en: "Long-sleeve", pt: "de manga comprida", fr: "manches longues", it: "a maniche lunghe" },
  "de manga larga": { es: "de manga larga", en: "Long-sleeve", pt: "de manga comprida", fr: "manches longues", it: "a maniche lunghe" },
  "de mangas largas": { es: "de manga larga", en: "Long-sleeve", pt: "de manga comprida", fr: "manches longues", it: "a maniche lunghe" },
  "manches longues": { es: "de manga larga", en: "Long-sleeve", pt: "de manga comprida", fr: "manches longues", it: "a maniche lunghe" },
  "ml": { es: "de manga larga", en: "Long-sleeve", pt: "de manga comprida", fr: "manches longues", it: "a maniche lunghe" },
  "de manga corta": { es: "de manga corta", en: "Short-sleeve", pt: "de manga curta", fr: "manches courtes", it: "a maniche corte" },
  "manches courtes": { es: "de manga corta", en: "Short-sleeve", pt: "de manga curta", fr: "manches courtes", it: "a maniche corte" },
  "gardien": { es: "de portero", en: "Goalkeeper", pt: "de guarda-redes", fr: "de gardien", it: "da portiere" },
  "gardien de but": { es: "de portero", en: "Goalkeeper", pt: "de guarda-redes", fr: "de gardien", it: "da portiere" },
  "pour gardien": { es: "de portero", en: "Goalkeeper", pt: "de guarda-redes", fr: "de gardien", it: "da portiere" },
  "portero": { es: "de portero", en: "Goalkeeper", pt: "de guarda-redes", fr: "de gardien", it: "da portiere" },
  "d'arbitre": { es: "de árbitro", en: "Referee", pt: "de árbitro", fr: "d'arbitre", it: "da arbitro" },
  "training": { es: "de entrenamiento", en: "Training", pt: "de treino", fr: "d'entraînement", it: "da allenamento" },
  "eco": { es: "ecológica", en: "Eco", pt: "ecológica", fr: "éco", it: "ecologica" },
  "de rayas": { es: "a rayas", en: "Striped", pt: "às riscas", fr: "à rayures", it: "a righe" },
  "para mujeres": { es: "de mujer", en: "women's", pt: "de mulher", fr: "femme", it: "da donna" },
  "con 1/4 de cremallera": { es: "con 1/4 de cremallera", en: "Quarter-zip", pt: "com fecho 1/4", fr: "1/4 zip", it: "con zip 1/4" },
  "con media cremallera": { es: "con media cremallera", en: "Half-zip", pt: "com meio fecho", fr: "demi-zip", it: "con mezza zip" },
  "de media cremallera": { es: "con media cremallera", en: "Half-zip", pt: "com meio fecho", fr: "demi-zip", it: "con mezza zip" },
};

// Los 29 valores de color que existen en el catálogo.
const COLOURS: Record<string, Record<HubLocale, string>> = {
  "amarillo": { es: "Amarillo", en: "Yellow", pt: "Amarelo", fr: "Jaune", it: "Giallo" },
  "argente": { es: "Plateado", en: "Silver", pt: "Prateado", fr: "Argenté", it: "Argento" },
  "azul": { es: "Azul", en: "Blue", pt: "Azul", fr: "Bleu", it: "Blu" },
  "beige": { es: "Beige", en: "Beige", pt: "Bege", fr: "Beige", it: "Beige" },
  "blanc": { es: "Blanco", en: "White", pt: "Branco", fr: "Blanc", it: "Bianco" },
  "blanco": { es: "Blanco", en: "White", pt: "Branco", fr: "Blanc", it: "Bianco" },
  "blau": { es: "Azul", en: "Blue", pt: "Azul", fr: "Bleu", it: "Blu" },
  "bleu": { es: "Azul", en: "Blue", pt: "Azul", fr: "Bleu", it: "Blu" },
  "dore": { es: "Dorado", en: "Gold", pt: "Dourado", fr: "Doré", it: "Oro" },
  "gris": { es: "Gris", en: "Grey", pt: "Cinzento", fr: "Gris", it: "Grigio" },
  "jaune": { es: "Amarillo", en: "Yellow", pt: "Amarelo", fr: "Jaune", it: "Giallo" },
  "marron": { es: "Marrón", en: "Brown", pt: "Castanho", fr: "Marron", it: "Marrone" },
  "multicolor": { es: "Multicolor", en: "Multicolour", pt: "Multicor", fr: "Multicolore", it: "Multicolore" },
  "multicolore": { es: "Multicolor", en: "Multicolour", pt: "Multicor", fr: "Multicolore", it: "Multicolore" },
  "naranja": { es: "Naranja", en: "Orange", pt: "Laranja", fr: "Orange", it: "Arancione" },
  "negro": { es: "Negro", en: "Black", pt: "Preto", fr: "Noir", it: "Nero" },
  "noir": { es: "Negro", en: "Black", pt: "Preto", fr: "Noir", it: "Nero" },
  "orange": { es: "Naranja", en: "Orange", pt: "Laranja", fr: "Orange", it: "Arancione" },
  "plata": { es: "Plateado", en: "Silver", pt: "Prateado", fr: "Argenté", it: "Argento" },
  "rojo": { es: "Rojo", en: "Red", pt: "Vermelho", fr: "Rouge", it: "Rosso" },
  "rosa": { es: "Rosa", en: "Pink", pt: "Rosa", fr: "Rose", it: "Rosa" },
  "rose": { es: "Rosa", en: "Pink", pt: "Rosa", fr: "Rose", it: "Rosa" },
  "rouge": { es: "Rojo", en: "Red", pt: "Vermelho", fr: "Rouge", it: "Rosso" },
  "turquoise": { es: "Turquesa", en: "Turquoise", pt: "Turquesa", fr: "Turquoise", it: "Turchese" },
  "verde": { es: "Verde", en: "Green", pt: "Verde", fr: "Vert", it: "Verde" },
  "vert": { es: "Verde", en: "Green", pt: "Verde", fr: "Vert", it: "Verde" },
  "violeta": { es: "Violeta", en: "Purple", pt: "Roxo", fr: "Violet", it: "Viola" },
  "violet": { es: "Violeta", en: "Purple", pt: "Roxo", fr: "Violet", it: "Viola" },
  "weiss": { es: "Blanco", en: "White", pt: "Branco", fr: "Blanc", it: "Bianco" },
};

function norm(s: string): string {
  return s
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/\s+/g, " ")
    .trim();
}

// Del más largo al más corto: quedarse con el primero que encaje hace que
// "de mujer" pierda contra "mujer" y el resto ya no sea un término
// conocido ("pantalon corto de"). Costó 2 puntos de cobertura al
// escribirlo al revés.
const SUFFIX_KEYS = Object.keys(SUFFIXES).sort((a, b) => b.length - a.length);

/** Pela modificadores del final hasta dar con un término conocido:
 *  "chaleco reversible de malla" = "chaleco" + "reversible" + "de malla".
 *  Pelar uno solo dejaba sin traducir todo lo que lleva dos (visto en la
 *  primera versión publicada). Tope de 3 para no quedarse dando vueltas. */
function composed(key: string, locale: HubLocale): string | undefined {
  const found: string[] = [];
  let rest = key;
  for (let depth = 0; depth < 3; depth += 1) {
    const suffix = SUFFIX_KEYS.find((s) => rest.endsWith(` ${s}`));
    if (!suffix) return undefined;
    found.unshift(SUFFIXES[suffix][locale]);
    rest = rest.slice(0, -suffix.length - 1);
    const base = TERMS[rest]?.[locale];
    if (!base) continue;
    // En inglés los modificadores van delante ("Women's shorts"), en el
    // resto detrás ("Pantalón corto de mujer").
    if (locale !== "en") return `${base} ${found.join(" ")}`;
    const mods = found.map((m, i) =>
      i === 0 ? `${m.charAt(0).toUpperCase()}${m.slice(1)}` : `${m.charAt(0).toLowerCase()}${m.slice(1)}`,
    );
    return `${mods.join(" ")} ${base.charAt(0).toLowerCase()}${base.slice(1)}`;
  }
  return undefined;
}

export function localizeGearColour(colour: string, locale: HubLocale): string {
  return COLOURS[norm(colour)]?.[locale] ?? colour;
}

// PlanetFoot titula en francés corrido ("Ensemble Maillot Short AC Milan
// Entraînement Homme 2026/27 Gris Foncé"), sin la forma "tipo marca modelo -
// color" del resto: va palabra por palabra, de la frase más larga a la más
// corta. Es TODO lo que ve en ropa y casi todo en balones quien entra desde
// Argentina (2026-12-23).
const FRENCH_TITLE = /^(Mini Ballon|Ballon|Ensemble|Survêtement) /;
const FRENCH: [RegExp, Record<Exclude<HubLocale, "fr">, string>][] = [
  [/(?<!\p{L})(?:Ballon de beach soccer en néoprène)(?!\p{L})/gu, { es: "Balón de playa de neopreno", en: "Neoprene beach soccer ball", pt: "Bola de praia de neoprene", it: "Pallone da beach soccer in neoprene" }],
  [/(?<!\p{L})(?:Mini Ballon)(?!\p{L})/gu, { es: "Minibalón", en: "Mini ball", pt: "Minibola", it: "Minipallone" }],
  [/(?<!\p{L})(?:Ballon)(?!\p{L})/gu, { es: "Balón", en: "Ball", pt: "Bola", it: "Pallone" }],
  [/(?<!\p{L})(?:Ensemble Maillot Short)(?!\p{L})/gu, { es: "Conjunto de camiseta y pantalón corto", en: "Shirt and shorts set", pt: "Conjunto de camisa e shorts", it: "Completo maglia e pantaloncini" }],
  [/(?<!\p{L})(?:Ensemble)(?!\p{L})/gu, { es: "Conjunto", en: "Set", pt: "Conjunto", it: "Completo" }],
  [/(?<!\p{L})(?:Survêtement Entier)(?!\p{L})/gu, { es: "Chándal completo", en: "Full tracksuit", pt: "Agasalho completo", it: "Tuta completa" }],
  [/(?<!\p{L})(?:Haut \+ Pantalon)(?!\p{L})/gu, { es: "parte de arriba + pantalón", en: "top + pants", pt: "parte de cima + calça", it: "sopra + pantaloni" }],
  [/(?<!\p{L})(?:Veste \+ Pantalon)(?!\p{L})/gu, { es: "chaqueta + pantalón", en: "jacket + pants", pt: "jaqueta + calça", it: "giacca + pantaloni" }],
  [/\(\s*Ligue des champions\s*\)\s*/gu, { es: "", en: "", pt: "", it: "" }],
  [/(?<!\p{L})(?:Coupe du Monde)(?!\p{L})/gu, { es: "Mundial", en: "World Cup", pt: "Copa do Mundo", it: "Mondiali" }],
  [/(?<!\p{L})(?:Entraînement)(?!\p{L})/gu, { es: "de entrenamiento", en: "training", pt: "de treino", it: "da allenamento" }],
  [/(?<!\p{L})(?:Homme)(?!\p{L})/gu, { es: "hombre", en: "men", pt: "masculino", it: "uomo" }],
  [/(?<!\p{L})(?:Extérieur)(?!\p{L})/gu, { es: "segunda equipación", en: "away", pt: "reserva", it: "trasferta" }],
  [/(?<!\p{L})(?:Domicile)(?!\p{L})/gu, { es: "primera equipación", en: "home", pt: "titular", it: "casa" }],
  [/(?<!\p{L})(?:Taille)(?!\p{L})/gu, { es: "talla", en: "size", pt: "tamanho", it: "taglia" }],
  [/(?<!\p{L})(?:Hologramme)(?!\p{L})/gu, { es: "Holograma", en: "Hologram", pt: "Holograma", it: "Ologramma" }],
  [/(?<!\p{L})(?:100 Ans)(?!\p{L})/gu, { es: "100 años", en: "100 years", pt: "100 anos", it: "100 anni" }],
  [/(?<!\p{L})(?:Algérie)(?!\p{L})/gu, { es: "Argelia", en: "Algeria", pt: "Argélia", it: "Algeria" }],
  [/(?<!\p{L})(?:Italie)(?!\p{L})/gu, { es: "Italia", en: "Italy", pt: "Itália", it: "Italia" }],
  [/(?<!\p{L})(?:Jamaïque)(?!\p{L})/gu, { es: "Jamaica", en: "Jamaica", pt: "Jamaica", it: "Giamaica" }],
  [/(?<!\p{L})(?:Mexique)(?!\p{L})/gu, { es: "México", en: "Mexico", pt: "México", it: "Messico" }],
  [/(?<!\p{L})(?:France)(?!\p{L})/gu, { es: "Francia", en: "France", pt: "França", it: "Francia" }],
  [/(?<!\p{L})(?:Barcelone)(?!\p{L})/gu, { es: "Barcelona", en: "Barcelona", pt: "Barcelona", it: "Barcellona" }],
  [/(?<!\p{L})(?:Bleu Marine)(?!\p{L})/gu, { es: "azul marino", en: "navy", pt: "azul-marinho", it: "blu navy" }],
  [/(?<!\p{L})(?:Bleu Roi|Bleu Royal)(?!\p{L})/gu, { es: "azul real", en: "royal blue", pt: "azul royal", it: "blu royal" }],
  [/(?<!\p{L})(?:Bleu Clair)(?!\p{L})/gu, { es: "azul claro", en: "light blue", pt: "azul-claro", it: "azzurro" }],
  [/(?<!\p{L})(?:Bleu Glacé)(?!\p{L})/gu, { es: "azul hielo", en: "ice blue", pt: "azul gelo", it: "blu ghiaccio" }],
  [/(?<!\p{L})(?:Bleu Ciel)(?!\p{L})/gu, { es: "celeste", en: "sky blue", pt: "azul-celeste", it: "celeste" }],
  [/(?<!\p{L})(?:Bleu Lavande)(?!\p{L})/gu, { es: "azul lavanda", en: "lavender blue", pt: "azul lavanda", it: "blu lavanda" }],
  [/(?<!\p{L})(?:Gris Foncé)(?!\p{L})/gu, { es: "gris oscuro", en: "dark grey", pt: "cinza-escuro", it: "grigio scuro" }],
  [/(?<!\p{L})(?:Bleu)(?!\p{L})/gu, { es: "azul", en: "blue", pt: "azul", it: "blu" }],
  [/(?<!\p{L})(?:Noir)(?!\p{L})/gu, { es: "negro", en: "black", pt: "preto", it: "nero" }],
  [/(?<!\p{L})(?:Blanc)(?!\p{L})/gu, { es: "blanco", en: "white", pt: "branco", it: "bianco" }],
  [/(?<!\p{L})(?:Rouge)(?!\p{L})/gu, { es: "rojo", en: "red", pt: "vermelho", it: "rosso" }],
  [/(?<!\p{L})(?:Jaune)(?!\p{L})/gu, { es: "amarillo", en: "yellow", pt: "amarelo", it: "giallo" }],
  [/(?<!\p{L})(?:Vert)(?!\p{L})/gu, { es: "verde", en: "green", pt: "verde", it: "verde" }],
  [/(?<!\p{L})(?:Gris)(?!\p{L})/gu, { es: "gris", en: "grey", pt: "cinza", it: "grigio" }],
  [/(?<!\p{L})(?:Rose)(?!\p{L})/gu, { es: "rosa", en: "pink", pt: "rosa", it: "rosa" }],
  [/(?<!\p{L})(?:Marron)(?!\p{L})/gu, { es: "marrón", en: "brown", pt: "marrom", it: "marrone" }],
  [/(?<!\p{L})(?:Doré|Or)(?!\p{L})/gu, { es: "dorado", en: "gold", pt: "dourado", it: "oro" }],
  [/(?<!\p{L})(?:Orange)(?!\p{L})/gu, { es: "naranja", en: "orange", pt: "laranja", it: "arancione" }],
  [/(?<!\p{L})(?:Beige)(?!\p{L})/gu, { es: "beige", en: "beige", pt: "bege", it: "beige" }],
];

function frenchTitle(title: string, locale: HubLocale): string {
  if (locale === "fr" || !FRENCH_TITLE.test(title)) return title;
  return FRENCH.reduce((t, [re, w]) => t.replace(re, w[locale]), title).replace(/\s+/g, " ").trim();
}

/** Nombre que se ve: las botas en /es van con el de la tienda, que ya está en español. */
export const shownModel = (item: { brand: string; model: string }, isBoot: boolean, locale: HubLocale) =>
  isBoot ? (locale === "es" ? item.model : (bootTitle(item.model, locale) ?? localizeGearModel(item.model, item.brand, locale))) : localizeGearModel(item.model, item.brand, locale);

/** Traduce el sustantivo inicial y el color final; deja marca y modelo
 *  intactos. Si el prefijo no está en el glosario devuelve el título tal
 *  cual -- mejor el texto real del comercio que una traducción a medias. */
export function localizeGearModel(
  model: string,
  brand: string,
  locale: HubLocale,
): string {
  let rest = model;
  let tail = "";
  const cut = model.lastIndexOf(" - ");
  if (cut > 0) {
    // "Negro (IM9968)": código de fabricante que distingue colorways (mine_gear.disambiguate_models).
    const [, colour, code = ""] = model.slice(cut + 3).match(/^(.*?)( \([^()]+\))?$/) ?? [];
    const t = COLOURS[norm(colour)]?.[locale];
    if (t) {
      rest = model.slice(0, cut);
      tail = ` - ${t}${code}`;
    }
  }
  const at = norm(rest).indexOf(norm(brand));
  if (!brand || at <= 0) return frenchTitle(rest, locale) + tail;
  // El prefijo se mide sobre el texto normalizado, que puede tener otra
  // longitud que el original (acentos compuestos), así que se recorta por
  // cantidad de palabras, no por índice de carácter.
  const words = rest.trim().split(/\s+/);
  const prefixWords = norm(rest).slice(0, at).trim().split(/\s+/).length;
  const head = words.slice(0, prefixWords).join(" ");
  const after = words.slice(prefixWords).join(" ");
  const key = norm(head);
  const out = TERMS[key]?.[locale] ?? composed(key, locale);
  if (!out) return frenchTitle(rest, locale) + tail;
  return `${out}${after ? ` ${after}` : ""}${tail}`;
}
