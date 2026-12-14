import csv, os, re, sys, json
from collections import defaultdict
from manual_exclusions import is_manually_excluded

TEAM_PATTERNS = {
    "udechile": r"universidad de chile|\bu\.? de chile\b",
    "sportrecife": r"sport (club )?recife|\bsport recife\b",
    "almirantebrown": r"almirante brown",
    # Real collision found 2026-08-19 (eBay full mine): "Club Almagro"'s
    # bare-word pattern also matches "San Lorenzo de Almagro" (San Lorenzo's
    # full formal name, itself already tracked separately as "sanlorenzo")
    # -- confirmed by photo, a "JERSEY CLUB ATLÉTICO SAN LORENZO DE ALMAGRO
    # Home 26" eBay listing showed San Lorenzo's real red/blue-stripe crest
    # (CASLA), not Almagro's own light-blue/black kit. Same class as the
    # Independiente homonym fix below -- excluded via negative lookahead.
    "almagro": r"\balmagro\b(?!\s+de\b)(?<!san lorenzo de almagro)",
    # No hay una sola tienda de referencia (a diferencia de Independiente
    # Avellaneda/Santa Fe/Medellín) que aclare qué "Gimnasia" es en cada
    # publicación -- ambos patrones son especificos a lo único encontrado
    # hasta ahora (Mystery Shirt Club, 2026-08-10). Si aparece una camiseta
    # de Gimnasia y Esgrima La Plata (u otra "Gimnasia" distinta a Jujuy),
    # necesita su propio TeamKey, no reusar este.
    "gimnasiajujuy": r"club atl[eé]tico gimnasia|gimnasia.*jujuy|jujuy.*gimnasia",
    "leicester": r"leicester city|\bleicester\b",
    "watford": r"\bwatford\b",
    "southampton": r"\bsouthampton\b",
    "norwich": r"norwich city|\bnorwich\b",
    "blackburn": r"blackburn rovers|\bblackburn\b",
    "millwall": r"\bmillwall\b",
    "reading": r"\breading\b",
    "swansea": r"swansea city|\bswansea\b",
    "westbrom": r"west bromwich albion|\bwest brom\b|\bwba\b",
    "huddersfield": r"huddersfield town|\bhuddersfield\b",
    "mkdons": r"\bmk dons\b",
    "hibernian": r"\bhibernian\b|\bhibs\b",
    "hansarostock": r"hansa rostock",
    "charlton": r"charlton athletic|\bcharlton\b",
    "birminghamcity": r"birmingham city",
    "prestonnorthend": r"preston north end|\bpreston\b",
    "peterboroughunited": r"peterborough united",
    "rotherhamunited": r"rotherham united",
    "hartlepool": r"\bhartlepool\b",
    "cheltenhamtown": r"cheltenham town",
    "wycombe": r"wycombe wanderers|\bwycombe\b",
    "airdrie": r"\bairdrie\b|airdrieonians",
    "anderlecht": r"\banderlecht\b",
    "clubbrugge": r"club brugge|club bruges|club brujas",
    "beerschot": r"\bbeerschot\b",
    "adodenhaag": r"ado den haag",
    "heerenveen": r"\bheerenveen\b",
    "fcmagdeburg": r"fc magdeburg",
    "hannover96": r"hannover 96",
    "hertaberlin": r"hertha berlin|hertha bsc",
    "holsteinkiel": r"holstein kiel|holsten kiel",
    "fcingolstadt": r"fc ingolstadt",
    "vflbochum": r"vfl bochum",
    "vfraalen": r"vfr aalen",
    "ssvjahnregensburg": r"ssv jahn regensburg|jahn regensburg",
    "palermo": r"\bpalermo\b|\bpalerme\b",
    "perugia": r"\bperugia\b",
    "bari": r"\bbari\b",
    "reggina": r"\breggina\b",
    "adanaspor": r"\badanaspor\b",
    "bursaspor": r"\bbursaspor\b",
    "samsunspor": r"\bsamsunspor\b",
    "dinamozagreb": r"dinamo zagreb",
    "spartaprague": r"sparta prague|sparta pra[gç]a|sparta de praga|sparta praha",
    "rubinkazan": r"rubin kazan",
    "laspalmas": r"\blas palmas\b",
    "numancia": r"\bnumancia\b",
    "tenerife": r"\btenerife\b",
    "shakhtar": r"shakhtar donetsk",
    "alhilal": r"\bal[ -]hilal\b",
    "kaizerchiefs": r"kaizer chiefs",
    "heartsofoak": r"hearts of oak",
    "kashimaantlers": r"kashima antlers",
    "urawareds": r"urawa red diamonds",
    "yokohamafmarinos": r"yokohama f\.?\s?marinos",
    "jefunited": r"jef united",
    "jubiloiwata": r"j[uú]bilo iwata",
    "kawasakifrontale": r"kawasak[ie] frontale",
    "omiyaardija": r"omiya ardija",
    "cerezoosaka": r"cerezo osaka",
    "shimizuspulse": r"shimi[sz]u s-?pulse",
    "zweigenkanazawa": r"zweigen kanazawa",
    "thespagunma": r"thespakusatsu gunma",
    "grullamorioka": r"grulla morioka",
    "clubtijuana": r"club tijuana",
    "doradossinaloa": r"dorados de sinaloa",
    "leonesnegros": r"leones negros",
    "tampicomadero": r"tampico madero",
    "athleticoparanaense": r"athletico paranaense|athl[eé]tico paranaense",
    "santiagowanderers": r"santiago wanderers",
    "forwardmadison": r"forward madison",
    "oaklandroots": r"oakland roots|oakland soul",
    "lasvegaslights": r"las vegas lights",
    "elpasolocomotive": r"el paso locomotive",
    "greenvilletriumph": r"greenville triumph",
    "sportingkc": r"sporting kansas city",
    "unionomaha": r"union omaha",
    "valourfc": r"valour fc",
    "botswana": r"\bbotswana\b",
    "cuba": r"\bcuba\b",
    "cambodia": r"\bcambodia\b",
    "gambia": r"\bgambia\b",
    "guadeloupe": r"\bguadeloupe\b",
    "latvia": r"\blatvia\b",
    "luxembourg": r"\bluxembourg\b",
    "malta": r"\bmalta\b",
    "montserrat": r"\bmontserrat\b",
    "myanmar": r"\bmyanmar\b",
    "keralablasters": r"kerala blasters",
    "northeastunited": r"north\s?east united",
    "fcbasel": r"\bfc basel\b|\bfc basilea\b",
    "brescia": r"\bbrescia\b",
    "lechiagdansk": r"lechia gdansk|lechia gda[nń]sk",
    "manisaspor": r"\bmanisaspor\b",
    "chanthaburi": r"\bchanthaburi\b",
    "kurdistan": r"\bkurdistan\b",
    "kristiansundbk": r"kristiansund bk",
    "muangloeiutd": r"muang loei united",
    "biratnagarcity": r"biratnagar city",
    "hashtagunited": r"hashtag united",
    "nakhonratchasima": r"nakhonratchasima",
    "belarus": r"\bbelarus\b|\bbielorrusia\b",
    "aekathens": r"aek athens",
    "aberdeen": r"aberdeen f\.?c\.?",
    "stlouiscity": r"st\.? louis city",
    "pumasunam": r"pumas unam",
    "venezia": r"venezia fc|\bvenezia\b",
    "curacao": r"cura[cç]ao",
    "northerncyprus": r"chipre del norte|northern cyprus",
    "acsavoia": r"ac savoia",
    "sanjoseearthquakes": r"san jose earthquakes|earthquakes de san jos[ée]",
    "alittihad": r"al[ -]ittihad",
    "orlandopirates": r"orlando pirates",
    "ipswichtown": r"ipswich town",
    "atleticonacional": r"atl[eé]tico nacional",
    "bahia": r"esporte clube bahia|\bec bahia\b|\bbahia\b",
    "munich1860": r"munich 1860|1860 munich",
    "stokecity": r"stoke city",
    "orangecounty": r"orange county",
    "nashvillesc": r"nashville sc",
    "minnesotaunited": r"minnesota united",
    "burnley": r"\bburnley\b",
    "heidenheim": r"heidenheim",
    "auxerre": r"\bauxerre\b",
    "angers": r"\bangers\b",
    "lehavre": r"le havre",
    "parisfc": r"\bparis fc\b",
    "cagliari": r"\bcagliari\b",
    "cremonese": r"\bcremonese\b",
    "hellasverona": r"hellas verona",
    "lecce": r"\blecce\b",
    "parmacalcio": r"\bparma\b|\bparme\b",
    "pisa": r"\bpisa\b",
    "sassuolo": r"\bsassuolo\b",
    "nurnberg": r"1\.?\s*fc\s*n[uü]rnberg",
    "schalke04": r"schalke\s*0?4\b|fc schalke",
    "paraguay": r"\bparaguay\b",
    "bolivia": r"\bbolivia\b|\bbol[ií]via\b",
    "canada": r"\bcanad[aá]\b",
    "honduras": r"\bhonduras\b",
    "elsalvador": r"\bel salvador\b",
    "guatemala": r"\bguatemala\b",
    "trinidadytobago": r"trinidad (y|and|e) tobago",
    "romania": r"\brumania\b|\bromania\b|\brom[eê]nia\b",
    "chequia": r"\bchequia\b|czech republic|rep[uú]blica tcheca|rep[uú]blica checa|\bczechia\b|^(?!.*\brepublic\b).*\bczech\b",
    "eslovaquia": r"\beslovaquia\b|\bslovakia\b|\beslov[aá]quia\b",
    "eslovenia": r"\beslovenia\b|\bslovenia\b|\beslov[eê]nia\b",
    "finlandia": r"\bfinlandia\b|\bfinland\b|\bfinl[aâ]ndia\b",
    "bosnia": r"\bbosnia\b",
    "albania": r"\balbania\b|\balb[aâ]nia\b|\balbanie\b",
    "georgia": r"\bgeorgia\b|\bge[oó]rgia\b",
    "macedoniadelnorte": r"macedonia del norte|north macedonia|maced[oô]nia do norte",
    "israel": r"\bisrael\b",
    "bulgaria": r"\bbulgaria\b|\bbulg[aá]ria\b",
    "iraq": r"\birak\b|\biraq\b|\biraque\b",
    "uzbekistan": r"uzbekist[aá]n|uzbekistan|uzbequist[aã]o",
    "jordania": r"\bjordania\b|\bjordan\b|\bjord[aâ]nia\b",
    "india": r"\bindia\b|\b[ií]ndia\b",
    "indonesia": r"\bindonesia\b|\bindon[eé]sia\b",
    "vietnam": r"\bvietnam\b|\bviet nam\b|\bvietn[aã]\b",
    "tailandia": r"\btailandia\b|\bthailand\b|\btail[aâ]ndia\b",
    "mali": r"\bmal[ií]\b",
    "burkinafaso": r"burkina faso",
    "caboverde": r"cabo verde|cape verde",
    "zambia": r"\bzambia\b|\bz[aâ]mbia\b",
    "gabon": r"\bgab[oó]n\b|\bgabon\b|\bgab[aã]o\b",
    "argentina": r"argentina|\bargentine\b|la albiceleste",
    "brasil": r"\bbrasil\b|\bbrazil\b|\bbr[ée]sil\b",
    "espana": r"\bespaña\b|\bespana\b|\bespanha\b|\bspain\b|\bespagne\b|^(?!.*\bchile\b).*\bla roja\b",
    "francia": r"\bfrancia\b|\bfrance\b|\bfrança\b|\bles bleus\b",
    "alemania": r"\balemania\b|\bgermany\b|\ballemagne\b|\balemanha\b|\bdeutschland\b",
    "italia": r"\bitalia\b|\bitaly\b|\bitalie\b|\bit[aá]lia\b",
    "inglaterra": r"\binglaterra\b|\bengland\b|\bangleterre\b|\bthree lions\b",
    "portugal": r"(?<!sporting )(?<!clube de )\bportugal\b",
    "uruguay": r"\buruguay\b|\bla celeste\b",
    "colombia": r"\bcolombia\b|\bcolômbia\b|\bcolombie\b",
    "paisesbajos": r"países bajos|paises bajos|países baixos|paises baixos|\bnetherlands\b|\bholanda\b|\bholland\b|pays-bas",
    "croacia": r"\bcroacia\b|\bcroatia\b|\bcroatie\b|\bcro[aá]cia\b",
    "realmadrid": r"real madrid|los blancos",
    "boca": r"boca juniors|\bboca\b",
    "manutd": r"manchester united|man utd|man\. utd|red devils",
    "barcelona": r"\bbarcelona\b|\bbarça\b|\bbarca\b|\bfc barcelona\b|\bbarcelone\b|\bblaugrana\b",
    "liverpool": r"\bliverpool\b",
    "bayern": r"bayern(?! leverkusen)",
    "psg": r"\bpsg\b|paris saint-germain|paris saint germain|\bparisians\b",
    "juventus": r"juventus|turin black",
    "riverplate": r"river plate",
    "chelsea": r"\bchelsea\b|\bwest london blue\b",
    # "Independiente" alone is Club Atlético Independiente (Avellaneda,
    # Argentina) -- but several other real clubs across Latam share the
    # exact same name/prefix (found by hand via a batch of eBay retro
    # picks: Independiente Santa Fe and Independiente Medellín/DIM in
    # Colombia, Independiente del Valle in Ecuador, Independiente
    # Rivadavia and Independiente de Chivilcoy elsewhere in Argentina).
    # Exclude those explicitly rather than matching the bare word.
    "independiente": r"independiente(?!\s*(santa\s*fe|medell[ií]n|del\s*valle|rivadavia|de\s*chivilcoy))",
    "como": r"como 1907|como f\.?c\.?\s*1907|\bcomofootball\b",
    "arsenal": r"\barsenal\b|\bgunners\b",
    "astonvilla": r"aston villa",
    "bournemouth": r"\bbournemouth\b",
    "brentford": r"\bbrentford\b",
    "brighton": r"\bbrighton\b",
    "crystalpalace": r"crystal palace",
    "everton": r"\beverton\b",
    "fulham": r"\bfulham\b",
    "leeds": r"leeds united",
    "mancity": r"manchester city|\bman city\b|\bmcfc\b",
    "newcastle": r"newcastle",
    "nottinghamforest": r"nottingham forest",
    "sunderland": r"\bsunderland\b",
    "tottenham": r"tottenham",
    "westham": r"west ham",
    "wolves": r"wolverhampton|\bwolves\b",
    "atleticomadrid": r"atl[eé]tico de madrid|atl[eé]tico madrid|\bcholo\b|\batl\.? madrid\b",
    "athleticbilbao": r"athletic (club|bilbao)",
    "realsociedad": r"real sociedad",
    "realbetis": r"real betis|betis balompi[eé]",
    "villarreal": r"\bvillarreal\b",
    "valencia": r"valencia cf|valencia c\.f|valence cf|valence c\.f|\bvalencia\b",
    # "Sevilla Atlético" is Sevilla FC's reserve team -- a real, separate
    # club with its own (different) crest, not the first team. Found
    # 2026-08-11 (DeporteOutlet/Sportspar): a "primera equipación" pick
    # under this key was actually Atlético's kit, confirmed by photo (crest
    # doesn't match Sevilla FC's real badge). No separate TeamKey for the
    # reserve team, so same call as the India/Zambia domestic-club class in
    # the README -- excluded, not mislabeled.
    "sevilla": r"\bsevilla\b(?! atl[eé]tico)|\bseville\b",
    "celtavigo": r"celta de vigo|celta vigo",
    "girona": r"\bgirona\b|\bgfc\b",
    "osasuna": r"\bosasuna\b",
    "rayovallecano": r"rayo vallecano",
    "getafe": r"\bgetafe\b",
    "mallorca": r"\bmallorca\b",
    "alaves": r"alav[eé]s",
    "espanyol": r"\bespanyol\b",
    "levante": r"\blevante\b",
    "elche": r"\belche\b",
    "realoviedo": r"real oviedo",
    "intermilan": r"\binter (de )?mil[aá]n\b|internazionale",
    "acmilan": r"\b(ac )?mil[aá]n\b|\bacm\b",
    "napoli": r"\bnapoli\b",
    # Bug found 2026-08-10: bare "roma" alone matched "Lazio Roma" titles
    # (some stores' own naming just appends the city, "Lazio [de] Roma",
    # for their Lazio listings) as if they were AS Roma products -- real
    # Lazio jerseys (Mizuno, S.S. Lazio crest) ended up wrongly filed
    # under both clubs. Excluding "lazio" keeps the bare-word convenience
    # for genuine standalone "Roma" mentions.
    "roma": r"\bas roma\b|(?<!lazio )\broma\b",
    "lazio": r"\blazio\b",
    "atalanta": r"\batalanta\b",
    "fiorentina": r"\bfiorentina\b",
    "bologna": r"\bbologna\b|\bbologne\b|\bbolonia\b",
    "torino": r"\btorino\b",
    "udinese": r"\budinese\b",
    "dortmund": r"borussia dortmund|\bbvb\b|\byellow wall\b",
    "rbleipzig": r"rb\s?leipzig|red\s?bull leipzig",
    "leverkusen": r"bayer (04 )?leverkusen|bayern leverkusen",
    "frankfurt": r"eintracht frankfurt|eintracht francfort|eintracht fr[aá]ncfort",
    "gladbach": r"m[oö]nchengladbach|borussia mgb",
    "stuttgart": r"vfb stuttgart",
    "wolfsburg": r"wolfsburg",
    "marseille": r"marseille|\bom\b|\bmarsella\b",
    "monaco": r"\bm[oó]naco\b",
    "lyon": r"\blyon\b|olympique lyonnais|\blyonnes\b",
    "lille": r"\blille\b|\blosc\b",
    "nice": r"\bnice\b",
    "rennes": r"\brennes\b|\brennais\b|\bsrfc\b",
    "werderbremen": r"werder (de )?bremen|werder de br[êe]me",
    "freiburg": r"\bfreiburg\b",
    "unionberlin": r"uni[oó]n berl[ií]n",
    "mainz": r"\bmainz\b",
    "augsburg": r"\baugsburg\b",
    "hoffenheim": r"\bhoffenheim\b",
    "koln": r"\bk[oö]ln\b|\bkoeln\b|fc cologne",
    "hamburg": r"hamburger sv|\bhsv\b",
    "lens": r"\blens\b",
    "strasbourg": r"strasbourg|estrasburgo",
    "toulouse": r"\btoulouse\b",
    "nantes": r"\bnantes\b",
    "brest": r"\bbrest\b",
    "reims": r"\breims\b",
    "belgica": r"\bb[eé]lgica\b|\bbelgium\b|\bbelgique\b",
    "dinamarca": r"\bdinamarca\b|\bdenmark\b|\bdanemark\b",
    "suiza": r"\bsuiza\b|\bswitzerland\b|\bsuisse\b|\bsu[ií]ça\b",
    "polonia": r"\bpolonia\b|\bpoland\b|\bpologne\b|\bpol[oô]nia\b",
    "gales": r"\bgales\b|\bwales\b|\bpays de galles\b",
    "escocia": r"\bescocia\b|\bscotland\b|\b[eé]cosse\b|\besc[oó]cia\b",
    "suecia": r"\bsuecia\b|\bsweden\b|\bsu[eè]de\b|\bsu[eé]cia\b|\bblagult\b",
    "noruega": r"\bnoruega\b|\bnorway\b|\bnorv[eè]ge\b|\bl[øo]vene\b",
    "turquia": r"\bturqu[ií]a\b|\bturkey\b|\bturquie\b",
    "ecuador": r"\becuador\b|\b[eé]quateur\b",
    # El club va ANTES que la seleccion: "Universidad de Chile" contiene \bchile\b y
    # adidas CL (2026-10-07) lo metia como si fuera la camiseta de Chile.
    "chile": r"\bchile\b|\bchili\b|\bchilena\b",
    "peru": r"\bper[uú]\b|\bp[ée]rou\b|\bperuana\b",
    "mexico": r"\bm[eé]xico\b|\bmexico\b|\bmexique\b|\bel tri\b",
    "estadosunidos": r"\bestados unidos\b|\busa\b|\bunited states\b|\b[eé]tats-unis\b|\buswnt\b|\busmnt\b|\bstars and stripes\b",
    "japon": r"\bjap[oó]n\b|\bjapan\b|\bjap[aã]o\b|\bsamurai blue\b",
    "coreadelsur": r"corea del sur|\bsouth korea\b|cor[eé]e du sud|\btaegeuk warriors\b",
    "marruecos": r"\bmarruecos\b|\bmorocco\b|\bmaroc\b",
    "senegal": r"\bsenegal\b|\bs[eé]n[eé]gal\b",
    "nigeria": r"\bnigeria\b|\bnig[eé]ria\b",
    "arabiasaudita": r"arabia saudita|saudi arabia|arabie saoudite|arabia saud[ií]|ar[áa]bia saudita|ar[áa]bi saudita",
    "australia": r"\baustralia\b|\baustr[aá]lia\b|\baustralie\b",
    "ucrania": r"\bucrania\b|\bukraine\b|\bucr[aâ]nia\b",
    "flamengo": r"\bflamengo\b",
    "palmeiras": r"\bpalmeiras\b",
    "corinthians": r"\bcorinthians\b",
    "saopaulo": r"s[aã]o paulo",
    "santos": r"\bsantos\b",
    "gremio": r"\bgr[eê]mio\b",
    "internacional": r"\binternacional\b|\bsc internacional\b",
    "penarol": r"pe[nñ]arol",
    "nacional": r"club nacional de football|nacional de montevideo",
    "colocolo": r"colo-?colo",
    "ajax": r"\bajax\b|\bgodenzonen\b",
    "psveindhoven": r"\bpsv\b",
    "feyenoord": r"\bfeyenoord\b",
    "porto": r"\bfc porto\b|\bporto\b",
    "benfica": r"\bbenfica\b",
    "sportingcp": r"sporting (cp|clube de portugal|lisbon|lisboa|portugal)",
    "braga": r"\bsc braga\b|\bbraga\b",
    "celtic": r"\bceltic\b",
    "rangers": r"(?<!queens park )\brangers\b",
    "intermiami": r"inter miami",
    "lagalaxy": r"\bla galaxy\b|\bl\.a\.?\s+galaxy\b",
    "portlandtimbers": r"\bportland timbers\b",
    "vancouverwhitecaps": r"vancouver whitecaps",
    "orlandocity": r"orlando city",
    "malaga": r"\bm[aá]laga\b",
    "leon": r"club le[oó]n\b",
    "olympiacos": r"olympiacos|olympiakos",
    "guinea": r"\bguinea\b(?! bissau| ecuatorial| bisáu)|\bguin[ée]e\b(?! bissau| équatoriale| equatoriale)|\bguin[ée]\b(?! bissau| equatorial)",
    "clubamerica": r"club am[eé]rica",
    "chivas": r"\bchivas\b|guadalajara",
    "cruzazul": r"cruz azul",
    "tigresuanl": r"\btigres\b",
    "monterrey": r"\bmonterrey\b",
    "racingclub": r"racing club",
    "sanlorenzo": r"san lorenzo",
    "velez": r"v[eé]lez sarsfield|v[eé]lez",
    "estudiantes": r"estudiantes de la plata",
    "cruzeiro": r"\bcruzeiro\b",
    "atleticomineiro": r"atl[eé]tico mineiro|\bgal[oo]\b",
    "botafogo": r"\bbotafogo\b",
    "vascodagama": r"vasco da gama",
    "fluminense": r"\bfluminense\b",
    "egipto": r"\begipto\b|\begypt\b|\b[eé]gypte\b",
    "ghana": r"\bghana\b",
    "argelia": r"\bargelia\b|\balgeria\b|\balg[eé]rie\b|\barg[eé]lia\b",
    "tunez": r"\bt[uú]nez\b|\btunisia\b|\btunisie\b",
    "camerun": r"camer[uú]n|\bcameroon\b|\bcameroun\b",
    "costamarfil": r"costa de marfil|ivory coast|c[oô]te d.ivoire",
    "austria": r"\baustria\b|\b[aá]ustria\b",
    "irlandadelnorte": r"irlanda del norte|irlanda do norte|northern ireland|irlande du nord",
    "irlanda": r"\birlanda\b|\bireland\b|\birlande\b",
    "islandia": r"\bislandia\b|\biceland\b|\bisland[eê]",
    "serbia": r"\bserbia\b|\bs[eé]rvia\b",
    "qatar": r"\bcatar\b|\bqatar\b",
    "iran": r"\bir[aá]n\b",
    "emiratosarabes": r"emiratos [aá]rabes|united arab emirates|[eé]mirats arabes|emirados [aá]rabes",
    "china": r"\bchina\b",
    "nuevazelanda": r"nueva zelanda|new zealand|nouvelle-z[eé]lande",
    "costarica": r"costa rica",
    "jamaica": r"\bjamaica\b|\bjama[iï]que\b",
    "panama": r"\bpanam[aá]\b",
    "sudafrica": r"\bsud[aá]frica\b|\bsouth africa\b|afrique du sud|[aá]frica do sul|\bbafana bafana\b",
    "grecia": r"\bgrecia\b|\bgreece\b|\bgr[eè]ce\b|\bgr[eé]cia\b",
    "haiti": r"\bhait[ií]\b|\bhaiti\b|\bha[iï]ti\b",
    "hungria": r"\bhungr[ií]a\b|\bhungary\b|\bhongrie\b|\bhungria\b",
    "rdcongo": r"\brd congo\b|\bdr congo\b|\bcongo rd\b",
    "venezuela": r"\bvenezuela\b|\bvinotinto\b",
    "fenerbahce": r"fenerbah[çc]e|fenerbache",
    "galatasaray": r"galatasaray",
    "besiktas": r"be[sş]ikta[sş]",
    "alnassr": r"al-nassr|al nassr|al nassar|\bknights of najd\b",
    "youngboys": r"young boys",
    "fccopenhagen": r"fc copenhag(ue|en|a)|f\.c\. copenhagen",
    "realvalladolid": r"real valladolid",
    "stpauli": r"st\.?\s*pauli|\bfcsp\b",
    "hullcity": r"hull city",
    "speziacalcio": r"spezia calcio|\bspezia\b",
    "fcmetz": r"\bfc metz\b|\bmetz\b",
    "asse": r"\basse\b|saint-[ée]tienne|st\.?\s+[ée]tienne",
    "guingamp": r"guingamp",
    "redstarfc": r"red star fc|red star ext[ée]rieur\b",
    "estunis": r"\bes tunis\b|esp[ée]rance.{0,3}tunis",
    "jskabylie": r"js kabylie",
    "versailles78": r"versailles 78",
    "kallithea": r"kallith[ée]a",
    "wydad": r"wydad",
    "seattlesounders": r"seattle sounders",
    "clermontfoot": r"clermont foot",
    "genoa": r"\bgenoa\b",
    "nycfc": r"new york city( fc)?",
    "nyredbulls": r"new york red bulls|red bull new york|red bull ny\b",
    "columbuscrew": r"columbus crew",
    "sandiegofc": r"san diego f\.?c\.?",
    "rbsalzburg": r"rb salzbur(g|go|gh|ourg)|red bull salzburg|rb salzbourg",
    "deportivo": r"deportivo (de )?la coru[ñn]a|deportivo la corogne",
    "partizanbelgrade": r"partizan belgrad",
    "redstarbelgrade": r"red star belgrade|roter stern belgrad|estrella roja de belgrado|crvena zvezda|étoile rouge de belgrade|etoile rouge de belgrade",
    "lafc": r"los angeles fc|\blafc\b",
    "cerclebrugge": r"cercle bruges|cercle brugge|cercle de brujas",
    "salernitana": r"\bsalernitana\b(\s+1919)?",
    # 2026-10-09: clubes de los feeds (Futbol Emotion sobre todo) sin equipo propio.
    "cadiz": r"\bc[aá]diz\b",
    "eibar": r"\beibar\b",
    "granada": r"\bgranada c\.?f\b|granada club de f[uú]tbol",
    "huesca": r"\bhuesca\b",
    "leganes": r"\blegan[eé]s\b",
    "realzaragoza": r"real zaragoza",
    "sportinggijon": r"sporting (de )?gij[oó]n|real sporting\b",
    "almeria": r"\bud almer[ií]a\b|\balmer[ií]a\b",
    "gimnastic": r"gimn[aà]stic|\bn[aà]stic\b",
    "monza": r"\bac monza\b|\bmonza\b",
    "sampdoria": r"sampdoria",
    "cesena": r"\bcesena\b",
    "lecco": r"\blecco\b",
    "piacenza": r"\bpiacenza\b",
    "arminiabielefeld": r"\barminia\b|\bbielefe?ld\b",
    "coventry": r"\bcoventry\b",
    "portsmouth": r"\bportsmouth\b",
    "wrexham": r"\bwrexham\b",
    "hearts": r"\bheart of midlothian\b|\bhearts\b(?! of oak)",
    "lorient": r"\blorient\b",
    "bastia": r"\bbastia\b",
    "dynamokyiv": r"d[iy]namo (de )?(kiev|kyiv|kiew)",
    "slaviaprague": r"slavia (de )?(praga|prague|praha)",
    "fczurich": r"\bfc z[uü]rich\b",
}

TYPE_PATTERNS = {
    # goalkeeper se chequea primero: títulos como "Maillot de portero
    # local" contienen "local" pero son de arquero, no de titular.
    "goalkeeper": r"portero|gardien|arquero|goal ?keeper|\bgk\b|meta\b|guarda-?redes|portiere|goleiro|torwart",
    # prematch se chequea antes que training: son productos distintos
    # (remera de calentamiento pre-partido vs. buzo/conjunto de
    # entrenamiento) aunque durante un tiempo compartieron el mismo
    # patrón -- eso generó productos duplicados (mismo team/season/type
    # real, tres ids distintos: "-training-", "-prematch-",
    # "-calentamiento-") que había que fusionar a mano. "calentamiento"
    # queda en training porque en la mayoría de las tiendas ES describe
    # la remera de calentamiento del conjunto de entrenamiento, no la
    # prenda que se usa el día del partido.
    # "prepartido": como la escribe Pro:Direct España ("Camiseta adidas
    # Originals Argentina 2026 Prepartido Segunda equipación"). Sin esto la
    # camiseta de calentamiento entraba como suplente, porque el título
    # también dice "Segunda equipación" (2026-09-29).
    "prematch": r"pr[eé].?-?match|prematch|pre.?partido|vor dem spiel",
    # training también se chequea antes que home/away/third: "Camiseta de
    # entrenamiento" no tiene un color titular/suplente definido, así que
    # si se la clasificara por esos patrones podría quedar mal etiquetada.
    "training": r"entrenamiento|\btraining\b|treino|calentamiento|calenta|\btrainings?\b|trainings-|\btrainings(?:shirt|trikot)|\bentreno\b|entra[iî]nement",
    # third va ANTES de home/away por el mismo motivo que goalkeeper va
    # primero, y es un bug que estuvo vivo hasta el 2026-09-28: FansJerseyHub
    # llama a la tercera equipación "Third Away" ("Leeds United Third Away
    # Soccer Jersey 2025/26"), y como away se evaluaba antes, 355 títulos de
    # ese feed entraban al catálogo como si fueran la suplente. Un título que
    # dice "third" es la tercera, aunque además diga "away".
    # fourth (2026-12-14, pedido del dueño): cuartas equipaciones (Man City x
    # C.P. Company, Inter, Porto, Rangers, Atalanta "4th Kit"). Antes no tenían
    # tipo y se descartaban. Va antes de third por la misma razón que third va
    # antes de away.
    "fourth": r"\bcuart[ao]\b|\bfourth\b|\b4th\b|quatri[eè]me|\bquart[ao]\b|\b4[ºª]?\s*equipaci[oó]n|\bvierte[sr]?\b",
    "third": r"\btercer[ao]?\b|\bthird\b|troisi[eè]me|3[ºª]?\s*equipaci[oó]n|\bterceiro\b|\bdritte[sr]?\b|ausweich",
    # "Domicilio" y "de casa" (2026-10-02): FootStore/SportIsGood ES traducen
    # el "Domicile" del feed frances literal, y el patron solo conocia la
    # grafia francesa. ~37 titulos del feed (Liverpool, PSG, Atalanta,
    # Turquia ...) no encontraban tipo y se tiraban enteros, noche tras
    # noche. "Fuera de Casa" es la SUPLENTE: el lookbehind evita leerla
    # como titular.
    "home": r"\blocal\b|\bhome\b|\bdomicile\b|\bdomicilio\b|(?<!fuera )\bde casa\b|titular|\b1[ºª]?\s*equipaci[oó]n\b|primera equipaci[oó]n|principal\b|\bheim(?:trikot|-?spielertrikot|-trikot)?\b",
    # "Visita", "Fuera", "Externo", "Alternate" (2026-10-02): mismas
    # traducciones literales de FootStore/SportIsGood ES ("Camiseta de Visita
    # Tunez", "Maillot Externo Bournemouth", "Camisa de Fuera Liverpool") y el
    # "Alternate" de Castore (Inglaterra). Sin esto ~60 titulos vigentes
    # quedaban sin tipo.
    "away": r"\bexterior\b|\bext[ée]rieur\b|\bvisitante\b|\bvisita\b|\bfuera\b|\bexterno\b|\baway\b|segunda equipaci[oó]n|\b2[ºª]?\s*equipaci[oó]n\b|alternativ[oa]\b|\balternate\b|ausw[äa]rts",
}

# "camisa" (Brazilian Portuguese for jersey/shirt -- distinct from
# Portugal's "camisola") added after finding it missing entirely blocked
# every Rakuten Brazil store's listings from matching at all.
JERSEY_RE = re.compile(r"\b(camisa|camiseta|camisola|maillot|jersey|trikot|shirt|maglia)\b", re.I)
EXCLUDE_RE = re.compile(
    r"protecci[oó]n|mcdavid|\bhex\b|new england|nouvelle-angleterre|nouvelle angleterre|árbitro|arbitro|\breferee\b|arbitre|"
    # "junior" needs a word boundary -- real bug found: without it, this
    # matched as a substring of "Juniors" and excluded EVERY Boca Juniors
    # listing from EVERY mining pass, Awin and eBay both, this whole
    # project's history (only 3 hand-seeded Boca products existed before
    # this fix). Watch for the same class with any other club whose name
    # contains a kids/youth/gender exclusion word as a substring.
    # "child" (bare English word) found missing 2026-09-22 mining eBay ES:
    # a "Puma Child Leicester City ... talla pequeña 24/26" listing (UK
    # kids clothing size, not a literal age -- doesn't match the numeric
    # age-range fallback below either, since "24/26" wasn't at the end of
    # the title and 24 isn't a plausible kid age) sailed through as an
    # adult "home" pick. Added.
    # "Boy's" (Reebok UK, 2026-10-25) solo CON apóstrofo: un "boys" pelado
    # excluiría al BSC Young Boys entero (misma trampa que "Juniors").
    r"infantil|niñ|nino|bebé|bebe|baby|kids?|\bboy['’]s\b|\bchild\b|\bjunior\b|\byouth\b|\bjuvenil\b|mujer|women|\bwmns\b|dama|f[ée]minin|femenin|\bfemme\b|crian[çc]a|"
    r"\benfant\b|\bkinder|bambin[oa]|ragazz[oi]|neonato|\bmini\b|"
    # eBay FR/DE (2026-12-01): firmadas/enmarcadas/de partido, percha decorativa
    # y el dorsal suelto ("Flock für ... Trikot") salían como la camiseta actual.
    r"signiert|gerahmt|\bsigned\b|d[ée]dicac[ée]|match ?worn|matchworn|porte-manteau|flock f[üu]r|"
    r"ciclismo|chandal|chándal|sudadera|hoodie|pantal|short|medias|calcetin|"
    r"retro|vintage|clásic|classic|hist[oó]ric|retr[oôò]|riedizione|años? \d0\b|"
    r"marvel|avengers|disney|maradona|"
    r"fan\b|aficionado|réplica infantil|"
    r"poster|toalla|bufanda|gorra|llavero|taza|funda|mochila|balón|balon|\bstreet\b|"
    # Un "Minishirt" es una camiseta en miniatura de exhibición, no una
    # prenda: el \bmini\b de arriba no lo agarra porque es una sola palabra.
    r"\bminishirts?\b|"
    r"\bconcept\b|\bairo\b|\bjelex\b|"
    # Sleeveless training vests are never match jerseys, and "Spyro" is a
    # generic crestless goalkeeper line whose colourways are named after
    # cities ("Spyro porto"). Both were blocklisted by link on 2026-09-10
    # and both came straight back on 2026-09-11 with a new Awin
    # `pclick.php?p=` id -- those ids are NOT stable between feed pulls, so
    # a link blocklist cannot hold a recurring FEED item down (it still
    # works fine for eBay, whose item ids are permanent). A recurring feed
    # false positive needs a text rule here instead.
    r"sin mangas|sleeveless|sans manches|\bspyro\b|"
    # Found 2026-08-18 mining the eBay retro/kids backlog: "Personalized
    # LIGA MX ... Shirt 3D" is a recurring unlicensed sublimation-print
    # dropship pattern (Club Tijuana/Pumas UNAM/Club León/Chivas/Cruz
    # Azul/Tigres UANL all hit, ~20 listings this one pass alone -- same
    # class as Concept/AIRO/JELEX, just not generalized to a regex until
    # now since earlier passes only ever saw 1-2 samples). Novelty items
    # (beach towel/cushion/blanket with a jersey design printed on them,
    # not an actual garment) found the same pass -- explicit task
    # instruction false-positive class, first real hits caught here.
    r"without logo|personali[sz]ed|\btowel\b|\bblanket\b|\bcushion\b|\bpillow\b|"
    r"personnalis[ée]|personalisiert|handtuch|\bserviette\b|\btablier\b|sch[üu]rze|\bkissen\b|\bcoussin\b|1 achet[ée] ?= ?1 offert|"
    # Toulouse tiene club de fútbol Y de balonmano, y Sport is Good ES/FR
    # vende los dos: "Maillot Gardien Fenix Toulouse Handball 2026/27" entró
    # como producto nuevo `toulouse|goalkeeper` el 2026-09-25. "balonmano" ya
    # cae de rebote por el "balon" de la línea de accesorios; las grafías
    # inglesa/francesa/portuguesa/italiana no caían por ningún lado.
    r"\bhandball\b|\bh?andebol\b|pallamano|"
    r"\brugby\b|dkali|ruckfield|eden park|canterbury|\bkooga\b|xv de france|xv du coq|6 nations|\b6nt\b|"
    # Low-trust eBay dropship template: bare "{Country} Football Soccer
    # Jersey {year} {Home/Away/Third}" with nothing else (no brand, no
    # size detail, no seller flavor text) -- every real listing we've
    # seen has SOME extra text (brand, "Shirt", size, "Vintage", a player
    # name). User flagged several of these by generic stock-photo (no
    # visible brand logo) as untrustworthy (2026-08-09); anchored to the
    # whole title so it only catches this exact bare template, not
    # legitimate longer titles that happen to contain the same phrase
    # (e.g. "Qatar Away Football Soccer Jersey Shirt - FIFA World Cup 2026!").
    r"^[a-z ]+ football soccer jersey 20\d\d (home|away|third)$",
    re.I,
)
# Igual que EXCLUDE_RE pero sin filtrar por edad (para el modo "kids": acá
# SÍ queremos infantil/niño/kids/junior; el resto de las exclusiones
# —entrenamiento, retro, merch, etc.— se mantienen igual).
KIDS_EXCLUDE_RE = re.compile(
    r"protecci[oó]n|mcdavid|\bhex\b|new england|nouvelle-angleterre|nouvelle angleterre|árbitro|arbitro|\breferee\b|arbitre|"
    r"bebé|bebe|\bbaby\b|\bmois\b|"
    r"mujer|women|\bwmns\b|dama|f[ée]minin|femenin|\bfemme\b|"
    r"ciclismo|chandal|chándal|sudadera|hoodie|pantal|short|medias|calcetin|"
    r"retro|vintage|clásic|classic|hist[oó]ric|retr[oôò]|riedizione|años? \d0\b|"
    r"marvel|avengers|disney|maradona|"
    r"fan\b|aficionado|"
    r"poster|toalla|bufanda|gorra|llavero|taza|funda|mochila|balón|balon|\bstreet\b|"
    r"\bminishirts?\b|"
    r"\bconcept\b|\bairo\b|\bjelex\b|"
    # Sleeveless training vests are never match jerseys, and "Spyro" is a
    # generic crestless goalkeeper line whose colourways are named after
    # cities ("Spyro porto"). Both were blocklisted by link on 2026-09-10
    # and both came straight back on 2026-09-11 with a new Awin
    # `pclick.php?p=` id -- those ids are NOT stable between feed pulls, so
    # a link blocklist cannot hold a recurring FEED item down (it still
    # works fine for eBay, whose item ids are permanent). A recurring feed
    # false positive needs a text rule here instead.
    r"sin mangas|sleeveless|sans manches|\bspyro\b|"
    r"without logo|personali[sz]ed|\btowel\b|\bblanket\b|\bcushion\b|\bpillow\b|"
    r"personnalis[ée]|personalisiert|handtuch|\bserviette\b|\btablier\b|sch[üu]rze|\bkissen\b|\bcoussin\b|1 achet[ée] ?= ?1 offert|"
    r"\bhandball\b|\bh?andebol\b|pallamano|"
    r"\brugby\b|dkali|ruckfield|eden park|canterbury|\bkooga\b|xv de france|xv du coq|6 nations|\b6nt\b",
    re.I,
)
KIDS_SIGNAL_RE = re.compile(
    r"infantil|\bjungen\b|\bkinder\b|\bboy['’]s\b|\bniñ|\bnino|\bkids?\b|\bchild\b|\bjunior\b|\bjuvenil\b|\benfant|crian[çc]a|"
    # "youth" only, NOT "young" -- BSC Young Boys is a real club in the
    # catalog and a bare "young" would flag every one of its own listings.
    r"\byouth\b|"
    # Bare "N-N" at the end without a units word is only treated as a kids
    # age range when both numbers are a plausible kid age (0-17) -- real bug
    # found: a season suffix like "26-27" (2026-27) was matching this same
    # shape and getting misread as ages 26-27, mislabeling adult jerseys as
    # kids. A units word (ans/years/años) still allows any digit count.
    r"\b(?:[0-9]|1[0-7])\s*[/-]\s*(?:[0-9]|1[0-7])\s*(ans|years|anos|años)?\s*$|"
    # "Y" as a bare abbreviation for "years" (eBay listings like "13-14Y")
    # found 2026-08-10 -- Union Berlin kids shirt slipped through as adult.
    # `anni` (Italian for "years") added 2026-10-03: eBay IT spells kids
    # sizing "TAGLIA 11 - 12 ANNI" / "ADIDAS YOUNG M 11-12 ANNI", with
    # SPACES around the dash, which neither branch matched. Four shirts got
    # through on 10-03 -- three Union Berlin youth shirts whose age range
    # detect_season then read as three different retro SEASONS (one 2020/21
    # shirt became 2011/12, 2013/14 and 2015/16), and a Lyon kids shirt
    # headed for the men's `lyon-retro-202223-home` ficha.
    r"\b\d{1,2}\s*[-/]\s*\d{1,2}\s*(ans|years|anos|años|anni|y)\b",
    re.I,
)
KIDS_AGE_RE = re.compile(r"\b(\d{1,2})\s*[/-]\s*(\d{1,2})\b")

# "boys"/"girls" y las tallas britanicas de nino ("Size 12UK") NO pueden ir
# en KIDS_SIGNAL_RE: un \bboys\b suelto marcaria todos los anuncios del BSC
# Young Boys, que es un club real del catalogo (misma clase de auto-colision
# que "Boca Juniors" vs \bjunior\b). El lookbehind salva al club. Vivia
# dentro de ebay_gb_retro.py hasta el 2026-10-03; se movio aca cuando
# mine_retro() tambien necesito el mismo filtro, para tener UNA definicion
# en vez de dos copias que se desincronizan.
KIDS_EXTRA_RE = re.compile(r"(?<!young )\b(?:boys|girls)\b|\bsize\s*\d{1,2}\s*uk\b", re.I)

# ---------------------------------------------------------------------------
# Camisetas de MUJER.
#
# Hasta el 2026-09-28, "mujer|women|dama|féminin|femenin|femme" estaba en
# EXCLUDE_RE *y* en KIDS_EXCLUDE_RE, así que ninguna pasada de minería de
# ninguna tienda podía traer una camiseta de mujer: las 64 que había en el
# catálogo estaban todas sembradas a mano por el pipeline retro. Mientras
# tanto el sitio publica /mujer como sección propia.
#
# Es la misma clase de bug que el de "junior" documentado arriba en
# EXCLUDE_RE (excluía todo el Boca Juniors): un término de exclusión que
# hace más daño del que se le pidió. La diferencia es que acá no alcanza con
# sacar el término -- si se saca sin más, las camisetas de mujer compiten
# por el mismo (equipo, tipo) que las de hombre y pick.py se queda con una
# sola de las dos. Necesitan su propia dimensión, igual que los niños.
WOMEN_EXCLUDE_RE = re.compile(
    r"protecci[oó]n|mcdavid|\bhex\b|new england|nouvelle-angleterre|nouvelle angleterre|árbitro|arbitro|\breferee\b|arbitre|"
    # El espejo de KIDS_EXCLUDE_RE: acá lo que sobra son los niños, no las
    # mujeres. Mismos bordes de palabra que en EXCLUDE_RE, por el mismo
    # motivo (Boca Juniors, BSC Young Boys).
    r"infantil|\bniñ|\bnino|bebé|bebe|\bbaby\b|\bmois\b|kids?\b|\bchild\b|\bjunior\b|\byouth\b|\bjuvenil\b|\benfant|crian[çc]a|bambin[oa]|ragazz[oi]|neonato|\bmini\b|"
    r"ciclismo|chandal|chándal|sudadera|hoodie|pantal|short|medias|calcetin|"
    # Ropa que sí es de mujer pero no es una camiseta de partido: el feed de
    # las marcas mezcla la equipación con el resto de la línea femenina.
    r"\bbra\b|\btop\b|legging|\bmalla\b|\bbody\b|\bvestido\b|\bdress\b|\bfalda\b|\bskirt\b|"
    # CORTE de hombre de la camiseta de un equipo FEMENINO. Son dos cosas
    # distintas y el titulo las dice juntas: "USWNT Men's Home Soccer Jersey
    # 2025 - Women's Team" y "Maillot Allemagne Exterieur (Equipe feminine)
    # Homme" son camisetas de hombre de la seleccion femenina, y entraban
    # porque la senal de mujer aparece en el titulo. Van a la ficha unisex,
    # no a la de mujer. ("Women's" no matchea \bmen's\b: la "o" de antes es
    # caracter de palabra y rompe el borde.)
    r"\bmen'?s\b|\bhomme\b|\bhombre\b|\buomo\b|\bherren\b|masculin|"
    # La "cropped" es una camiseta de mujer real, pero es otra prenda que la
    # estandar: mezclarlas en la misma ficha repite el bug de comparar
    # version jugador contra version hincha (ver el estudio de precios).
    r"\bcropp?ed\b|"
    r"retro|vintage|clásic|classic|hist[oó]ric|retr[oôò]|riedizione|años? \d0\b|"
    r"marvel|avengers|disney|maradona|"
    r"fan\b|aficionado|"
    r"poster|toalla|bufanda|gorra|llavero|taza|funda|mochila|balón|balon|\bstreet\b|"
    r"\bminishirts?\b|"
    r"\bconcept\b|\bairo\b|\bjelex\b|"
    r"sin mangas|sleeveless|sans manches|\bspyro\b|"
    r"without logo|personali[sz]ed|\btowel\b|\bblanket\b|\bcushion\b|\bpillow\b|"
    r"personnalis[ée]|personalisiert|handtuch|\bserviette\b|\btablier\b|sch[üu]rze|\bkissen\b|\bcoussin\b|1 achet[ée] ?= ?1 offert|"
    r"\bhandball\b|\bh?andebol\b|pallamano|"
    r"\brugby\b|dkali|ruckfield|eden park|canterbury|\bkooga\b|xv de france|xv du coq|6 nations|\b6nt\b",
    re.I,
)
# Sin abreviaturas de una letra ("W", "F", "D") a propósito: aparecen en
# demasiados nombres de producto legítimos de hombre y no hay forma de
# distinguirlas por contexto en un título de feed.
#
# "Féminin(es)" no se recorta a "femin" porque los equipos femeninos reales
# se llaman así ("Olympique Lyonnais Féminines"): esos SON camisetas de
# mujer y tienen que entrar.
WOMEN_SIGNAL_RE = re.compile(
    r"\bwomen'?s?\b|\bwoman\b|\bmujer\b|\bdama\b|\bdamen\b|\bdonna\b|"
    r"femenin[ao]s?|feminin[ao]s?|f[ée]minin[es]*|\bfemme\b|\bwmns\b",
    re.I,
)
# Detecta cualquier mención de temporada en el título ("2024/25", "24/25",
# "24-25", "2026", "95" de un aniversario retro no cuenta acá porque no
# matchea ninguno de estos patrones de temporada real) y devuelve True si
# es una temporada ANTERIOR a la actual (2025/26 en adelante).
SEASON_4DIGIT_RE = re.compile(r"\b(19\d\d|20\d\d)\s*[/-]\s*(\d{2,4})\b")
SEASON_2DIGIT_RE = re.compile(r"\b(\d{2})\s*[/-]\s*(\d{2})\b")
SEASON_BARE_YEAR_RE = re.compile(r"\b(19\d\d|20\d\d)\b")

def is_old_season(title):
    m = SEASON_4DIGIT_RE.search(title)
    if m:
        start_year = int(m.group(1))
        return start_year < 2025
    m = SEASON_2DIGIT_RE.search(title)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        # solo lo tratamos como temporada si son años consecutivos (25/26, 24/25, etc.)
        if b == (a + 1) % 100:
            # 93/94 es 1993/94 (retro de adidas MX: "Selección Chilena 93/94"), no un futuro 2093.
            return a < 25 or a >= 30
    m = SEASON_BARE_YEAR_RE.search(title)
    if m:
        return int(m.group(1)) < 2025
    # títulos de selecciones estilo adidas: "Argentina 26", "Alemania 24"
    # (número de 2 dígitos suelto al final = año del Mundial/Euro). Solo
    # lo tratamos como marca de temporada si cae en la ventana 24-27; fuera
    # de esa ventana (ej. "Manchester United 90") es ambiguo y se maneja
    # por penalización de score, no como exclusión dura.
    for m in re.finditer(r"\b(\d{2})\b", title):
        n = int(m.group(1))
        if 20 <= n <= 27:
            return n < 25
    return False

def team_re_all():
    return {k: re.compile(v, re.I) for k, v in TEAM_PATTERNS.items()}

def type_re_all():
    return {k: re.compile(v, re.I) for k, v in TYPE_PATTERNS.items()}

SIZE_MAP = {
    "XS": "XS", "S": "S", "M": "M", "L": "L", "XL": "XL",
    "2XL": "XXL", "XXL": "XXL",
    "3XL": "3XL", "XXXL": "3XL",
    "4XL": "4XL", "XXXXL": "4XL",
}

# Algunos feeds (Como, FansJerseyHub) no traen una columna de talla separada:
# cada talla es una fila distinta con la talla como sufijo del título
# ("... Jersey 2025/26 - S"). Esto separa esa base del sufijo de talla.
TITLE_SIZE_SUFFIX_RE = re.compile(r"^(.*?)\s*-\s*(XXS|XS|S|M|L|XL|2XL|XXL|3XL|4XL)\s*$", re.I)
# PlanetFoot: "... Junior Noir - XXS / 5-6 ans" (talla de letra + edad juntas)
TITLE_KIDS_AGE_SUFFIX_RE = re.compile(
    r"^(.*?)\s*-\s*(?:XXS|XS|S|M|L|XL|2XL|XXL)?\s*/?\s*(\d{1,2})\s*[/-]\s*(\d{1,2})\s*(?:ans|years|anos|años)?\s*$",
    re.I,
)

def normalize_season_text(title):
    """Junta las temporadas escritas con espacios para que los parsers de
    temporada las lean enteras: "2024 / 2025" -> "2024/2025", "2023 -24" ->
    "2023-24", "2022 2023" -> "2022/23". Sin esto se leía solo el primer año y
    la minería creaba una ficha de año suelto ("celtic-retro-2024-away") al
    lado de la de temporada (459 fichas gemelas, auditoría 2026-10-08). Solo
    une si el segundo año es 1-3 después del primero (kits de 2-3 años sí
    existen); "2022 - 30 goles" no se toca."""
    title = re.sub(r"\b(19\d\d|20\d\d)\s*([-/])\s*(19\d\d|20\d\d|\d{2})\b",
                   lambda m: f"{m[1]}{m[2]}{m[3]}" if 1 <= (int(m[3][-2:]) - int(m[1])) % 100 <= 3 else m[0],
                   title)
    return re.sub(r"\b(19\d\d|20\d\d) (19\d\d|20\d\d)\b",
                  lambda m: f"{m[1]}/{m[2][-2:]}" if int(m[2]) == int(m[1]) + 1 else m[0], title)


# adidas Chile: "<titulo> <titulo> Hombre XS - Hombre Futbol XS" / "... Nino 9-10 anos - Nino
# Futbol 9-10 anos" (publico + talla + " - " + deporte + la talla otra vez). Sin quitar
# esto cada talla era un titulo distinto y todas las fichas salian con UNA talla.
TITLE_CL_SUFFIX_RE = re.compile(r"^(.*?)\s+(?:Hombre|Mujer|Ni[ñn][oa]s?|Unisex)\s+(.+?)\s+-\s+.*?\2\s*$", re.I)

def split_title_size(title):
    m = TITLE_CL_SUFFIX_RE.match(title)
    if m:
        k = re.match(r"(\d{1,2})-(\d{1,2})", m.group(2))
        base = re.sub(r"^(?:adidas )?(.+?)\s+\1$", r"\1", m.group(1).strip())  # titulo doblado
        return base, f"{int(k.group(1))}-{int(k.group(2))}" if k else m.group(2).upper()
    m = TITLE_SIZE_SUFFIX_RE.match(title)
    if m:
        return m.group(1).strip(), m.group(2).upper()
    m = TITLE_KIDS_AGE_SUFFIX_RE.match(title)
    if m:
        return m.group(1).strip(), f"{int(m.group(2))}-{int(m.group(3))}"
    return title, None

# Choque selección/club (2026-09-30): las pasadas retro buscan "Scotland away
# jersey" y eBay devuelve camisetas de Rangers o Celtic que NOMBRAN al país;
# "Jordan" (la marca de Nike) trae PSG. 75 fichas de selección terminaron
# conteniendo solo camisetas de club. Una camiseta de club se reconoce porque
# nombra a un club conocido o lleva sufijo de club, y no habla de la selección.
CLUB_SUFFIX_RE = re.compile(r"\b(FC|CF|AFC|SC|HVV|SV|BK|CD|SD|UD|RC|VfB|VfL|FK|NK|HSV|CSKA)\b|rovers|wanderers")
# Palabras de club sin distinguir mayúsculas: el barrido de fotos del 2026-10-04
# encontró 111 camisetas de club en fichas de selección y CLUB_SUFFIX_RE (en
# mayúsculas) + TEAM_PATTERNS no atrapaba ninguna ("Maccabi Netanya ... Israel",
# "Club Universidad de Chile", "Malmo Fc ... Sweden"). "United" no cuenta en
# United States / Arab Emirates / Kingdom, ni "Sporting" en "Le Coq Sporting".
CLUB_WORD_RE = re.compile(
    r"\b(club|clube|athletic|atl[eé]tico|deportivo|deportes|dynamo|dinamo|maccabi|hapoel|beitar|"
    r"universidad|universitario|olimpia|municipal|comunicaciones|rapid|wien|thistle|city|fc|s\.c\.)\b"
    r"|\bal-\w+|(?<!coq )\bsporting\b|\bunited\b(?!\s+(?:states|arab|kingdom))", re.I)
NATIONAL_CTX_RE = re.compile(
    r"national|nacional|selecci[oó]n|nazionale|sele[cç][aã]o|nationalmannschaft|world cup|mundial|"
    r"mondial|copa am[eé]rica|euro ?20\d\d|\beuros?\b|fifa", re.I)
_NATIONALS = None


def national_teams():
    """Claves de selección nacional, leídas de teamCategory en productMeta.ts."""
    global _NATIONALS
    if _NATIONALS is None:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "lib", "productMeta.ts")
        m = re.search(r"export const teamCategory[^=]*=\s*\{(.*?)\n\};", open(path, encoding="utf-8").read(), re.S)
        _NATIONALS = set(re.findall(r'(\w+):\s*"national"', m.group(1)))
    return _NATIONALS


def club_listing_for_national(title, team_key, teams):
    """True si `team_key` es una selección y el título es de una camiseta de
    club. Pierde alguna legítima que nombra el club de un jugador sin decir
    "selección" (Colombia de Luis Díaz "Bayern"): en un comparador una camiseta
    equivocada cuesta más que una que falta."""
    nationals = national_teams()
    if team_key not in nationals or NATIONAL_CTX_RE.search(title):
        return False
    return bool(CLUB_SUFFIX_RE.search(title) or CLUB_WORD_RE.search(title)
                or any(k not in nationals and p.search(title) for k, p in teams.items()))


def match_team(title, teams):
    """First team whose pattern matches `title`, as (key, match) or None.

    Exception: "Jordan" is Nike's football BRAND as well as the Spanish/
    English name of the country, so `jordania` yields to any other team
    named in the same title. Real Jordan national-team listings never name
    a second team ("2026-2027 Jordan Home Shirt"); the brand collisions
    always do ("PSG ... Strike Jordan", "Maillot Gardien Brasil Jordan"),
    and both of those got picked as Jordan national-team jerseys before
    this (2026-09-10 blocklisted them by link, 2026-09-11 they came back
    as different products). Only jordania titles pay the extra scan.
    """
    first = None
    for tk, pat in teams.items():
        m = pat.search(title)
        if not m:
            continue
        if tk == "jordania" and first is None:
            first = (tk, m)
            continue
        return tk, m
    return first

# El feed de varias tiendas (Sport is Good ES/FR sobre todo) trae una
# `description` que dice el DEPORTE con todas las letras -- "la pasion del
# rugby sudafricano", "los apasionados del balonmano" -- mientras el titulo
# dice solo "Maillot Domicile France 2025/26" y no hay columna de categoria
# usable (category_name viene vacia en esos feeds). Asi entraron camisetas de
# balonmano, rugby y voleibol de Francia/Italia/Sudafrica a las fichas de
# FUTBOL de esas selecciones: 6 estaban VIVAS en products.ts el 2026-10-06,
# metidas por pasadas anteriores, y 15 picks mas iban a entrar esa noche.
# La pista que documenta el 2026-10-05 es el proveedor (Francia juega al
# futbol de NIKE, Italia y Sudafrica de ADIDAS), pero eso no es
# automatizable; la descripcion si.
#
# Regla: se descarta si la descripcion nombra otro deporte Y NO nombra futbol
# en ninguna forma. Las dos mitades importan -- medido sobre los 2259 picks de
# esa noche con descripcion legible, rechaza 11 y los 11 son reales, con 0
# falsos positivos: la segunda de Barcelona 25/26 (homenaje a Kobe Bryant, la
# copia habla de "baloncesto") y la de Estados Unidos del Mundial 2026 (cuya
# copia traducida dice "futbol americano") sobreviven las dos porque su
# descripcion tambien dice futbol/LaLiga/Mundial.
OTHER_SPORT_RE = re.compile(
    r"\b(rugby|balonmano|handball|handbol|voleibol|volley|volei|baloncesto"
    r"|basket|hockey|cricket|netball)\b", re.I)
# OJO con las palabras sueltas: la primera version de esto usaba `coupe` y
# `premier`, y en frances "la coupe moderne et ajustee" es el CORTE de la
# prenda, no la Copa -- un maillot de rugby de Francia (adidas KF1713) paso
# el filtro por eso mismo. "premier" en frances es "primero". Cada termino de
# aca tiene que ser inequivoco en los idiomas de los feeds (es/fr/it/pt/de/en),
# asi que las copas van con su nombre completo.
FOOTBALL_WORD_RE = re.compile(
    r"\b(f[u\u00fa]tbol|football|soccer|calcio|fussball|fu\u00dfball|voetbal"
    r"|laliga|la liga|bundesliga|serie a|ligue 1|eredivisie"
    r"|premier league|champions league|europa league|libertadores"
    r"|copa del mundo|copa am[e\u00e9]rica|coupe du monde|world cup|mundial"
    r"|eurocopa|euro 20\d\d|fifa|uefa|conmebol|concacaf)\b", re.I)


def is_other_sport(row):
    """True si la descripcion del feed delata que no es una camiseta de futbol."""
    desc = row.get("description") or ""
    if not desc:
        return False
    return bool(OTHER_SPORT_RE.search(desc)) and not FOOTBALL_WORD_RE.search(desc)


def analyze(csv_path, price_col, size_col=None, title_col="product_name", link_col="aw_deep_link", image_col="aw_image_url", encoding="utf-8-sig", exclude_re=None, signal_re=None):
    """Candidatos (equipo, tipo) de un feed.

    `exclude_re` / `signal_re` permiten reusar esta misma funcion para una
    dimension distinta de la de adultos sin duplicarla: la pasada de mujer
    pasa WOMEN_EXCLUDE_RE + WOMEN_SIGNAL_RE. Sin ellos se comporta igual que
    siempre (EXCLUDE_RE, sin senal obligatoria).
    """
    rows = list(csv.DictReader(open(csv_path, encoding=encoding)))
    teams = team_re_all()
    types = type_re_all()

    candidates = defaultdict(list)  # (team,type) -> list of (base_title, row)

    for r in rows:
        title = r.get(title_col) or ""
        if not JERSEY_RE.search(title):
            continue
        if (exclude_re or EXCLUDE_RE).search(title):
            continue
        if signal_re is not None and not signal_re.search(title):
            continue
        if is_manually_excluded(r.get(link_col), r.get(image_col)):
            continue
        if is_other_sport(r):
            continue
        hit = match_team(title, teams)
        if not hit:
            continue
        team_match, team_m = hit
        type_match = None
        for tyk, pat in types.items():
            if pat.search(title):
                type_match = tyk
                break
        if not type_match:
            continue
        base_title, title_size = split_title_size(title)
        # Un club puede traer su propio ano de fundacion en el nombre
        # oficial ("US Salernitana 1919", mismo caso que "Como 1907" en el
        # pipeline retro) -- sin enmascarar el nombre del equipo antes de
        # buscar temporada, ese ano se lee como si fuera una temporada
        # vieja y el pick se descarta entero. Se busca la temporada fuera
        # de esa franja, no en el titulo crudo.
        season_search_title = title[: team_m.start()] + " " + title[team_m.end() :]
        candidates[(team_match, type_match)].append((base_title, r, is_old_season(season_search_title), title_size))

    return candidates, rows

def normalize_kids_size(raw):
    """'7/8 ans', '9-10', '13 - 14 years' -> '7-8' (o None si no matchea)."""
    if not raw:
        return None
    m = KIDS_AGE_RE.search(raw)
    if not m:
        return None
    return f"{int(m.group(1))}-{int(m.group(2))}"

def analyze_kids(csv_path, price_col, size_col=None, title_col="product_name", link_col="aw_deep_link", image_col="aw_image_url", encoding="utf-8-sig"):
    rows = list(csv.DictReader(open(csv_path, encoding=encoding)))
    teams = team_re_all()
    types = type_re_all()

    candidates = defaultdict(list)

    for r in rows:
        title = r.get(title_col) or ""
        if not JERSEY_RE.search(title):
            continue
        if KIDS_EXCLUDE_RE.search(title):
            continue
        if is_manually_excluded(r.get(link_col), r.get(image_col)):
            continue
        if is_other_sport(r):
            continue
        size_raw = (r.get(size_col) or "") if size_col else ""
        if not KIDS_SIGNAL_RE.search(title) and not KIDS_AGE_RE.search(size_raw):
            continue
        hit = match_team(title, teams)
        if not hit:
            continue
        team_match, team_m = hit
        type_match = None
        for tyk, pat in types.items():
            if pat.search(title):
                type_match = tyk
                break
        if not type_match:
            continue
        base_title, title_size = split_title_size(title)
        # Un club puede traer su propio ano de fundacion en el nombre
        # oficial ("US Salernitana 1919", mismo caso que "Como 1907" en el
        # pipeline retro) -- sin enmascarar el nombre del equipo antes de
        # buscar temporada, ese ano se lee como si fuera una temporada
        # vieja y el pick se descarta entero. Se busca la temporada fuera
        # de esa franja, no en el titulo crudo.
        season_search_title = title[: team_m.start()] + " " + title[team_m.end() :]
        candidates[(team_match, type_match)].append((base_title, r, is_old_season(season_search_title), title_size))

    return candidates, rows

if __name__ == "__main__":
    path = sys.argv[1]
    price_col = sys.argv[2] if len(sys.argv) > 2 else "search_price"
    candidates, rows = analyze(path, price_col)
    for (team, typ), items in sorted(candidates.items()):
        titles = sorted(set(t for t, r, old, tsize in items))
        print(f"=== {team} / {typ} ({len(items)} rows, {len(titles)} unique titles) ===")
        for t in titles[:8]:
            print("   ", t)
