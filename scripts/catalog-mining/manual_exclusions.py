"""Permanent blocklist of specific offer URLs/links that must never be
re-added by any future mining run, regardless of source (Awin, Rakuten,
eBay). Distinct from the regex-based EXCLUDE_RE in extract.py, which
filters by TEXT PATTERN across many products -- this file is for
one-off bad listings the user identified by hand (wrong brand, low-
trust dropship photo, unlicensed replica) that don't share a reusable
pattern with anything else in the catalog.

Match by a stable substring of the link (eBay item id, or a store's
product-slug), not the full URL, since affiliate tracking params can
change between mining runs.
"""

MANUAL_EXCLUDE_LINK_SUBSTRINGS = [
    "/itm/117150011197",  # 2026-12-26 rejected in photo/price review
    "/itm/127557312373",  # 2026-12-26 rejected in photo/price review
    "/itm/136160001287",  # 2026-12-26 rejected in photo/price review
    "/itm/137725001359",  # 2026-12-26 rejected in photo/price review
    "/itm/137725020948",  # 2026-12-26 rejected in photo/price review
    "/itm/147546500944",  # 2026-12-26 rejected in photo/price review
    "/itm/158300573397",  # 2026-12-26 rejected in photo/price review
    "/itm/158313419997",  # 2026-12-26 rejected in photo/price review
    "/itm/158368588360",  # 2026-12-26 rejected in photo/price review
    "/itm/168844831430",  # 2026-12-26 rejected in photo/price review
    "/itm/168935654340",  # 2026-12-26 rejected in photo/price review
    "/itm/174987713326",  # 2026-12-26 rejected in photo/price review
    "/itm/174987718133",  # 2026-12-26 rejected in photo/price review
    "/itm/184413097047",  # 2026-12-26 rejected in photo/price review
    "/itm/188441686168",  # 2026-12-26 rejected in photo/price review
    "/itm/188441781612",  # 2026-12-26 rejected in photo/price review
    "/itm/206420706574",  # 2026-12-26 rejected in photo/price review
    "/itm/206623937203",  # 2026-12-26 rejected in photo/price review
    "/itm/227375488706",  # 2026-12-26 rejected in photo/price review
    "/itm/257646606238",  # 2026-12-26 rejected in photo/price review
    "/itm/267850712327",  # 2026-12-26 rejected in photo/price review
    "/itm/277790523290",  # 2026-12-26 rejected in photo/price review
    "/itm/296595111031",  # 2026-12-26 rejected in photo/price review
    "/itm/307252970857",  # 2026-12-26 rejected in photo/price review
    "/itm/307344984418",  # 2026-12-26 rejected in photo/price review
    "/itm/336597534943",  # 2026-12-26 rejected in photo/price review
    "/itm/366758024258",  # 2026-12-26 rejected in photo/price review
    "/itm/366869316907",  # 2026-12-26 rejected in photo/price review
    "/itm/366874294545",  # 2026-12-26 rejected in photo/price review
    "/itm/377519263372",  # 2026-12-26 rejected in photo/price review
    "/itm/377701803386",  # 2026-12-26 rejected in photo/price review
    "/itm/388538524080",  # 2026-12-26 rejected in photo/price review
    "/itm/405696735692",  # 2026-12-26 rejected in photo/price review
    "/itm/407409001201",  # 2026-12-26 rejected in photo/price review
    "/itm/407434477976",  # 2026-12-26 rejected in photo/price review
    "/itm/407440690273",  # 2026-12-26 rejected in photo/price review
    "/itm/840083998826",  # 2026-12-26 rejected in photo/price review
    "/itm/860148020246",  # 2026-12-26 rejected in photo/price review
    "/itm/860169323564",  # 2026-12-26 rejected in photo/price review
    "/itm/860184630847",  # 2026-12-26 rejected in photo/price review
    "/itm/860250584517",  # 2026-12-26 rejected in photo/price review
    "/itm/860252161312",  # 2026-12-26 rejected in photo/price review
    "/itm/940006886539",  # 2026-12-26 rejected in photo/price review
    "/itm/940148426721",  # 2026-12-26 rejected in photo/price review
    "/itm/940157230471",  # 2026-12-26 rejected in photo/price review
    "/itm/940173325768",  # 2026-12-26 rejected in photo/price review
    "/itm/960289377308",  # 2026-12-26 rejected in photo/price review
    "/itm/960346710600",  # 2026-12-26 rejected in photo/price review
    "/itm/405693913966",  # 2026-12-24 sin sponsor (vendedor MN..., Norwich/ADO 17/18)
    "/itm/405696436503",  # 2026-12-24 sin sponsor (vendedor MN..., Norwich/ADO 17/18)
    "/itm/407412129287",  # 2026-12-24 sin sponsor (vendedor MN..., Norwich/ADO 17/18)
    "/itm/366878218267",  # 2026-12-24 sin sponsor (vendedor MN..., Norwich/ADO 17/18)
    "/itm/880194815774",  # 2026-12-24 mujer (Ladies) en italia-retro-202324-away (ebay_gb_retro)
    "/itm/396680207673",  # 2026-12-24 manga larga en rangers-retro-202223-away (ebay_gb_retro)
    "/itm/147215564341",  # 2026-12-24 manga larga en rangers-retro-202223-home (ebay_gb_retro)
    "/itm/407350526342",  # 2026-12-24 reedicion (Reissue) en alemania-retro-2014-away (ebay_gb_retro)
    "/itm/335991903173",  # 2026-12-24 manga larga en norwich-retro-201718-away (ebay_gb_retro)
    "/itm/407134814183",  # 2026-12-23 no es la camiseta del equipo (Bad Bunny Collaboration) en japon-retro-1998-away
    "/itm/235030169784",  # 2026-12-23 no es la camiseta del equipo (Bar Mat Runner) en newcastle-retro-199597-home
    "itm/286223859552",  # 2026-12-18 otra marca/prenda en italia-away-kids
    "itm/334764991947",  # 2026-12-18 otra marca/prenda en italia-home-kids
    "itm/117051112402",  # 2026-12-18 otra marca/prenda en liverpool-away-kids
    "itm/900111063915",  # 2026-12-18 otra marca/prenda en ucrania-away-2026
    "itm/389826440601",  # 2026-12-18 otra marca/prenda en manutd-training-202526
    "itm/820355755968",  # 2026-12-18 otra marca/prenda en espana-training-202526
    "itm/389802054401",  # 2026-12-18 otra marca/prenda en manutd-prematch-202526
    "p=46419117966&",  # 2026-12-18 otra marca/prenda en italia-training-2026
    # 2026-12-15: Foot-Store ES/FR titulan "Segunda Equipación FC Barcelona 2026/27"
    # a la camiseta de ENTRENAMIENTO Kobe/Strike morada (IQ1304-505, confirmado
    # por foto y por Futbolmania); caía en barcelona-away-202627 a 47 EUR.
    "pclick.php?p=45443804119&",
    "iq1304-505",
    "/itm/820395915434",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/377559081948",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/920116070816",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/398397714678",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/800981103788",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/820413354625",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/158169219860",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/366664636804",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/407411486685",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/298722747044",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/860062428596",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/820413321729",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/366712662823",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/366817468777",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/366631620480",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/158330826990",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/198836024828",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/398363517875",  # 2026-12-12 eBay FR cur-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/800755662146",  # 2026-12-12 eBay FR kids-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/257652958824",  # 2026-12-12 eBay FR kids-add: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/206619553219",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/840122465632",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/960289375375",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/960179516096",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/407284483449",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/920239407872",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/198733547333",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/355111437906",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/840079663680",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/318484231418",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/880172807340",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/860221894964",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/366870198827",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/366807065673",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/137714232084",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/880079030136",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/960289398074",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/960176093675",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/127400090807",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/800231630381",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/920239502013",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/327338237295",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/800324004006",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/287586241117",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/206542128279",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/398425135031",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/358916840376",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/820278773970",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/800321707263",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/206623924738",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/960246862379",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/318904402778",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/397853277562",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/820003645274",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/206700731841",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/801009749740",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/128160080814",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/800728522435",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/206698192214",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/206542073311",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/880157299546",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/336861192147",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/188861786089",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/960126600726",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/227498016501",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/940150500823",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/206542347299",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/920131513786",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/900114623745",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/336793682949",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/387645502588",  # 2026-12-12 eBay FR retro-merge: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/366638436986",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/960109841406",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/960126599058",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/168914483324",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/960126606100",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/820278765110",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/168914481215",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/960289754464",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/960289385852",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/940158223353",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/860131136747",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/800728306465",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/237128661269",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/227286824223",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/237165826328",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/168914466975",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/237242273388",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/168914488011",  # 2026-12-12 eBay FR retro-new: eBay FR: low-price fake/print seller, reproduction, long sleeve, or design/season mismatch vs ficha
    "/itm/267868379943",  # 2026-12-12 eBay cur-add: design mismatch vs ficha, outlier price, player print, reproduction or bag-only photo
    "/itm/257892379359",  # 2026-12-12 eBay cur-add: design mismatch vs ficha, outlier price, player print, reproduction or bag-only photo
    "/itm/840185761271",  # 2026-12-12 eBay cur-new: design mismatch vs ficha, outlier price, player print, reproduction or bag-only photo
    "/itm/227623394385",  # 2026-12-12 eBay kids-add: design mismatch vs ficha, outlier price, player print, reproduction or bag-only photo
    "/itm/920220357816",  # 2026-12-12 eBay retro-merge: design mismatch vs ficha, outlier price, player print, reproduction or bag-only photo
    "/itm/267858077512",  # 2026-12-12 eBay retro-new: design mismatch vs ficha, outlier price, player print, reproduction or bag-only photo
    "/itm/128211732148",  # 2026-12-12 eBay retro-new: design mismatch vs ficha, outlier price, player print, reproduction or bag-only photo
    "/itm/307304118808",  # 2026-12-12 eBay retro-new: design mismatch vs ficha, outlier price, player print, reproduction or bag-only photo
    "/itm/128144964983",  # 2026-12-12 eBay ES retro-merge: player print / mislabelled type (white home sold as 97-99 away)
    "/itm/128218825459",  # 2026-12-12 eBay ES retro-new: player print / mislabelled type (white home sold as 97-99 away)
    "/itm/389826514598",  # 2026-12-12 eBay IT cur-add: design/team mismatch, outlier price, low-price reproduction or bag-only photo
    "/itm/900051858159",  # 2026-12-12 eBay IT cur-add: design/team mismatch, outlier price, low-price reproduction or bag-only photo
    "/itm/960269648760",  # 2026-12-12 eBay IT cur-add: design/team mismatch, outlier price, low-price reproduction or bag-only photo
    "/itm/366777350652",  # 2026-12-12 eBay IT cur-new: design/team mismatch, outlier price, low-price reproduction or bag-only photo
    "/itm/358873603582",  # 2026-12-12 eBay IT cur-conflict: design/team mismatch, outlier price, low-price reproduction or bag-only photo
    "/itm/900160378732",  # 2026-12-12 eBay IT retro-merge: design/team mismatch, outlier price, low-price reproduction or bag-only photo
    "/itm/287708719938",  # 2026-12-12 eBay IT retro-new: design/team mismatch, outlier price, low-price reproduction or bag-only photo
    "/itm/198712568894",  # 2026-12-12 eBay IT retro-new: design/team mismatch, outlier price, low-price reproduction or bag-only photo
    "/itm/137904082551",  # 2026-12-12 eBay IT retro-new: design/team mismatch, outlier price, low-price reproduction or bag-only photo
    "/itm/307304133080",  # 2026-12-12 eBay IT retro-new: design/team mismatch, outlier price, low-price reproduction or bag-only photo
    "/itm/323669309812",  # 2026-12-10 eBay ES retro: Netherlands 18/19 'home' is the light-blue away (893881-483)
    "/itm/287603243991",  # 2026-12-10 eBay ES current: player print / long sleeve / template seller / outlier price
    "/itm/176596898392",  # 2026-12-10 eBay ES current: player print / long sleeve / template seller / outlier price
    "/itm/880189096813",  # 2026-12-10 eBay ES current: player print / long sleeve / template seller / outlier price
    "/itm/880189095604",  # 2026-12-10 eBay ES current: player print / long sleeve / template seller / outlier price
    "/itm/960241637721",  # 2026-12-10 eBay ES current: player print / long sleeve / template seller / outlier price
    "/itm/137970663080",  # 2026-12-10 eBay ES current: player print / long sleeve / template seller / outlier price
    "/itm/407129654527",  # 2026-12-10 eBay ES current: player print / long sleeve / template seller / outlier price
    "/itm/147718712297",  # 2026-12-10 eBay ES current: player print / long sleeve / template seller / outlier price
    "/itm/227652051989",  # 2026-12-10 eBay ES current: player print / long sleeve / template seller / outlier price
    "/itm/117543092163",  # 2026-12-10 eBay ES: photo is a different design from the ficha (Man Utd away checkered / Liverpool home diamond)
    "/itm/820454610302",  # 2026-12-10 eBay ES: photo is a different design from the ficha (Man Utd away checkered / Liverpool home diamond)
    # --- Daily pass 2026-12-09 ---
    "/itm/307325111973",  # 2026-12-09 eBay retro: seller ad collage / 322 EUR outlier, ficha removed
    "/itm/820183702857",  # 2026-12-09 eBay retro: seller ad collage / 322 EUR outlier, ficha removed
    "/itm/920234856100",  # 2026-12-09 eBay IT: Firmino back print / same-store duplicate on psg-away-202627
    "/itm/407306130943",  # 2026-12-09 eBay IT: Firmino back print / same-store duplicate on psg-away-202627
    "/itm/377708405824",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/307122902839",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/377354728466",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/800875375925",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/168693713683",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/800670971428",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/800328513337",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/335991909076",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/920036743597",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/960269045610",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/147312120284",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/168120629033",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/137852205567",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/267796400626",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/407315063845",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/267534993027",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/820024020149",  # 2026-12-09 ebay_gb_retro: ladies/LS/youth/print/metal sign/Then Now Again/Score Draw/player issue/FA Cup edition/Basel Macron/other design
    "/itm/137990042805",  # 2026-12-09 eBay IT current: player print / women's / youth
    "/itm/860155852790",  # 2026-12-09 eBay IT current: player print / women's / youth
    "/itm/318872770882",  # 2026-12-09 eBay IT current: player print / women's / youth
    "/itm/227579129424",  # 2026-12-09 eBay IT current: player print / women's / youth
    "/itm/900156554309",  # 2026-12-09 eBay IT current: player print / women's / youth
    "_JZ3072_",  # 2026-12-09 AdidasES/PT bayern-away-women: "Women Team" = FC Bayern Frauen kit (Allianz), not the women's cut
    "chelsea-womens-away-soccer-jersey-2026-27",  # 2026-12-09 FansJerseyHub chelsea-away-women: removed 12-06, 12-07 and again
    "blaugrana-womens-goalkeeper-away-soccer-jersey-2026-27",  # 2026-12-09 FansJerseyHub barcelona-goalkeeper-women: removed 12-06, 12-07 and again
    "/itm/287582404657",  # 2026-11-24 removed: ebay_gb_retro: player print
    "/itm/168619161627",  # 2026-11-24 removed: eBay US retro review: other team/print/sleeveless/size range/render/ad
    "/itm/126714555022",  # 2026-11-24 removed: eBay US retro review: other team/print/sleeveless/size range/render/ad
    "/itm/388913697059",  # 2026-11-24 removed: eBay US retro review: other team/print/sleeveless/size range/render/ad
    "/itm/327332512802",  # 2026-11-24 removed: eBay US retro review: other team/print/sleeveless/size range/render/ad
    "/itm/318896216829",  # 2026-11-24 removed: eBay US retro review: other team/print/sleeveless/size range/render/ad
    "/itm/307285303060",  # 2026-11-24 removed: eBay US retro review: other team/print/sleeveless/size range/render/ad
    "/itm/820368357379",  # 2026-11-24 removed: eBay US retro review: other team/print/sleeveless/size range/render/ad
    "/itm/307240883195",  # 2026-11-24 removed: eBay US retro review: other team/print/sleeveless/size range/render/ad
    "/itm/294167039886",  # 2026-11-24 removed: eBay US retro review: other team/print/sleeveless/size range/render/ad
    "/itm/227624324965",  # 2026-11-24 removed: eBay US kids: used/print/old maker/size range/implausible price
    "/itm/366592764829",  # 2026-11-24 removed: eBay US kids: used/print/old maker/size range/implausible price
    "/itm/168356261925",  # 2026-11-24 removed: eBay US kids: used/print/old maker/size range/implausible price
    "/itm/327358070065",  # 2026-11-24 removed: eBay US kids: used/print/old maker/size range/implausible price
    "/itm/127925627465",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/117117031483",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/206316052841",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/206316051581",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/377527350327",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/298287850180",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/389934444203",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/257626719845",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/227494940187",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/357110714381",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/227494940114",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/205999437526",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/137584571773",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/377474854072",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/840098627999",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/287256293556",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/800017182377",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/267730874766",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/800558949247",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/168792325318",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/336642384064",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/298287850184",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/298287850193",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/287423942568",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/287423942565",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/287438133298",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/257626761786",  # 2026-11-24 removed: eBay US current: template/outlier/print/unverifiable type or club
    "/itm/188295496062",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/326668169000",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/188030616458",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/188343410970",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/188343517712",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/178100488468",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/178100549203",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/128105028428",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/287596608533",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/188441684769",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/178176247159",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/188441701792",  # 2026-11-24 removed: eBay GB current: size-range/template/signed/LS/render
    "/itm/405729312735",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/920024636010",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/336602637777",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/336136040846",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/287708719956",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/366775739915",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/366782949911",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/225525934114",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/407204581012",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/168012870295",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/168386896873",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/206544134238",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/389203922836",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/236896107174",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/257863519216",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/168788831912",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/206697147287",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/940112679350",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/327454785073",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/860166975854",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/176397810488",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/860027748332",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/176364982879",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/267225191447",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/155832741950",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/860166143790",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/327460947221",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/900032793965",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/285524829297",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/187000210041",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/820040584939",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/405279508117",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/800904744983",  # 2026-11-24 removed: eBay IT/ES retro review: template/print/LS/render/signed
    "/itm/287705872846",  # 2026-11-24 removed: eBay ES kids: print/set/old maker
    "/itm/287705882536",  # 2026-11-24 removed: eBay ES kids: print/set/old maker
    "/itm/880009205727",  # 2026-11-24 removed: eBay ES kids: print/set/old maker
    "/itm/920177760729",  # 2026-11-24 removed: eBay ES kids: print/set/old maker
    "/itm/197957052060",  # 2026-11-24 removed: eBay ES kids: print/set/old maker
    "/itm/406637957266",  # 2026-11-24 removed: eBay ES kids: print/set/old maker
    "/itm/407180636789",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/336903147294",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/800797029957",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/800764926020",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/287660242625",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/407091697946",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/336721692766",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/127829724320",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/800813054177",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/307246735430",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/168878511623",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/257865353865",  # 2026-11-24 removed: eBay ES current: template/personalised/player print/outlier
    "/itm/206641241634",  # 2026-11-24 removed: eBay IT current: template/outlier/personalised/ambiguous
    "/itm/800785147911",  # 2026-11-24 removed: eBay IT current: template/outlier/personalised/ambiguous
    "/itm/227250776760",  # 2026-11-24 removed: eBay IT current: template/outlier/personalised/ambiguous
    "/itm/147507805334",  # 2026-11-24 removed: eBay IT current: template/outlier/personalised/ambiguous
    "/itm/366783227347",  # 2026-11-24 removed: eBay IT current: template/outlier/personalised/ambiguous
    "/itm/800904744987",  # 2026-11-24 removed: eBay IT current: template/outlier/personalised/ambiguous
    "SID-02BC-028",  # 2026-11-23 Santos shirt with Everton name print, filed under everton
    "england-contact-training-jersey-ls-o2",  # 2026-11-23 England RUGBY (O2) top via Umbro UK
    "/itm/198559078128",  # 2026-11-19 removed: ebay_gb_retro review: player print / player-issue / used
    "/itm/397758861897",  # 2026-11-19 removed: ebay_gb_retro review: player print / player-issue / used
    "/itm/287392185143",  # 2026-11-19 removed: ebay_gb_retro review: player print / player-issue / used
    "/itm/396846020951",  # 2026-11-19 removed: ebay_gb_retro review: player print / player-issue / used
    "/itm/236039684091",  # 2026-11-19 removed: eBay IT retro review: back print / long sleeve
    "/itm/318902027125",  # 2026-11-19 removed: eBay IT retro review: back print / long sleeve
    "/itm/187656864791",  # 2026-11-19 removed: eBay IT retro review: back print / long sleeve
    "/itm/146452305759",  # 2026-11-19 removed: eBay IT retro review: back print / long sleeve
    "/itm/820358411178",  # 2026-11-19 removed: eBay IT current: player print #9 / 289 EUR outlier
    "/itm/366778640742",  # 2026-11-19 removed: eBay IT current: player print #9 / 289 EUR outlier
    "/itm/267839969010",  # 2026-11-19 removed: eBay US current: $28.98 template / player print
    "/itm/840094410417",  # 2026-11-19 removed: eBay retro offer review: back print / long sleeve / render / implausible price
    "/itm/960071637253",  # 2026-11-19 removed: eBay retro offer review: back print / long sleeve / render / implausible price
    "/itm/267288780789",  # 2026-11-19 removed: eBay retro offer review: back print / long sleeve / render / implausible price
    "/itm/860117423502",  # 2026-11-19 removed: eBay retro offer review: back print / long sleeve / render / implausible price
    "/itm/147377532161",  # 2026-11-19 removed: eBay retro offer review: back print / long sleeve / render / implausible price
    "/itm/276533090439",  # 2026-11-19 removed: eBay retro offer review: back print / long sleeve / render / implausible price
    "/itm/277441090153",  # 2026-11-19 removed: eBay retro offer review: back print / long sleeve / render / implausible price
    "/itm/168799735101",  # 2026-11-19 removed: eBay retro offer review: back print / long sleeve / render / implausible price
    "/itm/800400499116",  # 2026-11-19 removed: eBay retro offer review: back print / long sleeve / render / implausible price
    "/itm/137580014525",  # 2026-11-19 removed: eBay US current: $28.98 template / player print
    "/itm/168821544643",  # 2026-11-19 removed: eBay US current: $28.98 template / player print
    "/itm/188714500821",  # 2026-11-19 removed: eBay ES kids: Roma away 2025/26 filed on 26/27 kids
    # --- Daily pass 2026-11-19 ---
    "/itm/236024992735",  # 2026-11-19 removed: eBay retro title review (koln|home|2023/24: outlier/template/player/used)
    "/itm/316620071597",  # 2026-11-19 removed: eBay retro title review (koln|home|1995/96: outlier/template/player/used)
    "/itm/227578683002",  # 2026-11-19 removed: eBay retro title review (hamburg|away|2024/25: outlier/template/player/used)
    "/itm/318378290379",  # 2026-11-19 removed: eBay retro title review (fiorentina|away|1992/93: outlier/template/player/used)
    "/itm/377378119575",  # 2026-11-19 removed: eBay retro title review (torino|home|1998/99: outlier/template/player/used)
    "/itm/147686484940",  # 2026-11-19 removed: eBay retro title review (rbleipzig|home|2019/20: outlier/template/player/used)
    "/itm/174417300088",  # 2026-11-19 removed: eBay retro title review (leverkusen|home|2020/21: outlier/template/player/used)
    "/itm/175343210412",  # 2026-11-19 removed: eBay retro title review (leverkusen|home|2004/05: outlier/template/player/used)
    "/itm/185490932794",  # 2026-11-19 removed: eBay retro title review (leverkusen|home|2006/07: outlier/template/player/used)
    "/itm/184098555091",  # 2026-11-19 removed: eBay retro title review (leverkusen|away|2019/20: outlier/template/player/used)
    "/itm/175343225832",  # 2026-11-19 removed: eBay retro title review (leverkusen|away|2007/08: outlier/template/player/used)
    "/itm/176508463350",  # 2026-11-19 removed: eBay retro title review (frankfurt|home|2021/22: outlier/template/player/used)
    "/itm/174774311025",  # 2026-11-19 removed: eBay retro title review (frankfurt|home|2020/21: outlier/template/player/used)
    "/itm/198712568879",  # 2026-11-19 removed: eBay retro title review (gladbach|home|1998/99: outlier/template/player/used)
    "/itm/185490899172",  # 2026-11-19 removed: eBay retro title review (gladbach|away|2011/12: outlier/template/player/used)
    "/itm/175343201443",  # 2026-11-19 removed: eBay retro title review (gladbach|away|2007/08: outlier/template/player/used)
    "/itm/185490908996",  # 2026-11-19 removed: eBay retro title review (gladbach|away|2009/10: outlier/template/player/used)
    "/itm/184702117059",  # 2026-11-19 removed: eBay retro title review (wolfsburg|home|2010/11: outlier/template/player/used)
    "/itm/317016583505",  # 2026-11-19 removed: eBay retro title review (marseille|home|2009: outlier/template/player/used)
    "/itm/137187684537",  # 2026-11-19 removed: eBay retro photo/title review (realoviedo|home|2022/23)
    "/itm/800937043379",  # 2026-11-19 removed: eBay retro photo/title review (intermilan|home|2016/27)
    "/itm/820127901651",  # 2026-11-19 removed: eBay retro photo/title review (intermilan|away|2003)
    "/itm/117465149739",  # 2026-11-19 removed: eBay retro photo/title review (acmilan|away|2002/03)
    "/itm/168655514585",  # 2026-11-19 removed: eBay retro photo/title review (acmilan|away|1996/97)
    "/itm/137874476494",  # 2026-11-19 removed: eBay retro photo/title review (napoli|away|1991/92)
    "/itm/137764291899",  # 2026-11-19 removed: eBay retro photo/title review (napoli|away|1995/96)
    "/itm/315849509819",  # 2026-11-19 removed: eBay retro photo/title review (roma|third|2003/04)
    "/itm/363293026934",  # 2026-11-19 removed: eBay retro photo/title review (lazio|home|2016)
    "/itm/274706854609",  # 2026-11-19 removed: eBay retro photo/title review (lazio|home|2014)
    "/itm/274706921496",  # 2026-11-19 removed: eBay retro photo/title review (lazio|third|2013)
    "/itm/236095005074",  # 2026-11-19 removed: eBay retro photo/title review (udinese|third|2006/07)
    "/itm/188099319522",  # 2026-11-19 removed: eBay retro photo/title review (dortmund|third|2015/16)
    "/itm/287332330576",  # 2026-11-19 removed: eBay retro photo/title review (dortmund|third|2023/34)
    "/itm/377627744943",  # 2026-11-19 removed: eBay retro photo/title review (leverkusen|home|2000)
    "/itm/298711693020",  # 2026-11-19 removed: eBay retro photo/title review (gladbach|home|2022/23)
    "/itm/405688710960",  # 2026-11-19 removed: eBay retro photo/title review (werderbremen|home|2019)
    "/itm/127121746465",  # 2026-11-19 removed: eBay retro photo/title review (werderbremen|third|2014/15)
    "/itm/820246322270",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/318715128791",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/900090645913",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/267419200704",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/168867368083",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/820282538634",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/377598072716",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/366776661975",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/377598072765",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/800706653214",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/336860467128",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/820282538630",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/377598072764",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    "/itm/366798483883",  # 2026-11-19 removed: eBay ES current: player print / $31.95 template / outlier / not-same-type
    # --- Daily pass 2026-11-16 ---
    "psg-womens-home-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub psg-home-women: AI-generated render (same model as the 11-16 set)
    "tottenham-hotspur-womens-away-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub tottenham-away-women: AI-generated render (same model as the 11-16 set)
    "tottenham-hotspur-womens-home-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub tottenham-home-women: AI-generated render (same model as the 11-16 set)
    "womens-los-blancos-third-away-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub realmadrid-third-women: AI-generated render (same model as the 11-16 set)
    "womens-ac-milan-home-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub acmilan-home-202627-women: AI-generated render (same model as the 11-16 set)
    "womens-los-blancos-away-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub realmadrid-away-women: AI-generated render (same model as the 11-16 set)
    "womens-los-blancos-home-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub realmadrid-home-202627-women: AI-generated render (same model as the 11-16 set)
    "tigres-uanl-womens-home-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub tigresuanl-home-women: AI-generated render (same model as the 11-16 set)
    "club-america-womens-away-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub clubamerica-away-women: AI-generated render (same model as the 11-16 set)
    "womens-sporting-cp-home-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub women sportingcp|home: AI-generated render (same model as the 11-16 set)
    "manchester-city-womens-away-soccer-jersey-2026-27-black",  # 2026-12-11 FansJerseyHub women mancity|away: AI-generated render (same model as the 11-16 set)
    "womens-germany-third-away-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub women alemania|third: AI-generated render (same model as the 11-16 set)
    "womens-inter-milan-away-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub women intermilan|away: AI-generated render (same model as the 11-16 set)
    "liverpool-womens-third-away-soccer-jersey-2026-27",  # 2026-12-11 FansJerseyHub women liverpool|third: AI-generated render (same model as the 11-16 set)
    "jd7410",  # 2026-12-11 FootStore/SIG ES "Camiseta corta Domicilio Paris FC 2025/26" = SHORTS (FootStore ES "corta" = short)
    "kf6888",  # 2026-12-11 FootStore/SIG ES "Camiseta corta Domicilio Paris FC 2026/27" = SHORTS
    "kc2288",  # 2026-12-11 FootStore ES "Camiseta corta Domicilio Juventus 2026/27" = SHORTS
    "278198516068",  # 2026-12-11 eBay GB retro: Man City 12/13 leisure polo, not the shirt
    "406661420321",  # 2026-12-11 eBay GB retro: Italy 2014 away LONG SLEEVE
    "womens-atletico-madrid-home-soccer-jersey-2026-27",  # 2026-11-20 FansJerseyHub women atleticomadrid|home: AI-generated render
    "chivas-womens-third-away-soccer-jersey-2026-27",  # 2026-11-16 FansJerseyHub women chivas|third: AI-generated render
    "womens-monterrey-home-soccer-jersey-2026-27",  # 2026-11-16 FansJerseyHub women monterrey|home: AI-generated render
    "womens-monterrey-away-soccer-jersey-2026-27",  # 2026-11-16 FansJerseyHub women monterrey|away: AI-generated render
    "womens-napoli-home-soccer-jersey-2026-27",  # 2026-11-16 FansJerseyHub women napoli|home: AI-generated render
    "womens-napoli-away-soccer-jersey-2026-27",  # 2026-11-16 FansJerseyHub women napoli|away: AI-generated render
    # --- Daily pass 2026-11-05 ---
    "/itm/860110090868",  # 2026-11-05 removed: Leeds home 25/26 with "Wembley 26" back print
    "/itm/187933894081",  # 2026-11-05 removed: $28.98 template seller Hertha home 2025-26
    "/itm/298717477704",  # 2026-11-05 removed: third-party "M - 5XL" listing, Magdeburg home 26/27
    "/itm/298717476827",  # 2026-11-05 removed: third-party "M - 5XL" listing, Magdeburg away 26/27
    "/itm/900000514266",  # 2026-11-05 removed: third-party "M-4XL" listing, Jahn Regensburg away
    # --- Daily pass 2026-10-29 ---
    "/itm/237135086340",  # 2026-10-29 removed: template seller quarter-zip top MAGLIA Club America Quarter-Zip Training Top Blu U
    "/itm/227517990518",  # 2026-10-29 removed: template seller Nike training VEST under atleticomineiro (adidas club)
    "/itm/178433308723",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Club Leon F.C. Home 26
    "/itm/287625719347",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Club Leon F.C. Away 26
    "/itm/900010985589",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Club América Mens 26-27 Purple Goalkeeper J
    "/itm/377461653152",  # 2026-10-29 removed: template seller / player version / 3D Pirma Club de Futbol Cruz Azul Away Jersey 26/27 P
    "/itm/287660242078",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Cruz Azul Mens 2026 Yellow Goalkeeper Jerse
    "/itm/198604805339",  # 2026-10-29 removed: template seller / player version / 3D Tigres UANL 26/27 Home Player Version Jersey Slim 
    "/itm/287340342760",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Tigres UANL Mens Away 2026
    "/itm/287475230142",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Racing Club de Avellane da Mens Home 2026
    "/itm/188377690413",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Racing Club de Argentina 2026 Away Mens
    "/itm/287344309446",  # 2026-10-29 removed: template seller / player version / 3D JERSEY CLUB ATLÉTICO SAN LORENZO DE ALMAGRO Home 2
    "/itm/287344309458",  # 2026-10-29 removed: template seller / player version / 3D JERSEY CLUB ATLÉTICO SAN LORENZO DE ALMAGRO Away 2
    "/itm/188205496034",  # 2026-10-29 removed: template seller / player version / 3D Cruzeiro Esporte Clube Home Men 2026 Jersey
    "/itm/358661185568",  # 2026-10-29 removed: template seller / player version / 3D Cruzeiro Esporte Clube Away Men 2026 Jersey
    "/itm/298702820002",  # 2026-10-29 removed: template seller / player version / 3D Cruzeiro Esporte Clube Third Men 2026 Jersey
    "/itm/287603243992",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Men Botafogo Third 26
    "/itm/366665938524",  # 2026-10-29 removed: template seller / player version / 3D 2026 Botafogo Blue Goalkeeper JERSEY Men
    "/itm/188016868415",  # 2026-10-29 removed: template seller / player version / 3D JERSEY CLUB DE REGATAS VASCO DA GAMA Away 2026
    "/itm/287625719347",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Club Leon F.C. Away 26
    "/itm/377567761963",  # 2026-10-29 removed: template seller / player version / 3D Camiseta de fútbol Chivas Guadalajara 26-27 visita
    "/itm/287660242078",  # 2026-10-29 removed: template seller / player version / 3D Camiseta de portero amarillo Cruz Azul para hombre
    "/itm/287340342760",  # 2026-10-29 removed: template seller / player version / 3D Camiseta Tigres UANL Hombre Visitante 2026
    "/itm/287660242226",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Atlético Mineiro Third Mens 2026
    "/itm/257646606248",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Men Botafogo Away 26
    "/itm/137867924568",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Olympiacos Third Mens 26-27
    "/itm/287660242240",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Cruz Azul Third Mens 2026
    "/itm/188016868414",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Clube Atlético Mineiro Home Mens 2026
    "/itm/188016868408",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Clube Atlético Mineiro Away Mens 2026
    "/itm/287660242240",  # 2026-10-29 removed: template seller / player version / 3D JERSEY Cruz Azul Tercera Hombre 2026
    # --- Daily pass 2026-10-28 ---
    "/itm/307113548449",  # 2026-10-28 removed: gb retro: style code not 2023/24 Corinthians CD4152-100 filed as 2023/24
    "/itm/197624130845",  # 2026-10-28 removed: retro photo: long sleeve / yellow home filed as away Glasgow Rangers 2020 - 2021 Third football Castore
    "/itm/206299039373",  # 2026-10-28 removed: retro photo: long sleeve / yellow home filed as away Camiseta de visitante vintage Adidas 2012 de la se
    "/itm/186351741968",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier JERSEY SOCIEDADE ESPORTIVA PALMEIRAS Away 2024
    "/itm/186351741968",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier MAGLIA SOCIEDADE ESPORTIVA PALMEIRAS Away 2024
    "/itm/377599425336",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Corinthians Brazil 2024/25 Away Blackout Nike Dri-
    "/itm/377599425336",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Maglia calcio Corinthians Brasile 2024/25 Away Bla
    "/itm/377599425336",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Camiseta de fútbol Corinthians Brasil 2024/25 visi
    "/itm/377601774702",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Corinthians Brazil - Special Edition Vintage 1977 
    "/itm/377601774702",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Maglia calcio Corinthians Brasile - Edizione Speci
    "/itm/377601774702",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Camiseta de fútbol visitante vintage 1977 Corinthi
    "/itm/227586029074",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Charly Santos 2019/20 Jersey Away New With Tags Or
    "/itm/372480274536",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Maglia Club Santos Home Puma Aqua/Verde manica cor
    "/itm/372480274536",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Camiseta Club Santos Home Puma Aqua/Verde Manga Co
    "/itm/336854325879",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier AFC Ajax Amsterdam Jersey Men 2XL Official Umbro 1
    "/itm/336854325879",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Maglia AFC Ajax Amsterdam Uomo 2XL Ufficiale Umbro
    "/itm/336854325879",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Camiseta AFC Ajax Amsterdam Hombre 2XL Oficial Umb
    "/itm/257820984652",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier CELTIC FC FOOTBALL HOME JERSEY 1967 Cup winners XL
    "/itm/157225894937",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Camiseta de fútbol para hombre verde 2024-2025 Ara
    "/itm/327424103607",  # 2026-10-28 removed: retro: template/Santos Laguna/reproduction/outlier Ukraine NEW Jersey Euro 2024 Third Football Soccer
    "/itm/186351806800",  # 2026-10-28 removed: retro player print/reissue/wrong club/template JERSEY SOCIEDADE ESPORTIVA PALMEIRAS Home 2024
    "/itm/186351806800",  # 2026-10-28 removed: retro player print/reissue/wrong club/template MAGLIA SOCIEDADE ESPORTIVA PALMEIRAS Home 2024
    "/itm/236728829008",  # 2026-10-28 removed: retro player print/reissue/wrong club/template CORINTHIANS 1982 - SOCRATES - OFFICIAL NR HOME OLD
    "/itm/407194050745",  # 2026-10-28 removed: retro player print/reissue/wrong club/template 2012 Nike Corinthians Home Soccer Jersey Paolo Gue
    "/itm/407194050745",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Maglia Calcio Nike Corinthians Home 2012 Paolo Gue
    "/itm/116167396495",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Charly Santos Laguna Home Green & White 2022/23 So
    "/itm/277970957367",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Umbro Santos 2022 Classic Third Shirt Jersey 10 M
    "/itm/326945557450",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Gremio Suarez Jersey 2022/2023 Away Football Socce
    "/itm/327422071067",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Gremio Suarez Jersey 2022/2023 Away Football Socce
    "/itm/364316593188",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Official Umbro Gremio Third Jersey 2021 / Large / 
    "/itm/820143987524",  # 2026-10-28 removed: retro player print/reissue/wrong club/template adidas Internacional 2023/24 Away Jersey G/L Vitão
    "/itm/397582427219",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Peñarol Jersey  2023 - Peñarol Home Camiseta Local
    "/itm/358882283891",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Ad1das Ajax Amsterdam 2024/25 Home Jersey Shirt Wh
    "/itm/358882283891",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Maglia Home Ad1das Ajax Amsterdam 2024/25 Camicia 
    "/itm/358882283891",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Camiseta deportiva local Ad1das Ajax Amsterdam 202
    "/itm/147470617535",  # 2026-10-28 removed: retro player print/reissue/wrong club/template NWT Donny van de Beek Ajax 2019/2020 Adidas Home J
    "/itm/147470617535",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Maglia Home Adidas Donny van de Beek Ajax 2019/202
    "/itm/147470617535",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Camiseta deportiva local Adidas de Donny van de Be
    "/itm/358821990648",  # 2026-10-28 removed: retro player print/reissue/wrong club/template L AJAX AMSTERDAM 2020/21 2021 AWAY SHIRT ANTONY KI
    "/itm/358821990648",  # 2026-10-28 removed: retro player print/reissue/wrong club/template CAMISETA VISITANTE L AJAX AMSTERDAM 2020/21 2021 A
    "/itm/257706353864",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Sporting CP Lisbon 2017/2018 Faria Portugal Away S
    "/itm/206451738339",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Celtic FC 2008 2009 Nike Away Shirt Shunsuke Nakam
    "/itm/135619506566",  # 2026-10-28 removed: retro player print/reissue/wrong club/template FC Rangers Glasgow, Away Jersey Castore 2022/23, S
    "/itm/117371325264",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Maglia Calcio Nike Nigeria Nazionale 1999 Riedizio
    "/itm/117371325264",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Camiseta de fútbol local Nike Selección Nacional d
    "/itm/177037270943",  # 2026-10-28 removed: retro player print/reissue/wrong club/template MAGLIA AWAY FLAMENGO ADIDAS 2018-2019 AUTENTICA - 
    "/itm/177037270943",  # 2026-10-28 removed: retro player print/reissue/wrong club/template CAMISETA VISITANTE AUTÉNTICA FLAMENGO ADIDAS 2018-
    "/itm/177965419969",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Camiseta de fútbol local JAPÓN 🇯🇵 2022 - 2023 🌟Nue
    "/itm/298605281586",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Camiseta de fútbol Adidas Originals Japón 1993 loc
    "/itm/318600830294",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Camiseta de fútbol local RARA HEUNGMIN Corea del S
    "/itm/366717640892",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Camiseta de fútbol visitante MAS fes Marruecos 202
    "/itm/267681883294",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Nike Australia 2022 Olyroos U23 Home Player Issue 
    "/itm/168391212221",  # 2026-10-28 removed: retro player print/reissue/wrong club/template ⚽Jersey de fútbol local original de UCRANIA 🇺🇦 200
    "/itm/298440735808",  # 2026-10-28 removed: retro player print/reissue/wrong club/template ⚽Original UCRANIA 🇺🇦 2005-2006 Visitante Camiseta 
    "/itm/327414136823",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Camiseta Ucrania Zinchenko Euro 2021 Tercera Fútbo
    "/itm/800244995258",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Camiseta de fútbol Flamengo 2022 2023 Adidas terce
    "/itm/117225119960",  # 2026-10-28 removed: retro player print/reissue/wrong club/template Camiseta deportiva de fútbol Overmars de Boer Rijk
    "/itm/860019581311",  # 2026-10-28 removed: template seller / Santos Laguna under santos XL Santos Laguna Home Jersey 2026
    "/itm/188205496046",  # 2026-10-28 removed: template seller / Santos Laguna under santos PENAROL HOME Mens 2026 Jersey
    "/itm/377359901014",  # 2026-10-28 removed: template seller / Santos Laguna under santos PENAROL Third Mens 26 Jersey
    "/itm/267768668500",  # 2026-10-28 removed: template seller / Santos Laguna under santos JERSEY Sporting Clube de Braga Home 26-27
    "/itm/257753383887",  # 2026-10-28 removed: template seller / Santos Laguna under santos JERSEY Sporting Clube de Braga Away 26-27
    "/itm/267790169014",  # 2026-10-28 removed: template seller / Santos Laguna under santos JERSEY Sporting Clube de Braga Third 26-27
    "/itm/287291056238",  # 2026-10-28 removed: template seller / Santos Laguna under santos JERSEY GREMIO Men Home 2026
    "/itm/377579276756",  # 2026-10-28 removed: template seller / Santos Laguna under santos JERSEY Santos Third Mens 2026
    "/itm/198356546872",  # 2026-10-28 removed: template seller JERSEY X 31.52 EUR JERSEY GREMIO Hombre Visitante 2026
    "/itm/377579276739",  # 2026-10-28 removed: template seller JERSEY X 31.52 EUR JERSEY Grêmio Third Hombre 2026
    "/itm/287256293557",  # 2026-10-28 removed: template seller JERSEY X 31.52 EUR JERSEY Colo-Colo Hombre Pre Match Blanco 26
    "/itm/377579276697",  # 2026-10-28 removed: template seller JERSEY X 31.52 EUR JERSEY Palmeiras Third Hombre 2026
    # --- Daily pass 2026-10-27 ---
    "/itm/366401589669",  # 2026-10-27 removed: Norway Third Mens Jersey 26
    "/itm/377559967148",  # 2026-10-27 removed: Turkey 2026 Away Hakan Çalhanoğlu Fans Version Soccer Jersey
    "/itm/205507685598",  # 2026-10-27 removed: JERSEY Ecuador Soccer Home Mens 2025-26
    "/itm/366601434933",  # 2026-10-27 removed: MEXICO NEW 2026 Third Black Shirt Jersey (PLAYER VERSION) US
    "/itm/358535964957",  # 2026-10-27 removed: Mexico Goalkeeper Purple Mens Soccer 2026 Jersey
    "/itm/188289988536",  # 2026-10-27 removed: JERSEY Mexico 2026 Black Training Men Soccer
    "/itm/137653178567",  # 2026-10-27 removed: 2xl  NEW USA 2026 World Cup HOME Soccer JERSEY Men's . FAST 
    "/itm/137690811633",  # 2026-10-27 removed: FIFA World Cup 2026 USMNT Official away Jersey soccer
    "/itm/227504271592",  # 2026-10-27 removed: Japan 2026 WC Home Soccer Jersey Football Shirt Blue Samurai
    "/itm/358713548349",  # 2026-10-27 removed: South Korea Team World Cup 2026 Home Player Soccer Jersey Au
    "/itm/336814709698",  # 2026-10-27 removed: Morocco 2026 Away Soccer Jersey BONO no 1 for  boy size 18 -
    "/itm/188377695159",  # 2026-10-27 removed: JERSEY Senegal National Soccer Home 2026
    "/itm/178130319360",  # 2026-10-27 removed: JERSEY Senegal National Soccer Away 2026
    "/itm/205513536182",  # 2026-10-27 removed: JERSEY Nigeria Soccer Men Home 2025-26
    "/itm/127933061478",  # 2026-10-27 removed: Saudi Arabia World Cup 2026 Soccer Away Jersey Saudi Arabia 
    "/itm/198526267558",  # 2026-10-27 removed: Peru National Team 2026 Adidas Home / Away Soccer Jersey
    "/itm/860061751030",  # 2026-10-27 removed: SCOTLAND TEAM MC TOMINAY 2026 FOOTBALL SHIRT JERSEY ADIDAS A
    "/itm/147634586694",  # 2026-10-27 removed: Adidas Mexico 2026 26 Away Pre Match Warm Up Jersey Sweatshi
    "/itm/336749061909",  # 2026-10-27 removed: Norway National Team Nike 2026 World Cup Academy Pre-Match T
    "/itm/336713919730",  # 2026-10-27 removed: Maglia calcio home 2026 USMNT 
    "/itm/206433630966",  # 2026-10-27 removed: Maglia Adidas Mexico Portiere Viola Mondiali 2026 Taglia Lar
    "/itm/147634586694",  # 2026-10-27 removed: Felpa Adidas Mexico 2026 26 Away Pre Match Warm Up Jersey Tg
    "/itm/366401589669",  # 2026-10-27 removed: Camiseta Norway Third para hombre 26
    "/itm/860061751030",  # 2026-10-27 removed: CAMISETA DE FUTBOL DEL EQUIPO ESCOCIA MC TOMINAY 2026 ADIDAS
    "/itm/406991307184",  # 2026-10-27 removed: Camiseta de fútbol de México 2026 visitante
    "/itm/358535964957",  # 2026-10-27 removed: Camiseta de fútbol 2026 púrpura portero de México para hombr
    "/itm/358535965077",  # 2026-10-27 removed: Camiseta de fútbol blanca de entrenamiento de México para ho
    "/itm/287490628384",  # 2026-10-27 removed: Camiseta deportiva blanca con estrellas del equipo local Cop
    "/itm/137730018184",  # 2026-10-27 removed: 2xl La camiseta visitante de la selección masculina de Estad
    "/itm/800802099174",  # 2026-10-27 removed: Arsenal FC 2025/26 Adidas Pre Match Warm Up Shirt, Medium, E
    "/itm/336678348923",  # 2026-10-27 removed: Liverpool 2025/26 Away Jersey Nike Unreleased Prototype Rare
    "/itm/366401595519",  # 2026-10-27 removed: Norway Training template
    "/itm/137500658753",  # 2026-10-27 removed: Saudi training template
    "/itm/336857698805",  # 2026-10-27 removed: Colo-Colo under chile
    "/itm/860000435512",  # 2026-10-27 removed: Real Madrid under japon
    "/itm/840016876025",  # 2026-10-27 removed: Wales template
    "/itm/287647296527",  # 2026-10-27 removed: Wales template
    "/itm/377303534678",  # 2026-10-27 removed: Norway away template
    "/itm/287233738438",  # 2026-10-27 removed: Ecuador template
    "/itm/840016876064",  # 2026-10-27 removed: Australia template
    "/itm/960069460558",  # 2026-10-27 removed: Wales template ES
    # --- Daily pass 2026-10-26 ---
    "/itm/800830133033",  # 2026-10-26 gb retro: Inter 2010/11 away "No. 4 Zanetti" print
    "/itm/267716245904",  # 2026-10-26 removed: Monaco home 25/26 "Pogba 8" print
    "/itm/267743857026",  # 2026-10-26 removed: Frankfurt away 25/26 Knauff print
    "/itm/287475235414",  # 2026-10-26 removed: "JERSEY Mainz 05 Home 2025-26" template seller
    "/itm/167583700137",  # 2026-10-26 removed: "JERSEY Werder Bremen Third 2025-26" template seller
    "/itm/326772411859",  # 2026-10-26 removed: Leverkusen home 25/26 Hincapie print
    "/itm/820163504031",  # 2026-10-26 removed: "JERSEY OGC Nice Away 26-27" template seller
    "/itm/287625719356",  # 2026-10-26 removed: "JERSEY OGC Nice Home 26-27" template seller
    "/itm/198660179679",  # 2026-10-26 $28.98/31.31 EUR "JERSEY ..." template seller: Freiburg home 26-27
    "/itm/198660179722",  # 2026-10-26 $28.98/31.31 EUR "JERSEY ..." template seller: Freiburg away 26-27
    "/itm/198642796124",  # 2026-10-26 $28.98/31.31 EUR "JERSEY ..." template seller: Werder home 26-27
    "/itm/198642796129",  # 2026-10-26 $28.98/31.31 EUR "JERSEY ..." template seller: Werder away 26-27
    "/itm/198642796127",  # 2026-10-26 $28.98/31.31 EUR "JERSEY ..." template seller: Werder third 26-27
    "/itm/227531276341",  # 2026-10-26 $28.98/31.31 EUR "JERSEY ..." template seller: Union Berlin away 26-27
    "/itm/157089543053",  # 2026-10-26 $28.98/31.31 EUR "JERSEY ..." template seller: Augsburg home 2025-26
    "/itm/800590051249",  # 2026-10-26 $28.98/31.31 EUR "JERSEY ..." template seller: Koln third 26-27
    "/itm/327418338357",  # 2026-10-26 not a garment: Stuttgart 26/27 name+number transfer set
    "/itm/157778220518",  # 2026-10-26 Hoffenheim "home 2025-26" at 29.99 is a navy Joma shirt, not the 25/26 home
    "FBA-864K-016",  # 2026-10-26 InterStore: Internacional home 26/27 "Matheus Bahia No 6" print, filed under bahia
    "SID-02AH-374",  # 2026-10-26 SantosStore: Santos home 26/27 "Everton no7" print, filed under everton
    "SID-02AI-028",  # 2026-10-26 SantosStore: Santos away 26/27 "Everton no7" print, filed under everton
    "SID-02AM-026",  # 2026-10-26 SantosStore: Santos third 26/27 "Everton no7" Jogador print, filed under everton
    "FBA-85HN-310",  # 2026-10-26 CruzeiroStore: Cruzeiro home 26/27 "Neiser Villarreal No22" print, filed under villarreal
    "tigres-uanl-third-away-soccer-jersey-2026-27",  # 2026-10-26 FansJerseyHub: AI-generated model photo (garbled patch)
    "besiktas-away-player-version-soccer-jersey-2026-27",  # 2026-10-26 FansJerseyHub: player version
    "besiktas-home-player-version-soccer-jersey-2026-27",  # 2026-10-26 FansJerseyHub: player version
    # --- Daily pass 2026-10-25 ---
    "/itm/167710770396",  # 2026-10-25 removed: eBay GB retro Men's Football Shirt 2023-2024 Red Alban
    "/itm/127965687484",  # 2026-10-25 removed: eBay GB retro Germany Adidas DFB Jersey Shirt Techfit 
    "/itm/227224017999",  # 2026-10-25 removed: eBay GB retro NEW Adidas Andy Carroll Liverpool FC 201
    "/itm/257596638061",  # 2026-10-25 removed: eBay GB retro Manchester United - 2007 to 2008 - Home 
    "/itm/128030078156",  # 2026-10-25 removed: eBay GB retro Real Madrid ‘Raul’ 2008/09 Home Shirt BN
    "/itm/406932666436",  # 2026-10-25 removed: eBay GB retro West Ham united  2016/17  L/s away footb
    "/itm/358390800069",  # 2026-10-25 removed: eBay GB retro 2014-15 Manchester City Home Shirt [Good
    "/itm/406925830153",  # 2026-10-25 removed: eBay GB retro Manchester City 2019/20 Home Puma 125th 
    "/itm/800817859766",  # 2026-10-25 removed: eBay GB retro Sunderland Umbro Home Shirt 2008/2009 Si
    "/itm/267813290803",  # 2026-10-25 retro rejected (uruguay|away|2023): ORIGINAL URUGUAY 2023 DARIO NUÑEZ AWAY J
    "/itm/315788666161",  # 2026-10-25 retro rejected (boca|home|2020/21): Boca Juniors Home 20/21 Jersey - 10 - Ad
    "/itm/800802869348",  # 2026-10-25 retro rejected (bayern|third|2019): Bayern Munich 2019 20 Third Thomas Mulle
    "/itm/168765566410",  # 2026-10-25 retro rejected (intermilan|home|1989): Uhlsport Inter Milan 88/1989 Home Jersey
    "/itm/128122923939",  # 2026-10-25 retro rejected (acmilan|home|1990): AC Milan 1990 Home Soccer Adidas Jersey 
    "/itm/128122923939",  # 2026-10-25 retro rejected (acmilan|home|1990): Maglia Adidas AC Milan 1990 Home Soccer 
    "/itm/128122923939",  # 2026-10-25 retro rejected (acmilan|home|1990): Camiseta Adidas de fútbol local AC Milan
    "/itm/257778495778",  # 2026-10-25 retro rejected (acmilan|away|2011/12): AC Milan 2011-12 Adidas Away Soccer Jers
    "/itm/137008321297",  # 2026-10-25 retro rejected (napoli|home|1984): Napoli 1984 Home Jersey CIRIO
    "/itm/137008321297",  # 2026-10-25 retro rejected (napoli|home|1984): Maglia Napoli 1984 Home CIRIO
    "/itm/137008321297",  # 2026-10-25 retro rejected (napoli|home|1984): Camiseta local Napoli 1984 Cirio
    "/itm/131560490961",  # 2026-10-25 retro rejected (lazio|home|2017/18): SS JERSEY LAZIO OFFICIAL IMMOBILE 17 OFF
    "/itm/168797095346",  # 2026-10-25 retro rejected (fiorentina|away|1994/95): FIORENTINA Jersey AWAY Shirt 1994-95 BAT
    "/itm/168797095346",  # 2026-10-25 retro rejected (fiorentina|away|1994/95): FIORENTINA Maglia AWAY Shirt 1994-95 BAT
    "/itm/205682371364",  # 2026-10-25 retro rejected (bologna|third|2023/24): Size M - Macron Bolonia FC 1909 Third Je
    "/itm/205682371364",  # 2026-10-25 retro rejected (bologna|third|2023/24): Talla M - Macron Bolonia FC 1909 Tercera
    "/itm/178466572956",  # 2026-10-25 retro rejected (udinese|home|1991): Udinese Calcio 1991‑1992 Black White Str
    "/itm/227531276363",  # 2026-10-25 retro rejected (udinese|home|1999/00): Udinese Calcio 99-00 Home Vintage Jersey
    "/itm/227531276363",  # 2026-10-25 retro rejected (udinese|home|1999/00): Maglia Udinese Calcio 99-00 Home Vintage
    "/itm/227531276363",  # 2026-10-25 retro rejected (udinese|home|1999/00): Camiseta deportiva vintage local del Udi
    "/itm/157202049098",  # 2026-10-25 retro rejected (udinese|away|2024/25): Udinese 2024/25 Away Shirt Macron Footba
    "/itm/920024733492",  # 2026-10-25 retro rejected (dortmund|third|2023/04): Borussia Dortmund Puma Authentic Soccer 
    "/itm/920024733492",  # 2026-10-25 retro rejected (dortmund|third|2023/04): Tercera camiseta de fútbol auténtica Bor
    "/itm/137859558811",  # 2026-10-25 retro rejected (marseille|home|1996/97): BNWT 1996-1997 Marseille Original Home J
    "/itm/820093492432",  # 2026-10-25 retro rejected (hertaberlin|home|1999/00): Maglia Hertha BSC Berlino Vintage Home R
    "/itm/396273415916",  # 2026-10-25 retro rejected (jordania|away|2022/23): Air Jordan Maglia Uomo Medium Paris Sain
    "/itm/188365860044",  # 2026-10-25 retro rejected (jordania|away|2022/23): Camiseta de fútbol visitante Nike Air Jo
    "/itm/196142543982",  # 2026-10-25 retro rejected (mali|away|2023/24): MAGLIA MALI NAZIONALE CALCIO AWAY 2023-2
    "/itm/196142543982",  # 2026-10-25 retro rejected (mali|away|2023/24): JERSEY Malí Fútbol Nacional Visitante 20
    "/itm/318465365753",  # 2026-10-25 retro rejected (argentina|home|1994): ARGENTINA Maglia HOME Shirt World Cup 19
    "/itm/318465365753",  # 2026-10-25 retro rejected (argentina|home|1994): ARGENTINA Camiseta HOME Copa Mundial 199
    "/itm/156162093402",  # 2026-10-25 retro rejected (brasil|third|2023/24): VOLT VITORIA THIRD JERSEY BRAZIL SOCCER 
    "/itm/156162093402",  # 2026-10-25 retro rejected (brasil|third|2023/24): VOLT VITORIA THIRD JERSEY BRAZIL SOCCER 
    "/itm/377566702820",  # 2026-10-25 retro rejected (alemania|away|2018): Maglia Muller Germany maglia away calcio
    "/itm/377566702820",  # 2026-10-25 retro rejected (alemania|away|2018): Camiseta de fútbol visitante Muller Alem
    "/itm/377546088580",  # 2026-10-25 retro rejected (italia|home|1996/97): Maglia calcio vintage Nike uomo 1996-97 
    "/itm/377546088580",  # 2026-10-25 retro rejected (italia|home|1996/97): Camiseta deportiva de fútbol local de It
    "/itm/820262279909",  # 2026-10-25 retro rejected (rayovallecano|away|2000/01): MAGLIA RAYO VALLECANO Uomo Away 00-01
    "/itm/820262279909",  # 2026-10-25 retro rejected (rayovallecano|away|2000/01): JERSEY Rayo Vallecano Hombre Visitante 0
    "/itm/406823381400",  # 2026-10-25 retro rejected (intermilan|away|2021): Maglia Calcio 2021 Nike Inter Milan Away
    "/itm/168809486066",  # 2026-10-25 retro rejected (acmilan|third|2013/14): MILAN KAKÁ 22 Maglia THIRD 2013-2014 Cha
    "/itm/168809486066",  # 2026-10-25 retro rejected (acmilan|third|2013/14): Camiseta deportiva de fútbol Boateng Pat
    "/itm/168701996135",  # 2026-10-25 retro rejected (napoli|home|1981/82): Maglia Uomo Napoli Home 81-82 Retrò
    "/itm/366635675904",  # 2026-10-25 retro rejected (napoli|home|1995/96): Maglia Uomo Napoli Home 95-96 Retrò
    "/itm/128016428039",  # 2026-10-25 retro rejected (napoli|home|2006/07): Maglia Uomo Napoli Home 06-07 Retrò
    "/itm/188519244741",  # 2026-10-25 retro rejected (napoli|home|1999/00): Maglia Uomo Napoli Home 99-00 Retrò
    "/itm/256946423997",  # 2026-10-25 retro rejected (napoli|away|1987): Maglia Uomo Napoli Away Uomo 1987 Retrò
    "/itm/366635675876",  # 2026-10-25 retro rejected (napoli|away|1995/96): Maglia Uomo Napoli Away 95-96 Retrò
    "/itm/227494940276",  # 2026-10-25 retro rejected (torino|home|1992/93): Maglia Torino Home Uomo MAGLIA Retrò 92-
    "/itm/178466572956",  # 2026-10-25 retro rejected (udinese|home|1991/92): Maglia Udinese Calcio 1991-1992 Nero Bia
    "/itm/178466572956",  # 2026-10-25 retro rejected (udinese|home|1991/92): Camiseta deportiva vintage de casa a ray
    "/itm/326744450564",  # 2026-10-25 retro rejected (jordania|third|2024/25): Camiseta PSG 2024/25 Tercera Camiseta Co
    "/itm/326917623848",  # 2026-10-25 retro rejected (india|home|2016/17): Camiseta de fútbol rara MIFA Malasia Umb
    "/itm/196142543971",  # 2026-10-25 retro rejected (mali|third|2023/24): JERSEY Malí Fútbol Nacional Tercera 2023
    "/itm/407281737834",  # 2026-10-25 retro rejected (brasil|home|2020/21): Camiseta de fútbol local Brasil 2020/202
    "/itm/358564552934",  # 2026-10-25 retro rejected (espana|away|2024): Camiseta de fútbol visitante Rodrigo Esp
    "/itm/186897954635",  # 2026-10-25 retro rejected (italia|third|2020): CAMISETA DE FUTBOL MANGA CORTA ALESSANDR
    "/itm/175126481560",  # 2026-10-25 retro rejected (italia|third|2017/18): CAMISETA DE FUTBOL CHIEVO VERONA 2017/18
    "/itm/127517240072",  # 2026-10-25 retro rejected (inglaterra|home|1996/97): Camiseta de fútbol vintage Inglaterra 19
    "/itm/820187674420",  # 2026-10-25 retro rejected (acmilan|home|2000/02): Auténtica camiseta de fútbol local AC MI
    "/itm/236758688193",  # 2026-10-25 removed: kids old-season shirt Camiseta Nike Portugal Juvenil (Niños) Visitante T
    "/itm/236758688193",  # 2026-10-25 removed: kids old-season shirt Nike Portugal Youth (Kids) Away Jersey Taglia XS -
    "/itm/236758688193",  # 2026-10-25 removed: kids old-season shirt Nike Portugal Youth (Kids) Away Jersey Size XS - W
    "/itm/205654641868",  # 2026-10-25 removed: kids old-season shirt Youth Adidas Colombia National Away Soccer Jersey 
    "/itm/365707322869",  # 2026-10-25 removed: kids old-season shirt Nike ROBBEN Netherlands Away Soccer Jersey, 724703
    "/itm/117059476293",  # 2026-10-25 removed: kids old-season shirt Nike FC Barcelona Dri-Fit Away Gold Soccer Jersey 
    "/itm/117245933534",  # 2026-10-25 removed: kids old-season shirt Nike RB Leipzig Youth Away Soccer Jersey White Red
    "/itm/189038633703",  # 2026-10-25 removed: eBay GB print/template Nike Tottenham Hotspur 25-26 Home Jersey Football 
    "/itm/407314160429",  # 2026-10-25 removed: eBay GB print/template Hull City 26/27 Home Shirt Adult Size S-4XL Regula
    "/itm/188670369099",  # 2026-10-25 removed: eBay GB template/unverifiable 25/26 Watford FC Away Shirt
    "/itm/188343500638",  # 2026-10-25 removed: eBay GB template/unverifiable Rotherham United Football Shirt Away S-6XL Soccer 
    "/itm/336854353460",  # 2026-10-25 removed: eBay GB template/unverifiable Portsmouth Fc 2026/27 Away Shirt  Size: Large
    "/itm/267229105542",  # 2026-10-25 removed: eBay US template/print JERSEY Uruguay Soccer Home Men 2025-26
    "/itm/800260657740",  # 2026-10-25 removed: eBay US template/print Colombia Training Black Men 2026 jersey
    "/itm/317663297370",  # 2026-10-25 removed: eBay US template/print Boca Juniors 25/26 Third Jersey  S-4X Read Descrip
    "/itm/287603243988",  # 2026-10-25 removed: eBay US template/print JERSEY Boca Juniors Mens 26 training White
    "/itm/327339124089",  # 2026-10-25 removed: eBay US template/print 26/27 Adidas F.C. Bayern Munich Harry Kane #9 Home
    "/itm/327339202581",  # 2026-10-25 removed: eBay US template/print 26/27 Puma AC Milan Rafael Leão #10 Away Jersey - 
    "/itm/820150377980",  # 2026-10-25 removed: eBay US template/print PUMA AC Milan 26/27 Third Jersey XL Black Red Offi
    "/itm/327339104259",  # 2026-10-25 removed: eBay US template/print 26/27 Puma Borussia Dortmund Felix Nmecha #8 Home 
    "/itm/188396370133",  # 2026-10-25 removed: eBay US template/print JERSEY Eintracht Frankfurt Mens Away 26-27
    "/itm/188396370095",  # 2026-10-25 removed: eBay US template/print JERSEY Borussia Monchengladbach Soccer Mens Away 2
    "/itm/336670827236",  # 2026-10-25 removed: eBay US template/print JERSEY Olympique Lyonnais Home 26-27
    "/itm/117226632378",  # 2026-10-25 removed: eBay US template/print Adidas Olympique Lyonnais 2025/26 Away Jersey #4 P
    "/itm/287659894924",  # 2026-10-25 removed: eBay US club under national key/template Penarol 2026 Pinerolo Third Soccer Jersey  Uruguay
    "/itm/198037550224",  # 2026-10-25 removed: eBay US club under national key/template Umbro Deportes Tolima Colombia 2026 Third Jersey. 
    "/itm/287667926403",  # 2026-10-25 removed: eBay US club under national key/template JERSEY Udinese Mens Third 26-27
    "/itm/227502518457",  # 2026-10-25 removed: kids Ronaldo print set Conjunto corto y camiseta de fútbol local roja Por
    "/itm/389556534429",  # 2026-10-25 removed: kids Kipsta generic Maglia Calcio Nuova Con Etichetta Import Italia Yo
    "/itm/188740974722",  # 2026-10-25 removed: eBay ES template/untitled Camiseta visitante portero España 2026 (LEER DESCR
    "/itm/366635675879",  # 2026-10-25 removed: eBay ES template/untitled Camiseta Napoli Tercera Hombre 26-27
    "/itm/287667926510",  # 2026-10-25 removed: eBay ES template/untitled Camiseta Atalanta Hombre Tercera 26-27
    "/itm/227494939957",  # 2026-10-25 removed: eBay ES template/untitled JERSEY Fiorentina Home Hombre 26-27
    "/itm/287667926397",  # 2026-10-25 removed: eBay ES template/untitled JERSEY Bologna Hombre Visitante 26-27
    "/itm/188768755562",  # 2026-10-25 removed: eBay IT T-shirt portiere Nike France FFF 2026 Mondiali tag
    "/itm/147461034369",  # 2026-10-25 removed: eBay IT Maglia calcio uomo 2026 Puma Portugal Home Ronaldo
    "/itm/267227645777",  # 2026-10-25 removed: eBay IT MAGLIA URUGUAY calcio away uomo 2025-26
    "/itm/287475227101",  # 2026-10-25 removed: eBay IT MAGLIA Maglia Napoli Champions League Home Uomo 20
    "/itm/366635675894",  # 2026-10-25 removed: eBay IT MAGLIA Napoli Shirt Away Uomo 26-27
    "/itm/227494940139",  # 2026-10-25 removed: eBay IT MAGLIA Torino Home Uomo 26-27
    # --- Daily pass 2026-10-24 ---
    "/itm/900037096522",  # 2026-10-24 removed: eBay GB ipswich home 26.7 template price
    "/itm/336838397745",  # 2026-10-24 removed: eBay GB ipswich away long sleeve
    "/itm/189040233381",  # 2026-10-24 removed: eBay GB manutd away B.Fernandes print
    "/itm/307243550282",  # 2026-10-24 removed: eBay GB chelsea home 26/27 "M-4XL" template
    "/itm/307243548233",  # 2026-10-24 removed: eBay GB chelsea away 26/27 "M-4XL" template
    "/itm/128148769242",  # 2026-10-24 removed: eBay GB chelsea third Estevao 41 print
    "/itm/336860481098",  # 2026-10-24 removed: eBay GB leeds third 26/27 26.7 template
    "/itm/860051179507",  # 2026-10-24 removed: eBay GB nottinghamforest away 21.49 template
    "/itm/188970087056",  # 2026-10-24 removed: eBay IT sunderland-home O'Nien print
    "/itm/840048243041",  # 2026-10-24 removed: eBay IT mancity-away 26/27 Haaland print
    "/itm/188709964811",  # 2026-10-24 removed: eBay IT everton-home Grealish print
    "/itm/407300442811",  # 2026-10-24 removed: eBay IT nottinghamforest-home vague "S Rubins" listing
    "/itm/336728341808",  # 2026-10-24 removed: eBay IT mancity-home 21.78 EUR "replica" listing
    "/itm/257793719893",  # 2026-10-24 removed: eBay IT westham-away women's size 20
    "/itm/257592383680",  # 2026-10-24 removed: eBay westham-home Lamadrid print
    "/itm/168810477767",  # 2026-10-24 removed: eBay atleticomadrid-third 130 USD untitled listing
    "/itm/298718317443",  # 2026-10-24 swap reverted: Hummel "Betis Sevilla" mislabeled Betis away as Sevilla third/Betis third
    # --- Daily pass 2026-10-23 ---
    "adidas_ji6815_easpnk",  # FootStoreES intermiami-home-women: Messi print, new p= id each pull
    # --- Daily pass 2026-10-22 ---
    "/itm/137803693095",  # 2026-10-22 swap reverted: Croatia Home Mens Jersey 27 template
    "/itm/137803693140",  # 2026-10-22 swap reverted: Croatia Away Mens Jersey 27 template
    "/itm/168747599525",  # 2026-10-22 swap reverted: Uruguay home D. Nunez print
    "/itm/287543846069",  # 2026-10-22 swap reverted: Colombia away Richard Rios print
    "/itm/318617147544",  # 2026-10-22 swap reverted: Indonesia home Beckham print
    "/itm/327339220167",  # 2026-10-22 swap reverted: PSG home Dembele 10 print
    "/itm/377559953777",  # 2026-10-22 swap reverted: France home template
    "/itm/800668668863",  # 2026-10-22 swap reverted: Argentina home MESSI 10 print
    "p=46363346618",  # FootStoreES intermiami-home-women: Messi print
    "p=46309373604",  # FootStoreES alemania-third-women: long-sleeve swap +10%
    "lewandowski-9-barcelona-away-soccer-jersey-2025-26-ucl",  # FansJerseyHub bar-away-2025: Lewandowski print swapped in
    "p=46381749566",  # FootStoreES estunis-third-202526: Pro version 108 EUR swapped over the 62 EUR one
    "p=46394661338",  # ForumSport argelia-prematch-2026: +12% swap, different title
    "sc-freiburg-away-soccer-jersey-2026-27",  # FansJerseyHub freiburg-away: only source, dropped 10-21 too
    "rayo-vallecano-home-soccer-jersey-2026-27",  # FansJerseyHub rayo-home: AI-generated photo
    # --- Daily pass 2026-10-21 ---
    "/itm/137367102206",  # 2026-10-21 removed: Iraq Third Mens Soccer Jersey 26-27
    "/itm/137367102206",  # 2026-10-21 removed: Maglia calcio uomo Iraq Third 26-27
    "/itm/137367103383",  # 2026-10-21 removed: Camiseta de fútbol Iraq Home para hombre 26-27
    "/itm/168545513809",  # 2026-10-21 removed: MAGLIA Albania Nazionale Calcio Home Uomo 2026
    "/itm/178130326165",  # 2026-10-21 removed: Maglia calcio uomo Iraq Away 26
    "/itm/189038633993",  # 2026-10-21 removed: Nike Tottenham Hotspur 25-26 Home Jersey Football 
    "/itm/226911943721",  # 2026-10-21 removed: Camiseta de fútbol local para hombre Joma Honduras
    "/itm/226911943721",  # 2026-10-21 removed: Maglia calcio Joma Honduras uomo home 2023 taglia 
    "/itm/306863423098",  # 2026-10-21 removed: James Maddison Signed Tottenham 2025/26 Away Jerse
    "/itm/307216539260",  # 2026-10-21 removed: Germany National Team adidas 2026 Third Replica Je
    "/itm/336519606315",  # 2026-10-21 removed: Maglia Nazionale Paraguay Home 2026
    "/itm/358802487952",  # 2026-10-21 removed: Camiseta Albania Fútbol Nacional Visitante Hombre 
    "/itm/388116655431",  # 2026-10-21 removed: Maglia calcio Umbro Guatemala Home giovanile 25/26
    "/itm/389530893480",  # 2026-10-21 removed: Maglia calcio Umbro El Salvador Home giovanile 25/
    "/itm/398446335010",  # 2026-10-21 removed: Camiseta local FC SCHALKE 04 2026/2027 Jersey 26/2
    "/itm/398446335010",  # 2026-10-21 removed: Maglia home FC SCHALKE 04 2026/2027 jersey 26/27 h
    "/itm/800017254829",  # 2026-10-21 removed: JERSEY Uzbekistan Soccer Away Men 2026
    "p=46363351639",  # FootStoreES intermiami-home-women: Messi print (title "Messi")
    "napoli-third-away-euro-jersey-2026-27",  # FansJerseyHub napoli-third-202627: "Euro Jersey" variant, not the league kit
    "fenerbahce-home-player-version-soccer-jersey-2026-27",  # FansJerseyHub: player version
    "fenerbahce-away-player-version-soccer-jersey-2026-27",  # FansJerseyHub: player version
    "neymar-jr-10-santos-fc-away-soccer-jersey-full-sponsor-set",  # FansJerseyHub: Neymar print
    # --- Daily pass 2026-10-10, eBay US/IT/ES/GB ---
    "/itm/267746188311",  # eBay GB croacia-retro-2020-away: Modric #10 print
    "/itm/267768253339",  # eBay GB inglaterra-retro-2002-home: "Retro Replica" reproduction
    "/itm/178492026437",  # eBay GB italia-retro-202021-home: Pellegrini print
    "/itm/227214053818",  # eBay GB napoli-retro-202122-third: Insigne #24 print
    "/itm/358145490814",  # eBay GB santos-retro-2023-home: Soteldo #10 print
    "/itm/257768261719",  # eBay GB brasil-retro-2002-away: "Retro Shirt" reproduction
    "/itm/389374314754",  # eBay GB mexico-retro-202425-home: PACHUCA (club) under mexico
    "/itm/298607294774",  # eBay GB paisesbajos-retro-2014-away: Robben print
    "/itm/157198182513",  # eBay GB portugal-retro-202021-away: photo shows RONALDO 7 on the back
    "/itm/318766836762",  # eBay GB psg-retro-201718-home: Neymar Jr print
    "/itm/177274889152",  # eBay GB alemania-retro-1984-away: "Retro Shirt" reproduction
    "/itm/257616258237",  # eBay GB arsenal-retro-2004-home: custom names & numbers
    "/itm/800436971183",  # eBay GB italia-retro-1994-home: Baresi SIGNED
    "/itm/377453945244",  # eBay GB hellasverona-retro-202021-home: matchworn Lasagna
    "/itm/135606934979",  # eBay GB barcelona-retro-199597-home: Kappa reissue
    "/itm/336417905375",  # eBay GB burnley-retro-2023-home: signed
    "/itm/398369261469",  # eBay GB croacia-retro-1998-away: "Retro Replica" reproduction
    "/itm/188545338598",  # eBay GB manutd-retro-2022-third: women's cut
    "/itm/366669483601",  # eBay GB orlandocity-retro-2024-away: Jansson 6 print
    "/itm/128081426122",  # eBay GB peru-retro-2024-away: Guerrero 9 print
    "/itm/800755283084",  # eBay GB realmadrid-retro-201112-home: CR7 Ronaldo print, "Retro"
    "/itm/800635311303",  # eBay GB realmadrid-retro-201112-third: "Retro" GBP21 likely reproduction
    "/itm/326727163589",  # eBay GB sunderland-retro-199799-home: signed
    "/itm/366655212760",  # eBay GB parmacalcio-retro-201213-home: signed
    "/itm/168715654561",  # alnassr|home: player -- Camiseta de fútbol local Adidas Al Nassr FC Ronaldo 2025/26 
    "/itm/137567416561",  # alnassr|home: print -- Camiseta deportiva Adidas Youth XL Al-Nassr FC Cristiano Ron
    "/itm/820212129145",  # alnassr|third: print -- RONALDO #7 AL NASSR FC 2026/27 TERCERA CAMISETA VERSIÓN PART
    "/itm/366356525636",  # millwall|third: print -- Millwall 2025/26 Third Shirt L - Cooper 5 - New - Never Worn
    "/itm/168541553922",  # redstarbelgrade|away|2006: print -- RED STAR BELGRADE 2006 2008 AWAY FOOTBALL SHIRT SIZE XL ADUL
    "/itm/147481438150",  # redstarbelgrade|third|2023/24: print -- Red Star Belgrade 2023/24 Dragovic #15 Third Jersey M
    "/itm/388609242130",  # lafc|home|2018: print -- adidas LAFC Men's Home Jersey 2018 Legend Beitashour #3 - Bl
    "/itm/389039314292",  # lafc|away|2021/22: print -- adidas Los Angeles FC Away Jersey 21/22 Chicho #9 Medium - B
    "/itm/307046059266",  # youngboys|away|2004/05: print -- Camiseta de fútbol Gems Young Boys 2004/05 visitante Gems ma
    "/itm/187339415640",  # realvalladolid|away|2022/23: print -- Camiseta Adidas Real Valladolid 22/23 Visitante Auténtica - 
    "/itm/125420813796",  # hullcity|home|2004: print -- Camiseta Hull City FC (Retro) - Camiseta local 2004 de Diado
    "/itm/298146730742",  # speziacalcio|home|2021/22: print -- CAMISETA DE FUTBOL LOCAL SPEZIA CALCIO NUEVA CON ETIQUETA 20
    "/itm/188575227273",  # jskabylie|home|2006/07: player -- Maglia Vintage JS KABYLIE Home Retrò H. Yacef JSK Peugeot 20
    "/itm/188639833748",  # jskabylie|away|2005/06: print -- Autentica maglia LOTTO Italia JS KABYLIE JSK Away HARKAT 5 2
    "/itm/158285097257",  # jamaica|away|2016/17: print -- Camiseta visitante Jamaica 2016/17 #10 Marley mediana Romai 
    "/itm/800123869622",  # panama|home|2018: print -- Camiseta de fútbol local New Balance Panamá 2018 Román Torre
    "/itm/158236911481",  # sudafrica|away|2018/19: print -- Camiseta 2018/19 Sudáfrica Visitante #10 TSHABALALA Mediana 
    "/itm/168511209748",  # sudafrica|away|2010/11: print -- CAMISETA DE FUTBOL INGLATERRA 2010 2011 VISITANTE TALLA S (3
    "/itm/157788295750",  # fenerbahce|third|2021/22: print -- Tercera camiseta 2021/22 Fenerbahce #10 Mesut Ozil mediana P
    "/itm/187852566719",  # galatasaray|home|2009/10: print -- Camiseta de fútbol Adidas original local Milan Baros #15 Gal
    "/itm/158174521156",  # galatasaray|home|2021/22: print -- Camiseta local 2021/22 Galatasaray #9 Falcao pequeña Nike fú
    "/itm/158174522633",  # galatasaray|away|2021/22: print -- Camiseta deportiva visitante 2021/22 Galatasaray #9 Falcao p
    "/itm/357579249448",  # alnassr|third|2023/24: player -- Camiseta Cristiano Ronaldo Al Nassr 23/24 Tercera Equipación
    "/itm/366503220806",  # millwall|away: only photo is the sealed bag
    "/itm/147401086704",  # haiti|home: listing sells home AND away
    "/itm/188632216998",  # galatasaray|home: Nike = pre-2023, ficha is Puma
    "/itm/146489669822",  # lafc|home|2010: LAFC did not exist in 2010
    "/itm/227406178289",  # costarica|home|2024: player name
    "/itm/226792882413",  # costarica|away|2018: player name
    "/itm/156275947947",  # venezuela|home|2024/25: sells home AND away
    "/itm/177391779552",  # venezuela|away|2015: player name
    "/itm/406958920660",  # granada|home|2022: player name
    "/itm/168011643810",  # sampdoria|home|1993/94: 28.98 template repro
    "/itm/377343944931",  # sampdoria|home|2003/04: 28.98 template repro
    "/itm/168085769361",  # hullcity|home|1981/82: 31-EUR template repro
    "/itm/185938295409",  # jamaica|away|2015/16: damaged logo
    "/itm/157639194865",  # hungria|home|2022/23: asian sizes, likely fake
    "/itm/317921166118",  # venezuela|away|2012: CLUB under national key
    "/itm/303514481339",  # fenerbahce|away|2018/19: crest unreadable, kids-size cut
    # --- Daily pass 2026-10-09, eBay current ---
    "/itm/800400177797",  # vascodagama|training: sleeveless training VEST, not a shirt
    "/itm/137617437632",  # egipto|away: "Salah" print, big #10 on the front
    "/itm/267226990279",  # eBay GB china-retro-2018-home: ELME Beijing Sport University team shirt, not the national kit
    "/itm/198447450653",  # ghana|away: bagged custom/bootleg set with a seller sticker, no brand mark
    # 2026-10-04, Pro:Direct UK: mined as `escocia|home` but this is
    # SCOTLAND RUGBY, not football -- Macron (SRU supplier), "Arnold Clark"
    # (SRU sponsor), the thistle crest and stag-antler sleeves. The football
    # shirt on file is adidas with the SFA lion rampant. Classic
    # rugby-shares-a-team-name false positive; only the photo settles it.
    "macron-scotland-26-27-home-replica-shirt-navy-mens-replica-1043581",

    # 2026-10-04: mined under `ajax|third|2023`, but the title names TWO teams
    # ("Adidas Jamaica Third ... Bob Marley ... Ajax") and the only photo is
    # BACK-ONLY, so the crest -- the one thing that would settle it -- is not
    # visible. Carries a "BOB MARLEY 10" name print on top. Unverifiable by the
    # documented standard, so it goes regardless of which team it really is.
    "/itm/405840571001",

    # --- Daily pass 2026-10-04, RETRO candidates ---
    # Clubs mined under a NATIONAL-TEAM key (scan-invisible, see above):
    "/itm/406991751356",  # ecuador|home|1999: LDU Quito (CLUB) under `ecuador`, + player name Hurtado
    "/itm/184553760599",  # noruega|away|2011: Valerenga (CLUB) under `noruega`
    "/itm/157900157992",  # suiza|home|2011/12: FC Sion (CLUB) under `suiza`
    "/itm/317755329787",  # ucrania|home|2020/21: Dynamo Kiev (CLUB) under `ucrania`
    # Player-printed shirts, not the plain kit:
    "/itm/136594309990",  # ajax|home|2013/14: player print "Klaassen #18"
    "/itm/158202538381",  # estadosunidos|away|2005: USWNT (women) + player print "Wambach #20"
    "/itm/278406729350",  # feyenoord|away|2023/24: player print "#29 GIMENEZ"
    "/itm/146449720468",  # suecia|home|2016/17: player print "#9 Kallstrom"
    # Caught only by the PHOTO, not the title:
    "/itm/168742635584",  # australia|home|2019: WOMEN'S cut -- 2019 was the Women's World Cup (Matildas); fitted silhouette
    "/itm/168648135484",  # belgica|away|2020/21: player print "#15" (Meunier) across the chest
    "/itm/358383013072",  # mexico|away|1986: modern adidas ORIGINALS reproduction sold as retro, $31 new

    # --- Daily pass 2026-10-04, KIDS picks ---
    # Club Santos Laguna (Mexico) under `santos` (= Santos FC Brazil here)
    # AGAIN, this time in the kids set -- crest, Soriana/Penoles sponsors.
    "/itm/388517730284",
    # USWNT 2019 AWAY ("ONE NATION ONE TEAM", 4 stars over the shield) filed
    # as the MEN'S `estadosunidos|home` kids shirt -- wrong team AND wrong kit.
    "/itm/136725794185",
    # Not a garment of the right kind at all: a cotton graphic TEE with a
    # "MEXICO" wordmark print, no kit design. The Italian title said
    # "Maglietta" (t-shirt), not "maglia" -- only the photo settled it.
    "/itm/398057729349",

    # --- Daily pass 2026-10-04 ---
    # Clubs mined under a NATIONAL-TEAM key. team_collision_scan.py is
    # structurally blind to these: none of these clubs is in TEAM_PATTERNS,
    # so the scan can only ever report collisions between teams it knows.
    # The tell is always the title, never the key (see 2026-10-03 notes).
    "/itm/298727004635",  # Shakhtar Donetsk filed under `ucrania` (Ukraine)
    "/itm/158275613938",  # FC Basel filed under `suiza` (Switzerland)
    # Club Santos Laguna (MEXICO) mined under `santos`, which in this
    # catalog is Santos FC (BRAZIL, the Rakuten store). Same-name club in
    # a different country -- a new instance of the cross-name collision class.
    "/itm/137752536611",  # Santos Laguna home
    "/itm/137752536610",  # Santos Laguna away
    # Player-printed shirts (name+number on the back), not the plain kit.
    "/itm/168597426484",  # Ajax third, "Ko Itakura #4"
    "/itm/820191956714",  # Mexico home, "Raul Jimenez"
    "/itm/137789428926",  # Belgium away, "De Bruyne #7"
    # Turkey home: title hid it as "stampa marmo audace #10", but the photo
    # is a BACK-ONLY shot of a CALHANOGLU #10 print -- both drop classes at
    # once, and only the photo settled it.
    "/itm/117411173236",
    # Kids shirt leaking into the men's current set: "GIOVANI/BAMBINI XL 15-16".
    "/itm/227441091139",  # Chile home, youth sizing

    # Wales home 2025/26: title says "NWT ADIDAS" but Wales's real
    # supplier is Macron (confirmed by this same product's legit
    # SportIsGoodFR offer) -- wrong/mismatched eBay listing.
    "/itm/206250291403",
    # Germany away 2026: low-trust eBay listing, generic stock-model
    # photo, user flagged as not trustworthy (2026-08-09 corrections doc).
    "/itm/406991565559",
    # Mexico home 2026: same pattern as above.
    "/itm/406991287114",
    # PlanetFoot Real Madrid Bellingham away 2024/25 "Replica": unlicensed
    # replica, user wants only real-brand products.
    "maillot-real-madrid-exterieur-bellingham-homme-2024-25-replica",
    # Albania home 2024: same no-visible-brand-logo red flag as the
    # Germany/Mexico/Brazil eBay listings above -- user flagged by photo
    # (2026-08-10).
    "/itm/236671403906",
    # El Salvador away 2023 / Guatemala home+away 2023/24: same generic
    # no-crest-no-brand template, confirmed by photo (2026-08-10).
    "/itm/277616599695",
    "/itm/277385867203",
    "/itm/277431029544",
    # Valencia CF home 2019/20 "Puma": photo shows the real Valencia
    # crest but no Puma logo anywhere despite the title (2026-08-10).
    "/itm/406861504071",
    # USA home 2026 "Puma": actually IconSports, a generic fan-merch
    # brand, not the team's real supplier Nike (2026-08-10).
    "/itm/267737837514",
    # Man City prematch 2024/25 "Flaxen": both available product photos
    # (front and back listing images) only show the back of the shirt --
    # no visible Puma logo or club crest on either, confirmed by photo
    # (2026-08-10). Unlike the same line's "Granola" colourway (which
    # does show both clearly), this specific listing's own photos never
    # show the front, so it can't be trusted.
    "2024-2025-man-city-prematch-ss-shirt-flaxen-425784",
    # Denmark goalkeeper "86": genuine 1986 heritage reissue, same
    # bare-2-digit-suffix class documented in the README (2026-08-11).
    # FootStoreES lists this same product as several separate rows (one
    # per size), each with its own p= id -- list every variant id, since
    # the exclusion check runs per-row before size-grouping.
    "p=45204856699",
    "p=45195661895",
    "p=45195661896",
    "p=45195661897",
    # Same Denmark goalkeeper "86" heritage reissue, FootStoreFR's own
    # listing (different link shape -- ued= merchant slug, shared across
    # its size variants unlike FootStoreES's per-size p= ids above).
    # Blocklisted by the bare hummel style code, not the FR slug: the
    # slug never appears in FootStoreES's link (unstable p= id) nor in
    # its image URL (".../2025_09_hummel_222880-3389_2.jpg"), so the ES
    # side kept resurfacing every pass (3 in a row to 2026-10-02) while
    # only the FR side stayed blocked. The style code is in both.
    "222880-3389",
    # Croatia "prematch" 2026 (adidas KF4656): real HNS crest, but the
    # chest mark is the adidas ORIGINALS TREFOIL -- a lifestyle piece,
    # not a match jersey (5th instance of that class, 2nd pass for this
    # exact shirt). Same reasoning as above for using the style code:
    # it appears in FootStoreFR's ued= slug AND in both stores' image
    # filenames, where the unstable p= id does not.
    "kf4656",
    # BSTN IT adidas heritage reissues: Man Utd "90/92" (SKU JM5495) and
    # Liverpool "95" (SKU KA8093) away jerseys -- same bare-2-digit-suffix
    # retro class as Denmark 86 above, one row per size with a different
    # p= id each (2026-08-11).
    "p=44509578130",
    "p=44509578131",
    "p=44509578132",
    "p=44509578133",
    "p=44245437967",
    "p=44245437968",
    "p=44245437969",
    "p=44245437970",
    "p=44245437971",
    # Same Man Utd "90/92" heritage line, long-sleeve variant (SKU JM5498).
    "p=44509578137",
    # DeporteOutlet S.S. Lazio "125 anos" anniversary shirt: white special
    # edition, not the real sky-blue home kit -- same anniversary-edition
    # class already documented in the README (2026-08-11). Two separate
    # aw_product_ids carry this same SKU (MIZP2GABX75) in the feed.
    "p=44084163809",
    "p=44084163810",
    # Futbol Factory "Camiseta de portero Luanvi Santos": "Santos" here is
    # Luanvi's own generic teamwear product-line name, not a reference to
    # Santos FC (the Brazilian club) -- confirmed by the real product page
    # ("linea Santos de Luanvi"), no crest/club branding at all, EUR 14-29
    # price far below any real official jersey. TEAM_PATTERNS' bare
    # "santos" match false-positived on this (2026-09-09).
    "comprar-camiseta-de-portero-luanvi-santos",
    # Scotland (escocia) "Maillot Domicile/Exterieur Ecosse" on Sport is
    # Good FR/ES: these are Scotland RUGBY shirts (Macron, thistle crest of
    # Scottish Rugby, Arnold Clark sponsor), not the football team's kit --
    # Scotland football is made by adidas with the SFA crest. Nothing in
    # the title says rugby, so only a link blocklist catches them
    # (2026-09-10). The 2025/26 one had already slipped into
    # escocia-home-202526 as an offer and was removed in the same pass.
    "600150270001-maillot-domicile-ecosse",
    "600150350001-maillot-exterieur-ecosse",
    "400070810001-maillot-domicile-ecosse",
    # Sport is Good / Foot-Store "Camiseta sin mangas de entrenamiento
    # Sudafrica": Springbok crest = South Africa RUGBY, not Bafana Bafana
    # (SAFA crest), and it's a sleeveless training vest, not a jersey
    # (2026-09-10).
    "p=45800189009",
    # Forum Sport "Spyro porto camiseta portero": "porto" is the Spyro
    # goalkeeper line's colourway/model name -- plain black shirt, no FC
    # Porto crest or any club branding at all (2026-09-10).
    "p=30043170455",
    # FansJerseyHub Birmingham City "2026/27" home+away: actually mid-2000s
    # Coral-sponsor retro reissues (old Nike template, collar) mislabelled
    # with the current season -- the real 2025/26 kit (Undefeated sponsor)
    # is already on file (2026-09-10).
    "birmingham-city-f-c-home-soccer-jersey-2026-27",
    "birmingham-city-fc-away-soccer-jersey-2026-27",
    # Foot-Store ES "Jordan"-branded items landing on the Jordania (Jordan
    # national team) key: a PSG training top and a Brasil goalkeeper shirt,
    # both matched only because of the Jordan BRAND name in the title
    # (2026-09-10).
    "p=45010082048",
    "p=44645300845",
    # eBay Crvena Zvezda (Red Star Belgrade) "26-27" home + away: real
    # Macron design and crest, but $28.98 for a current-season licensed
    # shirt (retail ~EUR 75), no brand named in the title and the usual
    # grey-carpet dropship photo -- same low-trust replica class as the
    # Germany/Mexico/Albania listings above (2026-09-10).
    "/itm/287439126604",
    "/itm/187781985149",
    # Inter Store "Camisa Internacional Basic Home Vermelha": licensed
    # casual/fan raglan tee (no supplier branding, no sponsor), not the
    # adidas match jersey already on file (2026-09-10).
    "T70-2195-016",
    # Nike style IF3900, both colourways (-417 blue, -741 yellow): the
    # "Maillot Gardien Brasil Jordan Coupe du Monde 2026" is a Jordan x
    # Brasil LIFESTYLE collab (mesh panels, a big "23", no CBF goalkeeper
    # kit anywhere near it), not the real Nike GK shirt already on file
    # under brasil|goalkeeper (2026-09-11). Matched on the style code
    # because the Awin `pclick.php?p=` id is not stable -- the code shows
    # up in the image URL at every store carrying it.
    "if3900",
    # Inter Store "Camisa Betel Internacional Basic Home Masculina - Preto":
    # the same licensed casual raglan tee class as T70-2195-016 above, just
    # a different colourway/SKU -- plain black, small crest, no supplier
    # branding, no sponsor (2026-09-11).
    "0NN-086Z-006",
    # --- 2026-09-11 eBay batch -------------------------------------------
    # Same low-trust dropship class as the Crvena Zvezda pair above: a real
    # crest and a real current design, but a flat $28.98 for a licensed
    # current-season shirt, no brand named in the title, and the seller's
    # house mannequin-against-patterned-wall photo. Unlike the Awin feed
    # items, eBay item ids ARE permanent, so a link blocklist holds here.
    "/itm/800590051308",  # Schalke 04 third 26/27
    "/itm/168388086797",  # EC Bahia away 2026
    "/itm/366635675880",  # Cagliari home 26/27
    "/itm/178130297912",  # Bosnia away 26/27
    # Unlicensed sublimation mockup, the "Personalized LIGA MX ... 3D"
    # family already covered by EXCLUDE_RE -- this one says "Custom ...
    # Design 3D Shirt" instead, so the regex missed it. Flat render, not a
    # photograph of a real garment.
    "/itm/128012293878",  # "Custom LIGA MX Pumas UNAM 2026 Third 3D"
    # No federation crest and no brand anywhere: a plain blue polo with
    # "ES" screen-printed on the chest, sold as El Salvador's home kit.
    "/itm/147430904083",
    # "2026/2027 Spain Lamine Yamal #19 Home ... Player Version": no adidas
    # mark anywhere and the design doesn't match Spain's real 2026 kit --
    # a name-and-number replica, not the federation shirt.
    "/itm/398378887588",
    # Deportivo Cali's Hillside third kit (WPlay.co sponsor, Cali crest)
    # listed with "Colombia" in the title, so it landed on the colombia
    # national-team key. Cross-team, not low-trust.
    "/itm/198562275583",
    # France "third" 2026/27 on Sport is Good ES/FR (adidas KG7525, pink):
    # this is the FRENCH HANDBALL federation shirt, not football --
    # FFHandball's crest (rooster head over "FRANCE" with the world-title
    # stars), Caisse d'Epargne sponsor, and adidas as supplier, whereas
    # France football is Nike with the FFF shield crest. Nothing in the
    # title says handball, so only a link blocklist catches it
    # (2026-09-20). Same class as the Scotland rugby shirts above.
    "kg7525",
    # --- 2026-09-20 daily pass, eBay current picks ---
    # Wrong team (collision scan): Club America under `israel` (the player
    # is Israel Reyes -- same first-name class as 2026-09-18), a Jordan-BRAND
    # Brazil GK under `jordania`, River Plate 25/26 under `argentina`, Celtic
    # 25/26 third under `escocia`, Colo-Colo's GK shirt under `chile` (it is
    # kept, correctly keyed, as colocolo-goalkeeper-2026).
    "/itm/327313517577",
    "/itm/257688449386",
    "/itm/298679954652",
    "/itm/287594710447",
    "/itm/336798001750?_skw=Chile",
    # PSG third (Dembele #10, Ligue 1 champion patch, $250, grey-wood-table
    # reseller) listed as "France PSG" -> landed on `francia`. It had ALREADY
    # made it in as the only offer of francia-third-2026, which was deleted
    # this pass -- the "check whether an older one of the same class is
    # already in the catalog" rule from 2026-09-10.
    "/itm/407106708110",
    # Chelsea: blue/yellow collared Nike shirt with the OLD yellow-lion crest
    # and no sponsor -- a retro/anniversary release titled "Home Kit
    # 2026-2027". Retro-titled-as-current.
    "/itm/128074862658",
    # Man Utd "goalkeeper 2025/26" (JP3055): adidas ORIGINALS green terrace
    # tee (trefoil logo, Snapdragon print), not a goalkeeper jersey.
    # Wrong item type.
    "/itm/377068395435",
    # Japan "prematch" JFA 2026: adidas Originals black/white lifestyle tee
    # (trefoil), not a pre-match training jersey. Wrong item type.
    "/itm/398394562324",
    # Turkey "away 26/27": Nike WHITE kit with the marbled red chest band --
    # that is Turkiye's older HOME shirt, shot on the artificial-grass
    # backdrop the replica shops use, one listing covering "Size L and M".
    "/itm/298488193990",
    # Flamengo "home 2026/27" at $49.90: the listing photo is AI-GENERATED --
    # garbled adidas wordmark, mush where the neck label text should be, an
    # impossible floating shadow. New false-positive class; the crest and
    # colours look right, which is exactly why only looking at the photo
    # catches it.
    "/itm/358228921300",
    # Iraq "third 2026": real JAKO design and Iraq FA crest, but $28.30 on
    # the metal-grid replica-shop backdrop, and iraq-third-202627 is already
    # on file. Low-trust replica class.
    "/itm/198412972303",
    # Sao Paulo "third 26" at $28.98 -- the documented template seller whose
    # one-per-team+type titles all claim the next season (2026-09-18).
    "/itm/366665938534",
    # Columbus Crew "26/27 Authentic" -- the 2022/23 shirt (jock tag reads
    # "23") re-listed as current for the third time (09-15, 09-22, 09-24).
    "/itm/117344996491",
    # Flamengo "2026/27" at $49.90 -- AI-generated listing photo (floating
    # shirt, garbled hem text, no sponsors), same class as 09-20/09-22.
    "/itm/358228921300",
    # Chelsea "Home Kit 2026-2027 Authentic EPL" -- a 2015 Nike women's-cut
    # polo, style code 819607-L10A on the hem tag (2026-09-24).
    "/itm/128074862658",
    # Turkiye "2026/27 away" -- Turkey's white HOME kit on the artificial-
    # grass replica backdrop, same class as 09-20/09-22.
    "/itm/298488193990",
    # Japan "2026 World Cup Pre Match" -- adidas Originals JFA lifestyle tee
    # (trefoil logo), same class as the 09-20 drop.
    "/itm/398394562324",
    # NY Red Bulls kids "away" -- adidas DN2956, Climalite branding (~2019),
    # the exact shirt flagged on 09-15; kids blocks hardcode season 2026 so
    # an undated old shirt would be filed as current (2026-09-24).
    "/itm/137594301457",
    # Penarol home 2024 -- footyheadlines.com-watermarked press render as the
    # listing photo, same seller/class as the 09-22 drop (2026-09-24).
    "/itm/397901284083",
    # Eslovaquia home+away (Deporte Outlet / sportspar, Macron, EUR19.99):
    # crest real y foto real, pero el producto no lleva temporada en NINGUN
    # lado -- ni titulo, ni descripcion del feed, ni la pagina del merchant
    # (cuyo unico año plausible es 2024). Es stock viejo de outlet sin fecha,
    # no una camiseta de temporada actual. Descartado a mano el 2026-09-22,
    # el 09-24 y el 09-25; a la tercera va la entrada. El `pclick.php?p=` no
    # sirve (cambia por pull), el numero de articulo de sportspar en la URL
    # de imagen si es estable.
    "60004581-1_600x600.jpg",
    "60004584-1_600x600.jpg",
    # 2026-09-25, los tres candidatos "nuevos" de eBay US de esta pasada,
    # todos del mismo molde dropship (foto de telefono sobre el piso, USD
    # 28.98-29.99, titulo plantilla "JERSEY <equipo> <temporada>"):
    # Schalke 04 GK 26/27 y Paris FC away 26/27 llevan el trefoil de adidas
    # Originals (linea lifestyle, no de juego) y el Schalke ademas dice
    # CLIMACOOL en el ruedo, tecnologia retirada anios antes de esa
    # temporada. El Salvador home 26/27 no tiene escudo de federacion (solo
    # las letras "ES") ni marca por ningun lado -- misma plantilla generica
    # que el El Salvador away 2023 ya bloqueado mas arriba.
    "/itm/227531276227",
    "/itm/820163504044",
    "/itm/147430864671",
    # 2026-09-25, pasada kids de eBay US. Los dos primeros son conjuntos
    # (camiseta + short), no camisetas, y ninguno lleva el escudo real de su
    # federacion: El Salvador usa el escudo nacional impreso y una marca
    # generica; el de Guatemala es marca "Guate". Es la clase de "kit sets"
    # sin escudo real que el instructivo nombra explicitamente.
    "/itm/152528857600",
    "/itm/147543127669",
    # Camiseta de Brasil archivada bajo la clave `jordania` porque el titulo
    # dice "Jordan" (la marca, no el pais) -- misma colision que el 09-24.
    "/itm/298686687863",
    # Camiseta de Deportivo Cali (club colombiano) archivada bajo la clave
    # `colombia` porque el titulo nombra al pais -- misma clase de colision
    # club-vs-seleccion que india/Kerala Blasters y espana/Valencia. Nota
    # aparte: `colombia-third-2025` que ya esta en products.ts es un
    # Atletico Nacional por la misma razon, entro en una pasada anterior.
    "/itm/820135186242",
    # 2026-09-28. Camiseta de BRASIL (escudo CBF, marca Jordan) archivada bajo
    # `jordania` -- la enesima colision Air Jordan / Jordania. Aparecio en IT y ES.
    "/itm/327279998023",
    # 2026-09-28. Mali Airness real (escudo FMF autentico) pero el diseno es de
    # la era ~2010-2012 y el titulo lo vende como "2026": retro etiquetado como
    # actual, misma clase que el 09-10 de FansJerseyHub.
    "/itm/318871848098",
    # 2026-09-28. Boca "training 26-27" al precio plantilla de $28.98: el diseno
    # es el training adidas de 2024, la temporada del titulo no se sostiene.
    "/itm/377485736668",
    # 2026-09-28. River Plate "training 2026": remera con monograma CARP y SIN
    # marca de proveedor por ningun lado (River es adidas) + "Ask for available
    # sizes" = merchandising no licenciado hecho a pedido.
    "/itm/277854561514",
    # 2026-09-28. Como 1907 away: el titulo inventa una "Champions League
    # Edition" (el Como no juega la Champions) y la prenda lleva CLIMACOOL en el
    # bajo. Replica.
    "/itm/307193936823",
    # 2026-09-28. Argentina "away 2026/27": trefoil de adidas Originals +
    # CLIMACOOL + estampa de filigrana = camiseta lifestyle, no la de partido.
    # Misma clase que el Japon prematch del 09-24.
    "/itm/237058077886",
    # 2026-09-28. Crystal Palace home 26/27 "All Sizes": la camiseta es real y
    # entro al catalogo por FootStoreFR/SportIsGoodFR, pero ESTA publicacion es
    # del tipo hecho-a-pedido (misma senal que el Inglaterra 1998/99 del 09-27).
    "/itm/318901058359",
    # Daily pass 2026-09-29, eBay current picks dropped by photo:
    # "England third" on eBay ES is a NEW ENGLAND REVOLUTION (MLS) shirt --
    # "EST. 1996", tag reads "NE 3 JSY AU". The country/club collision class,
    # and the Revolution are not a TeamKey, so there is nothing to re-file it
    # under.
    "/itm/820066764651",
    # Como 1907 away "Edizione Champions League" on eBay IT: Como are not in
    # the Champions League, and the sleeve badge is a generic star, not the
    # UCL starball. Same invented-competition tell as the listing dropped
    # 2026-09-28 under this same key.
    "/itm/307193936823",
    # Croatia away 2026/27: real HNS crest but an adidas ORIGINALS trefoil
    # lifestyle jersey, not the match kit -- same class as the Japan prematch
    # (2026-09-24) and the Argentina away (2026-09-28).
    "/itm/800700704692",
    # Hamburger SV away 2026/27 (FansJerseyHub, 2026-09-30): real HSV crest,
    # real HanseMerkur sponsor and Plan International sleeve patch, but the
    # adidas mark is the Originals TREFOIL on both the chest and the neck
    # label, with CLIMACOOL on the hem and "MADE IN THAILAND" -- the exact
    # fake-dropship class already blocklisted for Schalke/Paris FC (09-27),
    # Argentina/Como (09-28) and Croatia (09-29). A match jersey never
    # carries the trefoil.
    "hamburger-sv-away-soccer-jersey-2026-27",
    # VfB Stuttgart "third" 26/27 and "away" 26/27 on eBay US (2026-10-01),
    # both from the $28.98 template line: a matched gold-on-black /
    # black-on-gold pair with the real VfB crest, real JAKO mark and real
    # LBBW sponsor. The catalog already carries Stuttgart's REAL 26/27 away
    # (red/white geometric, stuttgart-away-202627), so this seller's "away"
    # is provably a different garment -- which makes its "third" colourway
    # unverifiable as the official third rather than a special/fan line.
    # The same seller's Stuttgart HOME is the real white Jako shirt, so this
    # is a per-listing drop, not a per-seller one.
    "/itm/267791870857",
    "/itm/267791870887",
    # Como 1907 away 2026/27 on eBay ES (2026-10-01), EUR 351: white shirt
    # with the adidas ORIGINALS TREFOIL on the chest AND a UCL starball
    # sleeve patch for a club that is not in the Champions League, plus
    # CLIMACOOL on the hem. Third pass of this exact invented-competition +
    # trefoil combination under this key (09-28 eBay IT, 09-29 eBay ES).
    "/itm/128076222447",
    # "Juventus Jersey Men XL Ash Blue Adidas Authentic Away Kit Torino City
    # Flag 25/26" (eBay US, 2026-10-01): a JUVENTUS shirt that only matched
    # the `torino` key because Juventus are also from Turin and the seller
    # put "Torino City Flag" in the title. team_collision_scan.py flagged it;
    # it had already been applied as an offer on torino-away-* and was
    # removed by hand. Same class as the 09-28 torino/Juventus pair.
    "/itm/158253976643",
    # team_collision_scan.py catches, 2026-10-02 (all dropped before any
    # insertion this time, unlike 10-01's Juventus/Torino which had to be
    # pulled back out of products.ts by hand). Blocklisted by bare /itm/<id>
    # so the entry holds on every eBay marketplace, not just the one that
    # surfaced it -- see the domain-normalisation note at 2026-10-02.
    "/itm/298722554944",  # Italy/Zaccagni 24/25 national shirt under `lazio`
    "/itm/298722587042",  # Italy/Buongiorno 24/25 national shirt under `napoli`
    "/itm/406823371120",  # Man City/De Bruyne 2020 shirt under `napoli`
    "/itm/405633743951",  # Chile/Zamorano 2001 shirt under `intermilan`
    "/itm/405510909482",  # Racing Club/Lautaro 2018 shirt under `intermilan`
    "/itm/205660497545",  # Leeds United 22/23 under `bournemouth` (2nd pass)
    "/itm/267169767070",  # Newcastle JETS (Australia) under `newcastle` (2nd pass)
    "/itm/178423475382",  # AliExpress-sourced Fulham 24/25 (2nd pass)
    "/itm/135024907509",  # Tunnicliffe Fulham/Man Utd 15/16, team unresolvable
    "/itm/188977093444",  # AS Monaco 19/20 -- visibly SIGNED, sold as a shirt
    "/itm/356317453191",  # Monaco 2018 titled both "Away" and "Third", type unresolvable
    # Kids-pass drops, 2026-10-02 -- all four had already been dropped by
    # hand on 10-01 and came straight back the next pass, so they are
    # blocklisted now rather than re-reviewed nightly. Two classes, both
    # documented: a shirt-and-shorts SET sold as a jersey, and a shirt with
    # a player name/number printed on it.
    "/itm/377484288539",  # Son #7 Tottenham home SET ("conjunto corto"), eBay ES
    "/itm/198601510713",  # Declan Rice Arsenal away, player-printed
    "/itm/178423886558",  # Haaland Man City third, player-printed, toddler 3T
    "/itm/377156867000",  # Burkardt Eintracht Frankfurt third, player-printed
    # team_collision_scan drops, 2026-10-03 -- the scan was run BEFORE
    # applying (as 10-01 insisted). Four are a more specific CLUB sitting
    # under a national-team key, one is the OPPONENT named in a match
    # shirt's title.
    "/itm/198608432262",  # Colo-Colo 2026 home under `chile`
    "/itm/336797992792",  # Colo-Colo 2026 goalkeeper (Vozinha) under `chile`
    "/itm/860000426355",  # Real Madrid 25/26 third under `japon` ("Blue Japan" colourway)
    "/itm/145035723265",  # Chivas Guadalajara kids third under `mexico`, also player-printed (Alexis Vega)
    "/itm/267734730589",  # BECKHAM #7 ENGLAND shirt under `suecia` ("England v Sweden" 2006)
    # eBay current-pass drops, 2026-10-03 (photo-verified)
    "/itm/178533753238",  # UNIVERSIDAD DE CHILE (club) under `chile|third` -- team_collision_scan
                          # structurally cannot flag this: the club is not in TEAM_PATTERNS at all
    "/itm/198517560808",  # "Ecuador 26/27 third": navy polo, FEF crest but NO Marathon wordmark
                          # anywhere -- unlicensed replica (the real Ecuador kits all carry it)
    "/itm/198573703256",  # Mexico 26/27 home, player-printed (Gilberto Mora #10) AND long sleeve
    "/itm/198494025481",  # Mexico 26/27 away, player-printed (Raul Jimenez #9)
    "/itm/157101073358",  # Gladbach 25/26 away, older stock against the 26/27 on file
    # eBay kids-pass drops, 2026-10-03 (all photo-verified)
    "/itm/158300298879",  # IFK GOTEBORG (club) 1980s retro under `suecia|home`
    "/itm/297664294770",  # SD DEPORTIVO QUITO (club) under `ecuador|away`
    "/itm/358828663936",  # Norway 2026 home, player-printed (#9)
    "/itm/127905570405",  # Peru away, player-printed (Guerrero #9)
    "/itm/336722039175",  # Morocco 2026 away, player-printed (Brahim 10) and a SET
    "/itm/287431992799",  # Senegal 2026 home, player-printed (Mane #10)
    "/itm/128087310382",  # Mexico kids "Sports Uniform" -- photo is a shirt-AND-SHORTS set.
                          # New wording for the documented set class: "uniform" is the tell
                          # here, the title never says shorts/conjunto, so only the photo caught it.
    "/itm/336596444486",  # Belgium "Sizes Youth to Adult" template -- adult-cut hanger shot,
                          # not a kids garment, and the kit pictured is not the current one
    # eBay retro-pass drops, 2026-10-03 (photo-verified). The first three are
    # the night's recurring class: a CLUB whose title also names its country
    # lands on the country's key, and team_collision_scan.py structurally
    # cannot flag any of them because none of these clubs is in TEAM_PATTERNS.
    "/itm/168511234098",  # dinamarca-retro-2011-home: SonderjyskE (Danish CLUB) under `dinamarca`
    "/itm/158319086039",  # dinamarca-retro-201213-away: FC Nordsjaelland (Danish CLUB) under `dinamarca`
    "/itm/237068267639",  # suiza-retro-201920-away: Grasshoppers Zurich (Swiss CLUB) under `suiza`
    "/itm/355122697509",  # intermilan-retro-2012-third: title says both "Visitante" and "Tercera" -- type unresolvable
    "/itm/146449629398",  # lille-retro-201617-home: white shirt sold as Lille HOME (Lille home is red) -- type mismatch
    "/itm/157770038668",  # acmilan-retro-200405-third: anachronistic print (RONALDO 99 on a 2004/05 Milan third; he joined in 2007)
    # Barrido de fotos 2026-10-04 (todas las fotos del catálogo, verificadas a mano):
    "Retro_Manchester_United_Away_Jersey_199294_1_1.webp",  # manutd-retro-199294-away: WRONG_KIT -- camiseta verde/amarilla Newton Heath = tercera 1992/94; la visitante 92/94 es la azul
    "/itm/318475554643",  # curacao-home-2026: WRONG_KIT -- camiseta amarilla = visitante de Curazao; la local es azul
    "756502-03-1_600x600.jpg&feedId=99907&k=555c20fd43f7a7f797e384d466e125bf6e143cce",  # chequia-away-2026: WRONG_KIT -- camiseta amarillo fluor lisa (arquero/entreno); la visitante 2026 es blanca con dorado como las ot
    "71ABj3T8hBL._AC_SL1400_.jpg",  # dortmund-third-202627: WRONG_KIT -- camiseta amarilla/negra estilo local; la tercera 26/27 es violeta como las demas fotos
    "/itm/307117902868",  # tailandia-away-2026: WRONG_TEAM -- camiseta del club Chiang Rai United (Singha), no de la seleccion de Tailandia
    "/itm/307117967745",  # tailandia-home-2026: WRONG_TEAM -- camiseta naranja del club Chiang Rai United (Singha), no de la seleccion de Tailandia
    "/itm/336688992428",  # vietnam-home-2026: NO_PRODUCT -- captura de pantalla de app/promo con jugador y botones de interfaz, no foto del producto
    "/itm/287402237773",  # arsenal-retro-202324-third: WRONG_KIT -- amarillo fluor con remolinos negros = visitante 23/24; la tercera es la verde azulada de las fotos 3-4
    "/itm/298699324661",  # astonvilla-retro-202324-away: NO_PRODUCT -- primer plano de etiqueta y escudo, no se ve la camiseta
    "Camisola_Alternativa_24-25_do_Aston_Villa_FC_Branco_JK4034_21_model.jpg&feedId=92150&k=29024e0b1e7704829238bf21ab263325e4ad6476",  # astonvilla-retro-202425-away: NO_PRODUCT -- placeholder 'No image available'
    "/itm/406745785301",  # astonvilla-retro-202425-away: WRONG_KIT -- camiseta negra; la visitante 24/25 es blanca (fotos oficiales adidas 10-11, 14)
    "/itm/257352568181",  # astonvilla-retro-202223-home: WRONG_KIT -- camiseta celeste camuflada BK8 (alternativa 23/24); la local 22/23 es granate Cazoo
    "/itm/227125397691",  # atalanta-retro-202223-home: WRONG_KIT -- camiseta blanca = visitante; la local de Atalanta es a rayas azules y negras
    "/itm/295564190170",  # australia-retro-2015-away: NOT_JERSEY -- solo el set de nombre y numero termoadhesivo (KERR 20), no una camiseta
    "/itm/203996348233",  # australia-retro-2018-away: WRONG_KIT -- camiseta amarilla = local de Australia 2018; la visitante es oscura
    "/itm/278410856754",  # barcelona-retro-202425-away: WRONG_KIT -- camiseta rosa/celeste = tercera 24/25; la visitante 24/25 es negra como las fotos 0 y 2
    "/itm/167711204577",  # bayern-retro-201516-away: WRONG_KIT -- rayas rojas y azules = local 2014/15; la visitante 15/16 es la blanca de las fotos 17 y 19
    "/itm/198594859288",  # bayern-retro-202324-away: WRONG_KIT -- blanca con mangas rojas = local 23/24; la visitante 23/24 es la negra de las fotos 24, 25 y 27
    "/itm/377158989396",  # benfica-retro-202324-away: WRONG_KIT -- camiseta blanca/crema = tercera 23/24; la visitante 23/24 es la negra de las fotos 14 y 16
    "/itm/266920229019",  # brasil-retro-2016-third: WRONG_TEAM -- camiseta verde del club Chapecoense (Umbro), no de la seleccion de Brasil
    "/itm/800556538613",  # chelsea-retro-201011-away: NOT_JERSEY -- solo el set termoadhesivo de nombre y numero (DROGBA 11), no una camiseta
    "/itm/117281417468",  # chelsea-retro-2012-home: NO_PRODUCT -- foto de partido de un jugador festejando con el trofeo, no foto del producto
    "/itm/394816053864",  # chelsea-retro-202223-home: KIDS_MISMATCH -- nina con conjunto infantil (titulo 13-15 anos); la ficha no es de ninos
    "/itm/407176945134",  # chile-retro-2020-away: WRONG_TEAM -- camiseta de Universidad de Chile (escudo U, Petrobras), ficha es la selección de Chile
    "/itm/366476392229",  # chile-retro-2023-away: WRONG_TEAM -- camiseta de Universidad Católica (Under Armour, BCE), ficha es la selección de Chile
    "/itm/137741734048",  # colombia-retro-2024-away: WRONG_TEAM -- camiseta del Deportivo Cali (Kappa), ficha es la selección de Colombia
    "/itm/226445890639",  # colombia-retro-2018-third: WRONG_TEAM -- camiseta de Deportes Tolima, ficha es la selección de Colombia
    "/itm/188345595204",  # corinthians-retro-202425-away: NO_PRODUCT -- captura de pantalla de un celular (resultado de búsqueda), no foto del producto
    "/itm/117023540434",  # dinamarca-retro-201920-away: WRONG_TEAM -- camiseta naranja del club Aarhus AGF (Hummel, Bravida), ficha es la selección de Dinamarca
    "/itm/234689761297",  # escocia-retro-201819-away: WRONG_TEAM -- camiseta del club Partick Thistle (Joma), ficha es la selección de Escocia
    "/itm/336601591774",  # escocia-retro-202021-home: WRONG_TEAM -- camiseta del club East Fife (Joma, tartán amarillo), ficha es la selección de Escocia
    "/itm/158063372166",  # escocia-retro-202425-home: WRONG_KIT -- camiseta blanca/violeta = la away 24/25 de Escocia, ficha es home (azul marino)
    "/itm/236820169456",  # everton-retro-202122-home: WRONG_KIT -- camiseta a rayas negras/amarillas, no la local azul de Everton 21/22
    "/itm/257190241731",  # everton-retro-201617-third: WRONG_TEAM -- camiseta de Everton de Viña del Mar (Chile), ficha es Everton inglés
    "/itm/188489102552",  # feyenoord-retro-2004-away: WRONG_KIT -- camiseta mitad roja/blanca = la local de Feyenoord, ficha es away
    "/itm/168511236872",  # finlandia-retro-2007-home: WRONG_KIT -- camiseta azul (sponsor Zest, partido benéfico), la local de Finlandia es blanca
    "macron_60004631_rouge-blanc_1.webp",  # gales-retro-202425-home: NOT_JERSEY -- camiseta de RUGBY de Gales (Macron, Vodafone, 6 Nations)
    "/itm/335030316427",  # gremio-retro-202223-away: NO_PRODUCT -- foto de un jugador con un trofeo en el estadio, no foto del producto
    "/itm/256890638862",  # gremio-retro-202223-home: WRONG_KIT -- camiseta blanca = la away de Grêmio, ficha es home (rayas azul/negro)
    "/itm/137308122872",  # guatemala-retro-2021-away: WRONG_TEAM -- camiseta del club CSD Municipal (Banrural), ficha es la selección de Guatemala
    "/itm/315781449031",  # guatemala-retro-2022-away: WRONG_TEAM -- camiseta del club CSD Municipal (Banrural, betcris), ficha es la selección de Guatemala
    "/itm/257319194460",  # guatemala-retro-202425-away: WRONG_TEAM -- camiseta del club Comunicaciones (Kelme, Banrural), ficha es la selección de Guatemala
    "/itm/257009497184",  # india-retro-202122-away: WRONG_TEAM -- camiseta del club Real Kashmir (Six5Six), ficha es la selección de India
    "/itm/318563694899",  # indonesia-retro-2017-away: WRONG_TEAM -- camiseta del club Persiba Balikpapan, ficha es la selección de Indonesia
    "/itm/358914667997",  # inglaterra-retro-202425-away: WRONG_KIT -- camiseta blanca = la local de Inglaterra, la away 24/25 es violeta
    "/itm/257409359540",  # inglaterra-retro-202122-third: WRONG_TEAM -- camiseta del club Torquay United (rayas negras/doradas), ficha es la selección de Inglaterra
    "/itm/257641763193",  # intermilan-retro-202021-away: WRONG_KIT -- camiseta gris a rayas = la tercera del Inter 20/21, ficha es away (blanca)
    "/itm/175387770025",  # iraq-retro-202021-away: WRONG_TEAM -- camiseta del club Naft Al-Wasat (Bird), ficha es la selección de Irak
    "/itm/358399139913",  # iraq-retro-201920-home: WRONG_TEAM -- camiseta del club Naft Al-Wasat (Bird), ficha es la selección de Irak
    "/itm/187550911520",  # israel-retro-202122-away: WRONG_TEAM -- camiseta del club Maccabi Netanya (Lotto, sponsor en hebreo), ficha es la selección de Israel
    "/itm/186573876170",  # israel-retro-202324-away: WRONG_TEAM -- camiseta del club Maccabi Netanya (Lotto), ficha es la selección de Israel
    "/itm/187503065175",  # israel-retro-202223-home: WRONG_TEAM -- camiseta amarilla del club Maccabi Netanya (Lotto), ficha es la selección de Israel
    "/itm/186573835298",  # israel-retro-202324-home: WRONG_TEAM -- camiseta amarilla del club Maccabi Netanya (Lotto), ficha es la selección de Israel
    "/itm/186861695804",  # israel-retro-201718-third: WRONG_TEAM -- camiseta de un club israelí (título: Maccabi Tel Aviv), ficha es la selección de Israel
    "/itm/188462846319",  # israel-retro-202324-third: WRONG_TEAM -- camiseta del club Maccabi Netanya (Lotto), ficha es la selección de Israel
    "/itm/178135470328",  # italia-retro-200809-away: WRONG_KIT -- camiseta azul = la local de Italia, ficha es away (blanca)
    "/itm/174768740126",  # italia-retro-201617-third: WRONG_TEAM -- camiseta del club US Avellino (Givova), ficha es la selección de Italia
    "/itm/334331140562",  # italia-retro-201617-third: WRONG_TEAM -- camiseta del club US Avellino (Givova), ficha es la selección de Italia
    "/itm/205199791029",  # italia-retro-201718-third: WRONG_TEAM -- camiseta del club Chievo Verona (Givova), ficha es la selección de Italia
    "/itm/800468707348",  # jordania-retro-2024-home: WRONG_TEAM -- camiseta del club Al-Hussein (Kelme, amarilla), ficha es la selección de Jordania
    "/itm/137222741915",  # juventus-retro-201920-home: WRONG_KIT -- camiseta blanca con rayas rosas (away 23/24), ficha es la local 19/20 (blanca/negra mitad)
    "/itm/298575036900",  # lazio-retro-202425-home: WRONG_TEAM -- camiseta de la selección de Italia (adidas, escudo FIGC, #20 Zaccagni), ficha es Lazio
    "Camiseta_primera_equipacion_Leeds_United_FC_24-25_Adolescentes_Blanco_IV9677_21_model.jpg&feedId=92152&k=7793c04708ee4858a1a7557747ada415dd7ad9f1",  # leeds-retro-202425-home: KIDS_MISMATCH -- foto de dos niños con 
    "/itm/398362891958",  # liverpool-retro-2016-away: WRONG_KIT -- camiseta roja Firmino 11 = la local, ficha es away
    "/itm/206431800713",  # liverpool-retro-202223-third: WRONG_KIT -- camiseta blanca con remolinos = la away 2022/23, ficha es third
    "/itm/178207769789",  # mallorca-retro-2008-home: WRONG_KIT -- camiseta blanca, la local del Mallorca es roja; parece la visitante
    "/itm/358222765271",  # mancity-retro-202324-third: NO_PRODUCT -- captura de pantalla de una app de compras, no foto del producto
    "/itm/405572006138",  # marruecos-retro-202223-away: WRONG_TEAM -- camiseta visitante de España (escudo RFEF, Busquets), ficha es Marruecos
    "/itm/366466466032",  # marruecos-retro-202223-away: WRONG_TEAM -- título y diseño negro/amarillo del club MAS Fès, no de la selección de Marruecos
    "/itm/146593409898",  # napoli-retro-2007-home: WRONG_KIT -- camiseta gris con dorado, la local del Napoli es celeste
    "/itm/266000869291",  # napoli-retro-201011-home: WRONG_KIT -- camiseta gris/plateada, no la local celeste del Napoli
    "/itm/146555089543",  # napoli-retro-2011-home: WRONG_KIT -- camiseta amarilla Cavani 7, la local del Napoli es celeste
    "/itm/235030235882",  # newcastle-retro-199596-home: NOT_JERSEY -- alfombrilla de bar Newcastle Brown Ale con botellas, no una camiseta
    "/itm/358781835788",  # noruega-retro-202425-home: WRONG_KIT -- camiseta blanca Haaland 9 = la visitante de Noruega, la local es roja
    "/itm/325694150232",  # peru-retro-2012-away: WRONG_TEAM -- camiseta del club César Vallejo (UCV), no de la selección de Perú
    "/itm/325694150222",  # peru-retro-2013-away: WRONG_TEAM -- camiseta del club Juan Aurich, no de la selección de Perú
    "/itm/325694150236",  # peru-retro-2014-away: WRONG_TEAM -- camiseta del club UTC Cajamarca, no de la selección de Perú
    "/itm/357674810534",  # peru-retro-2022-away: WRONG_TEAM -- camiseta del club Alianza Lima, no de la selección de Perú
    "/itm/358711961404",  # peru-retro-2022-home: WRONG_TEAM -- camiseta rosa del club Sport Boys, no de la selección de Perú
    "/itm/397766697011",  # peru-retro-2022-third: WRONG_TEAM -- camiseta verde del club Sporting Cristal, no de la selección de Perú
    "/itm/177218463150",  # porto-retro-202122-away: WRONG_TEAM -- camiseta del Internacional de Porto Alegre (Banrisul), ficha es FC Porto
    "/itm/273201542539",  # porto-retro-201617-home: WRONG_KIT -- camiseta naranja de arquero (título dice Goal Keeper), ficha es la local de jugador
    "/itm/158350515444",  # portugal-retro-201819-home: WRONG_TEAM -- camiseta del club GD Chaves (título y escudo), no de la selección de Portugal
    "/itm/127190029916",  # realbetis-retro-202324-away: WRONG_KIT -- camiseta a rayas verdiblancas (sponsor Gree) = una local del Betis, ficha es away
    "/itm/188764338762",  # realmadrid-retro-202223-home: NO_PRODUCT -- foto de Benzema festejando en un partido, no foto del producto
    "5183EhxAjnL._AC_UL1000_.jpg",  # riverplate-retro-202324-third: WRONG_KIT -- diseño de dientes blancos sobre rojo = la away 23/24 (igual que n0/n1), la third es negra con banda roja (n13)
    "/itm/236750662486",  # suecia-retro-200203-away: WRONG_TEAM -- camiseta del club Helsingborgs IF (título y escudo), no de la selección de Suecia
    "/itm/236748960704",  # suecia-retro-200203-home: WRONG_TEAM -- camiseta a rayas celestes/azules del club Djurgardens (título), no de la selección de Suecia
    "/itm/357321213629",  # suecia-retro-201415-home: WRONG_TEAM -- camiseta negra del club AIK (título y escudo), no de la selección de Suecia
    "/itm/820078842059",  # suiza-retro-2008-home: NOT_JERSEY -- remera roja de hincha con estampado suisse08, no la camiseta de juego
    "/itm/157829244658",  # suiza-retro-201617-home: WRONG_TEAM -- camiseta negra del club FC Lugano (título y escudo), no de la selección de Suiza
    "/itm/267497734722",  # tottenham-retro-201819-home: WRONG_KIT -- camiseta azul marino/violeta = la visitante 18/19, ficha es home (blanca)
    "/itm/188205857542",  # tottenham-retro-202021-third: WRONG_KIT -- camiseta blanca manga larga, la third 20/21 es amarilla
    "/itm/176000817467",  # turquia-retro-201011-away: WRONG_TEAM -- camiseta del Galatasaray (Türk Telekom), ficha es selección de Turquía
    "/itm/157900079713",  # turquia-retro-202122-away: WRONG_TEAM -- camiseta del Karsiyaka, ficha es selección de Turquía
    "/itm/147493858992",  # turquia-retro-202324-away: WRONG_TEAM -- camiseta del MKE Ankaragucu, ficha es selección de Turquía
    "/itm/336150968325",  # turquia-retro-2019-home: WRONG_TEAM -- camiseta del Goztepe (rayas amarillas y rojas), ficha es selección de Turquía
    "/itm/227001555677",  # turquia-retro-202021-third: WRONG_TEAM -- camiseta del Adana Demirspor, ficha es selección de Turquía
    "/itm/318285788358",  # ucrania-retro-201415-away: WRONG_TEAM -- camiseta del club Metalurh (Sobol 55), ficha es selección de Ucrania
    "/itm/236968167186",  # ucrania-retro-2015-away: WRONG_TEAM -- camiseta del Dynamo Kyiv, ficha es selección de Ucrania
    "/itm/317805241980",  # ucrania-retro-202021-third: WRONG_TEAM -- camiseta del Dynamo Kiev (New Balance), ficha es selección de Ucrania
    "/itm/266920229888",  # ucrania-retro-202122-third: WRONG_TEAM -- camiseta del Shakhtar (Mariupol 4), ficha es selección de Ucrania
    "/itm/298212527441",  # ucrania-retro-202425-third: WRONG_TEAM -- camiseta del Shakhtar segun titulo, ficha es selección de Ucrania
    "/itm/287585886901",  # valencia-retro-202223-away: WRONG_TEAM -- camiseta de Ecuador con E. Valencia 13, ficha es Valencia CF
    "/itm/267206129228",  # wolves-retro-202425-away: WRONG_KIT -- camiseta amarilla/dorada = la local 24/25 de Wolves, la visitante es negra
    "/itm/227318653330",  # zambia-retro-202021-home: WRONG_TEAM -- camiseta del club Nkana (betway), ficha es selección de Zambia
    "ArgentinaHomeWorldCupJerseysKit2026_1.png",  # arg-home-2026: NOT_JERSEY -- conjunto camiseta+short (Jersey Kit)
    "2025_12_adidas_kf1712_1_apparel_photography_front_center_view_white.jpg&feedId=89044&k=5ef7dc6adfdf590831224a5088ebf2ea2c9ca7a5",  # fra-home-2026: NOT_JERSEY -- camiseta de RUGBY de Francia (adidas, Altrad)
    "2025_12_adidas_kf1712_1_apparel_photography_front_center_view_white.webp",  # fra-home-2026: NOT_JERSEY -- camiseta de RUGBY de Francia (adidas, Altrad)
    "1039537_main.jpg",  # fra-home-2026: NOT_JERSEY -- camiseta de RUGBY de Francia (adidas, Altrad); la de fútbol es Nike
    "Germany_Home_Jersey_Kit_World_Cup_2026_1.webp",  # ale-home-2026: NOT_JERSEY -- conjunto camiseta+short (Jersey Kit)
    "adidas_jy5633_1_apparel_photography_front_center_view_white.jpg&feedId=89032&k=f3985470a63963b42b5110fa1d681585348e516b",  # ita-home-2026: WRONG_KIT -- camiseta blanca con dorado = la visitante; la local de Italia 
    "adidas_jy5633_1_apparel_photography_front_center_view_white.jpg&feedId=89044&k=f3985470a63963b42b5110fa1d681585348e516b",  # ita-home-2026: WRONG_KIT -- camiseta blanca con dorado = la visitante; la local de Italia 
    "adidas_jy5633_1_apparel_photography_front_center_view_white.webp",  # ita-home-2026: WRONG_KIT -- camiseta blanca con dorado = la visitante; la local de Italia es azul
    "/itm/298525888367",  # ing-home-2026: AI_RENDER -- mock-up digital 'Re-Printed Jersey by Fan Made', no es foto del producto
    "1031188_main.jpg",  # ing-home-2026: NOT_JERSEY -- camiseta de RUGBY de Inglaterra (Castore, O2, rosa)
    "medias-1001053778-00-P-X-20251022162949.jpg",  # bar-home-2025: WRONG_KIT -- camiseta con rayas finas onduladas (pre-match/entrenamiento), no la local 25/26 a franjas
    "ii1690-101.webp",  # psg-home-2026: WRONG_KIT -- camiseta blanca = la visitante del PSG; la local es azul con franja roja
    "/itm/318324603521",  # che-home-2025: NO_PRODUCT -- captura de pantalla de celular (barra de estado visible), producto diminuto
    "/itm/820002300174",  # ale-goalkeeper-2026: WRONG_KIT -- camiseta de arquero naranja = la visitante (titulo 'Away Goalkeeper'), ficha es la de arquero local verde
    "1034363_list.jpg",  # bar-third-202526: NOT_JERSEY -- buzo de manga larga azul marino (Total 90), no la camiseta third naranja
    "1034430_main.jpg",  # che-third-202526: NOT_JERSEY -- buzo de manga larga negro (Total 90), no la camiseta
    "/itm/318931203260",  # col-away-2026: WRONG_KIT -- camiseta amarilla = la local de Colombia, ficha es away (azul)
    "2025_12_adidas_jy0843_1_apparel_photography_front_center_view_white.jpg&feedId=89044&k=9f752ee8a571be6b3bf25b4aa9a036710d3586b4",  # fra-away-2026: NOT_JERSEY -- camiseta de RUGBY de Francia (adidas, Altrad)
    "adidas_jp4334_2_apparel_photography_front_center_view_white.webp",  # fra-away-2026: NOT_JERSEY -- camiseta de RUGBY de Francia (adidas, Caisse d'Epargne); la de fútbol es Nike
    "1031189_main.jpg",  # ing-away-2026: NOT_JERSEY -- camiseta de RUGBY de Inglaterra (Castore, O2, rosa)
    "KA8093-01.jpg&feedId=99415&k=696ae3a53402fc81af06a03450da7a2aaa5f64d5",  # liv-away-202526: WRONG_KIT -- reedición retro 'Away Jersey 95' verde/blanca Carlsberg, no la visitante 25/26
    "KA8093-01.jpg&feedId=99347&k=696ae3a53402fc81af06a03450da7a2aaa5f64d5",  # liv-away-202526: WRONG_KIT -- reedición retro 'Away Jersey 95' verde/blanca Carlsberg, no la visitante 25/26
    "JM5495-01.jpg&feedId=99347&k=094283ea374da70801417bbb1eedd0b39c7b498d",  # manutd-away-202526: WRONG_KIT -- reedición retro 'Away Jersey 90/92' azul con Sharp, no la visitante 25/26
    "71K4inPLuJL._AC_SL1400_.jpg",  # por-away-2026: WRONG_KIT -- camiseta roja = la local de Portugal 2026, ficha es away
    "PSG_Fourth_Away_Soccer_Jersey_202526_2.webp",  # psg-away-202526: WRONG_KIT -- titulo y foto son la cuarta (negra Jordan), no la visitante
    "nike_hm3606-101_white-global-red_1.jpg&feedId=89032&k=4bc19f136a2ae93516e64844414e7de3aefc2b44",  # psg-third-202526: WRONG_KIT -- top de entrenamiento Strike blanco manga larga, la third 25/26 es roja
    "nike_hm3606-101_white-global-red_1.webp",  # psg-third-202526: WRONG_KIT -- top de entrenamiento Strike blanco manga larga, la third 25/26 es roja
    "1034562_main.jpg",  # psg-third-202526: NOT_JERSEY -- buzo de manga larga negro (Total 90), no la camiseta
    "/itm/318218519008",  # barcelona-away-kids: WRONG_TEAM -- camiseta del Barcelona SC de Ecuador (sponsor Pony Malta), ficha es FC Barcelona
    "/itm/116378559686",  # barcelona-home-kids: NOT_JERSEY -- remera de fan genérica azul marino con mangas rojas y escudo, sin marca ni diseño de la local
    "/itm/406060278569",  # espana-home-kids: NOT_JERSEY -- remera souvenir roja con texto ESPAÑA estampado, sin escudo RFEF ni marca
    "/itm/386881438318",  # francia-home-kids: NOT_JERSEY -- remera souvenir genérica con FRANCE 10 estampado, sin escudo FFF ni marca
    "/itm/318897992133",  # manutd-away-kids: AI_RENDER -- mock-up frente/espalda con leyenda "Item VAULT AI Generated", no es foto real
    "2025_10_adidas_kd4339_1_apparel_photography_front_view_white.webp&feedId=89044&k=601325266f3232753331f6382b38b5061387f0f6",  # realmadrid-home-kids: NOT_JERSEY -- camiseta sin mangas de básquet del Real Madrid
    "2025_10_adidas_kd4339_1_apparel_photography_front_view_white.webp",  # realmadrid-home-kids: NOT_JERSEY -- camiseta sin mangas de básquet del Real Madrid
    "errea_smkh6c20960pow_01.jpg&feedId=89044&k=5c166829812700a3e267d60ff79045f9d7b6bdc2",  # acmilan-away-202526: NOT_JERSEY -- camiseta de vóley del Allianz Powervolley Milano (Errea, Enercom, DeniCar), no es del AC Mi
    "errea_smkh6c20960pow_01.webp",  # acmilan-away-202526: NOT_JERSEY -- camiseta de vóley del Allianz Powervolley Milano (Errea, Enercom, DeniCar), no es del AC Milan
    "errea_smkh6c0041300pow_01.jpg&feedId=89044&k=f2070802b602a9676d1713baa3f6d68b968afab2",  # acmilan-home-202526: NOT_JERSEY -- camiseta de vóley del Allianz Powervolley Milano (Errea, Enercom, DeniCar), no es del AC 
    "errea_smkh6c0041300pow_01.webp",  # acmilan-home-202526: NOT_JERSEY -- camiseta de vóley del Allianz Powervolley Milano (Errea, Enercom, DeniCar), no es del AC Milan
    "1034540_list.jpg",  # tottenham-third-202526: NOT_JERSEY -- buzo/sudadera celeste de cuello redondo con puños y cintura elastizados, no la camiseta third
    "/itm/377245703924",  # intermilan-third-202526: WRONG_KIT -- camiseta azul/negra con logo Le Coq Sportif, no es la third Nike 25/26 azul marino y naranja
    "1034447_main.jpg",  # intermilan-third-202526: NOT_JERSEY -- buzo/sudadera gris de cuello redondo con puños elastizados, no la camiseta third
    "JapanHomeWorldCupJerseysKit2026_1.png",  # japon-home-2026: NOT_JERSEY -- conjunto camiseta + short (kit), ficha adulta de camiseta
    "/itm/398259494251",  # mexico-third-2026: AI_RENDER -- imagen generada: maniquí en tienda irreal, bandera pegada en lugar del escudo, sin logo adidas
    "/itm/158275836297",  # suecia-away-2026: WRONG_TEAM -- camiseta suplente gris Puma del Malmö FF (lo dice el título), ficha es la selección de Suecia
    "FCKolnhomejersey2627_1.webp",  # koln-home-202627: WRONG_KIT -- camiseta roja a rayas finas, la local 26/27 es la blanca (fotos adidas 2-4)
    "macron_400074240001_red_1.webp",  # gales-home-202526: NOT_JERSEY -- camiseta de RUGBY de Gales (Macron, Vodafone, plumas WRU)
    "1027156_list.jpg",  # gales-home-202526: NOT_JERSEY -- camiseta de RUGBY de Gales (Macron, Vodafone, plumas WRU)
    "/itm/284176063304",  # japon-away-2026: NO_PRODUCT -- solo la etiqueta y el cuello, no se ve la camiseta
    "Camiseta_primera_equipacion_Chile_93-94_Rojo_JN3716_db21_model.tiff.jpg&feedId=92152&k=eefa5449fefc6e63ed35acd2fa608cef1df921d5",  # chile-home-2026: WRONG_KIT -- retro Chile 93/94 (titulo lo dice), ficha es local 2
    "Camisola_Principal_93-94_do_Chile_Vermelho_JN3716_db21_model.tiff.jpg&feedId=92150&k=d125a4efdd0f93208395f31670131c93b5b1659d",  # chile-home-2026: WRONG_KIT -- retro Chile 93/94 (titulo lo dice), ficha es local 202
    "1027157_list.jpg",  # gales-away-2026: NOT_JERSEY -- camiseta de RUGBY de Gales (Macron, Vodafone, plumas WRU)
    "adidas_jz0265_1_apparel_photography_front_center_view_white.jpg&feedId=89032&k=cac99181e7b7bb0726fcefe08d3a6301a09b389e",  # argelia-home-2026: WRONG_KIT -- diseño marmolado con mangas verdes (Preshi/prematch), dist
    "adidas_jz0265_1_apparel_photography_front_center_view_white.jpg&feedId=89044&k=cac99181e7b7bb0726fcefe08d3a6301a09b389e",  # argelia-home-2026: WRONG_KIT -- diseño marmolado con mangas verdes (Preshi/prematch), dist
    "adidas_jz0265_1_apparel_photography_front_center_view_white.webp",  # argelia-home-2026: WRONG_KIT -- diseño marmolado con mangas verdes (Preshi/prematch), distinto de la local blanca 2026 (fotos 24-28)
    "617Peh3FvxL._AC_SL1200_.jpg",  # dortmund-training-202526: WRONG_KIT -- camiseta de partido negra con franja amarilla 1&1 (visitante), no la de entrenamiento
    "adidas_jp1667_white_4.webp",  # juventus-prematch-mural-202526: WRONG_KIT -- prematch de rayas pastel, la ficha es la variante mural gris (fotos 3-5)
    "/itm/206538278086",  # juventus-prematch-mural-202526: WRONG_KIT -- prematch de rayas pastel, la ficha es la variante mural gris (fotos 3-5)
    "/itm/188699131523",  # juventus-prematch-mural-202526: WRONG_KIT -- prematch de rayas pastel, la ficha es la variante mural gris (fotos 3-5)
    "errea_fm816c00010frv_0.jpg&feedId=89044&k=2773894e7e3a55954b483236ecb3b7267f00ec2f",  # francia-training-202526: NOT_JERSEY -- camiseta Errea con MAIF de otro deporte (la FFF viste Nike), no es de futbol
    "errea_fm816c00010frv_0.webp",  # francia-training-202526: NOT_JERSEY -- camiseta Errea con MAIF de otro deporte (la FFF viste Nike), no es de futbol
    "Camisola_de_Treino_Terrace_Icons_da_AS_Roma_Branco_JM2127_21_model.jpg&feedId=92150&k=681c79bc001599c092e14f270084ced887a3d251",  # roma-training-202526: NOT_JERSEY -- chaqueta de chandal blanca con cierre (Terrace 
    "Camisola_de_Fato_de_Treino_Inter_Miami_Originals_Branco_KG9610_21_model.jpg&feedId=92150&k=6bbd721917fe4015d5bb86dbbc127c824376157e",  # intermiami-training-202526: NOT_JERSEY -- chaqueta de chandal blanca con cierr
    "/itm/358741585511",  # grecia-away-2026: WRONG_KIT -- camiseta blanca con detalles azules = la local de Grecia; la visitante 2026 es azul (fotos 1-6)
    "/itm/820116366864",  # alnassr-home-202526: NOT_JERSEY -- conjunto camiseta + short (short azul con el 7 en primer plano)
    "canterbury-qa009625bk3-blanc-de-blanc-cadmium-green-1.webp",  # irlanda-away-202526: NOT_JERSEY -- camiseta de rugby de Irlanda (Canterbury, Vodafone)
    "/itm/117356287506",  # irlanda-away-202526: WRONG_TEAM -- título y escudo de Irlanda del Norte, ficha es Irlanda
    "/itm/407132376246",  # mancity-away-202526: WRONG_KIT -- camiseta celeste = la local del City, ficha es away
    "Retro_Soccer_Jersey_AC_Milan_Away_201314_1__1.webp",  # acmilan-retro-201314-away: WRONG_KIT -- camiseta dorada = la tercera 2013/14 del Milan, la away era blanca
    "/itm/117225379894",  # acmilan-retro-199394-home: NO_PRODUCT -- foto/póster de Van Basten con escudos superpuestos, no es foto del producto
    "/itm/227331204113",  # acmilan-retro-202425-third: NO_PRODUCT -- solo se ve la etiqueta de precio en una mano, no la camiseta
    "Camiseta_segunda_equipacion_Ajax_24-25_Adolescentes_Azul_IT3493_21_model.jpg&feedId=92152&k=68a1f3bedfad837082d7c028ffb7cbaef5781d10",  # ajax-retro-202425-away: KIDS_MISMATCH -- niño con la camiseta, título dice Ad
    "623_-_image1_-_ddr-1543.webp&feedId=89044&k=5cfc7f661fea272cc1aff5d11634cd2e775db3ed",  # alemania-retro-1974-home: WRONG_TEAM -- camiseta azul de la DDR (Alemania del Este), título lo confirma; ficha es Alemania
    "623_-_image1_-_ddr-1543.webp&feedId=89032&k=5cfc7f661fea272cc1aff5d11634cd2e775db3ed",  # alemania-retro-1974-home: WRONG_TEAM -- camiseta azul de la DDR (Alemania del Este), título lo confirma; ficha es Alemania
    "623_-_image1_-_ddr-1543.webp",  # alemania-retro-1974-home: WRONG_TEAM -- camiseta azul de la DDR (Alemania del Este), título lo confirma; ficha es Alemania
    "/itm/407100224075",  # argentina-retro-1994-away: NO_PRODUCT -- captura de pantalla de celular con la camiseta chiquita
    "/itm/358858900268",  # arsenal-retro-200405-away: NO_PRODUCT -- primer plano del logo de Nike, no se ve la camiseta
    "/itm/137081106985",  # atleticomadrid-retro-202425-home: NOT_JERSEY -- top corto sin mangas (crop tank) con el diseño, no es la camiseta
    "nike_fq2609-418-phsfm001.webp&feedId=89032&k=aba351d9aab5f2057f4e58e23edbcc94315c7604",  # barcelona-retro-202425-third: WRONG_KIT -- camiseta azul de entrenamiento Strike, no la tercera 24/25
    "nike_fq2609-418-phsfm001.jpg",  # barcelona-retro-202425-third: WRONG_KIT -- camiseta azul de entrenamiento Strike, no la tercera 24/25
    "/itm/318246617096",  # bayern-retro-202223-home: WRONG_KIT -- camiseta bordó con dorado = edición Oktoberfest, no la local roja con rayas blancas 22/23
    "/itm/117218479816",  # brasil-retro-1994-home: NO_PRODUCT -- captura de foto de partido de Romario (marca FIFA), no es foto del producto
    "/itm/318447398571",  # brasil-retro-1998-home: WRONG_TEAM -- camiseta blanca con TOTTI 20 en azul (Italia), ficha es Brasil local
    "nike_dz0782-354-phsfm001.webp&feedId=89032&k=bbf898e6e076d4d5ff0e51e076ef2e59bb315af6",  # chelsea-retro-202324-third: WRONG_KIT -- camiseta de entrenamiento Strike con sponsor trivago, no la tercera 23/24 (Infinite
    "nike_dz0782-354-phsfm001.webp",  # chelsea-retro-202324-third: WRONG_KIT -- camiseta de entrenamiento Strike con sponsor trivago, no la tercera 23/24 (Infinite Athlete)
    "/itm/117123842883",  # dinamarca-retro-202223-home: NOT_JERSEY -- remera roja de algodón con estampado 'EM 2024', no es camiseta de fútbol
    "614ElEbIqHL._AC_SL1500_.jpg",  # dortmund-retro-202425-away: WRONG_KIT -- camiseta amarilla = la local 24/25 del Dortmund, ficha es away (negra)
    "/itm/407245261252",  # espana-retro-2006-away: WRONG_KIT -- camiseta roja (colores de local), la away 2006 era blanca
    "/itm/117301962785",  # fiorentina-retro-199899-home: NOT_JERSEY -- conjunto camiseta + short (título 'Shirt Suit')
    "adidas_jg8160-001a_white_1.webp&feedId=89044&k=7b494a45025c4b562db5545d9451d2534eb2381b",  # francia-retro-202425-away: NOT_JERSEY -- camiseta de rugby XV de Francia (Altrad), título lo confirma
    "France1980_84awaylongjersey_1.webp",  # francia-retro-1980-home: WRONG_KIT -- camiseta blanca rayada = la visitante, la local de Francia es azul
    "maillot_xv_de_france_1-photoroom.png-photoroom.webp&feedId=89044&k=93c9fd22845d9596a5912be96865e4e60e99bb85",  # francia-retro-202324-home: NOT_JERSEY -- camiseta de rugby XV de Francia (Le Coq Sportif, Altrad)
    "/itm/168693350010",  # francia-retro-202324-home: NOT_JERSEY -- camiseta adidas de Francia = rugby (la de fútbol es Nike)
    "adidas_jg3533-043a_dark-blue_1.webp&feedId=89044&k=996ec18f1a7d4cd0030063af18263c80023e5e91",  # francia-retro-202425-home: NOT_JERSEY -- camiseta de rugby XV de Francia (adidas, Altrad), título lo confirma
    "umbro_885172-60-1_white_1.webp&feedId=89044&k=1ec91527e2775d4e43fe672f023133d8e2911a85",  # inglaterra-retro-202324-home: NOT_JERSEY -- camiseta de rugby de Inglaterra (Umbro, O2, rosa)
    "umbro_885172-60-1_white_1.jpg",  # inglaterra-retro-202324-home: NOT_JERSEY -- camiseta de rugby de Inglaterra (Umbro, O2, rosa)
    "/itm/167753269347",  # intermiami-retro-202324-home: WRONG_KIT -- camiseta negra = la away 23/24, la local es rosa
    "/itm/287402100966",  # intermilan-retro-202324-away: WRONG_KIT -- camiseta gris/negra con naranja, la away 23/24 es blanca con banda azul
    "/itm/257467130496",  # intermilan-retro-202324-away: WRONG_KIT -- camiseta gris/negra con naranja, la away 23/24 es blanca con banda azul
    "/itm/406818421372",  # intermilan-retro-202425-home: WRONG_TEAM -- camiseta roja de Albania (Macron), ficha es Inter local
    "/itm/206408455241",  # intermilan-retro-202324-third: WRONG_KIT -- camiseta negra con sponsor Qatar Airways (Total 90), no la tercera naranja 23/24
    "macron_58571508_bleu_1.webp",  # italia-retro-202324-home: NOT_JERSEY -- polo Macron de algodón de la selección italiana de RUGBY, no camiseta de fútbol (Italia fútbol es adidas)
    "/itm/407172264687",  # italia-retro-202324-home: WRONG_TEAM -- camiseta negra del Frattese 1928 (Zeus), ficha es Italia local
    "Camiseta_tercera_equipacion_Juventus_24-25_Adolescentes_Azul_IY5249_21_model.jpg&feedId=92152&k=59e1b05c0b3fb3a90aabcb50c3b9abad64988026",  # juventus-retro-202425-third: KIDS_MISMATCH -- foto con dos niños y título
    "Camiseta_calentamiento_Juventus_24-25_Adolescentes_Amarillo_JE4309_21_model.jpg&feedId=92152&k=c2b6e928b0bb5cb70c24c8c3029504b738294318",  # juventus-retro-202425-training: KIDS_MISMATCH -- foto de niño con conjunto
    "/itm/278379677383",  # manutd-retro-202223-away: WRONG_KIT -- camiseta verde fluo = tercera 22/23, la visitante 22/23 es blanca
    "/itm/407130473065",  # manutd-retro-202223-away-mens: WRONG_KIT -- camiseta verde fluo = tercera 22/23, la visitante 22/23 es blanca
    "/itm/278412177727",  # manutd-retro-202324-away: WRONG_KIT -- blanca con franja roja/negra y sponsor Snapdragon (tercera 24/25), no la visitante verde a rayas 23/24 TeamViewer
    "Camiseta_calentamiento_Manchester_United_24-25_Adolescentes_Negro_JD7146_21_model.jpg&feedId=92152&k=c3d29b625ff4c473d5f821b84c8f167c3f202f69",  # manutd-retro-202425-training: KIDS_MISMATCH -- foto de niño con conj
    "/itm/318895545153",  # mexico-retro-2010-home: WRONG_KIT -- camiseta negra #4 = visitante 2010, la local 2010 es verde
    "/itm/158155179594",  # portugal-retro-2010-away: WRONG_KIT -- camiseta roja con franja verde = la LOCAL 2010 (igual a n=9/10), ficha es visitante
    "/itm/128021598273",  # psg-retro-201819-away: WRONG_KIT -- camiseta negra Neymar 10 (Jordan/tercera 18/19), la visitante 18/19 es blanca
    "/itm/117029486211",  # psg-retro-201819-home: WRONG_KIT -- camiseta negra Jordan de Champions (tercera 18/19), ficha es local azul
    "nike_21848753.webp&feedId=89044&k=e0e160e49abc04d0db2f74e1f5afa0768cba30c5",  # psg-retro-202425-home: NOT_JERSEY -- título dice camiseta oficial PSG HANDBALL 24/25, no es la de fútbol
    "nike_21848753.webp",  # psg-retro-202425-home: NOT_JERSEY -- título dice maillot officiel PSG HANDBALL 24/25, no es la de fútbol
    "nike_fq2625-013_black-rust-pink-rust-pink_1.webp&feedId=89032&k=01671f3e42993ac5abd5da441b165b1f75047bec",  # psg-retro-202425-third: WRONG_KIT -- buzo negro manga larga Strike Drill de entrenamiento, la tercera 24/
    "nike_fq2625-013_black-rust-pink-rust-pink_1.jpg",  # psg-retro-202425-third: WRONG_KIT -- buzo negro manga larga Strike Drill de entrenamiento, la tercera 24/25 es rosa
    "/itm/820035987553",  # qatar-retro-202223-home: WRONG_TEAM -- camiseta del PSG Mbappé 7 (título PSG), ficha es selección de Qatar
    "Camiseta_segunda_equipacion_Real_Madrid_24-25_Adolescentes_Naranja_IT5177_21_model.jpg&feedId=92152&k=965e35a8d592804856d8fa5e723b8b21b1c1dab3",  # realmadrid-retro-202425-away: KIDS_MISMATCH -- foto de niño y títul
    "/itm/158287204831",  # westham-retro-202425-away: WRONG_KIT -- título dice 3rd y la foto es la camiseta clara (tercera 24/25), la visitante 24/25 es negra
    "/itm/116288096669",  # westham-retro-202324-home: WRONG_KIT -- dos camisetas blancas, la local 23/24 del West Ham es bordó
    "/itm/176505922181",  # wolves-retro-202122-home: WRONG_KIT -- camiseta blanca ManBetX (no la local dorada 21/22, compárese n=10/11)
    "/itm/800633754547",  # cruzazul-away-202526: NOT_JERSEY -- collage promocional con seis camisetas distintas de Cruz Azul, no se sabe cuál es la visitante
    "/itm/358765808266",  # egipto-away-2026: WRONG_KIT -- camiseta roja Salah 10 = la LOCAL 2026 (igual a n=9), la visitante es blanca
    "/itm/336651922296",  # ghana-home-2026: WRONG_KIT -- camiseta amarilla estampada, la local 2026 de Ghana es blanca (n=25/27-29)
    "/itm/397681308783",  # botafogo-home-2026: NOT_JERSEY -- dos camisetas juntas (local + tercera) en un mismo anuncio
    "/itm/178335321376",  # freiburg-away-202526: WRONG_KIT -- camiseta roja = la local del Freiburg, ficha es away (negra)
    "/itm/146703376205",  # finlandia-retro-2009-home: WRONG_KIT -- camiseta azul = la visitante de Finlandia, ficha es home (blanca)
    "/itm/298686653948",  # jordania-away-2026: WRONG_TEAM -- camiseta de Brasil marca Jordan (Nike), ficha es la selección de Jordania
    "/itm/820028210194",  # jordania-away-2026: WRONG_TEAM -- camiseta de Brasil marca Air Jordan (Raphinha 11), ficha es la selección de Jordania
    "4013715_main.jpg",  # jordania-home-2026: WRONG_TEAM -- camiseta del Bromma IF (club sueco) marca Jordan, ficha es la selección de Jordania
    "/itm/385735127006",  # georgia-retro-2022-away: NOT_JERSEY -- dos camisetas distintas (roja y negra) en la misma foto
    "/itm/188229444076",  # coreadelsur-goalkeeper-2026: NOT_JERSEY -- remera de algodón negra lifestyle (Premium T-Shirt), no camiseta de arquero
    "/itm/236729030617",  # riverplate-training-2025: WRONG_KIT -- camiseta blanca con banda roja = la titular de River, ficha es de entrenamiento
    "/itm/296973317522",  # astonvilla-home-kids: WRONG_KIT -- camiseta amarilla manga larga de arquero, ficha es la local bordó/celeste
    "/itm/316694447809",  # chivas-home-kids: AI_RENDER -- mock-up de camiseta personalizada impresa '3D' rosa, no foto del producto real
    "/itm/318843279987",  # newcastle-home-kids: WRONG_KIT -- camiseta azul = la tercera 25/26 (el título dice Third), ficha es la local a rayas
    "/itm/287479488265",  # acmilan-retro-2007-home: WRONG_KIT -- camiseta blanca = la visitante del Milan, ficha es home rossonera
    "/itm/407245289033",  # arsenal-retro-200102-away: WRONG_KIT -- camiseta roja Dreamcast = la local del Arsenal, ficha es away (dorada)
    "/itm/178207757543",  # austria-retro-2002-away: WRONG_TEAM -- título y camiseta del Rapid Wien (club), ficha es la selección de Austria
    "/itm/186039153265",  # brentford-retro-1989-home: NOT_JERSEY -- almohadón con forma de camiseta, no es una camiseta
    "/itm/204446309289",  # brentford-retro-1989-home: NOT_JERSEY -- fundas para apoyacabezas de auto, no es una camiseta
    "/itm/336274767318",  # chile-retro-1996-home: WRONG_TEAM -- camiseta azul de Universidad de Chile (club), ficha es la selección de Chile
    "/itm/177274087140",  # chile-retro-1998-home: WRONG_TEAM -- camiseta azul de Universidad de Chile (club), ficha es la selección de Chile
    "/itm/157982708708",  # clubamerica-retro-200607-home: NO_PRODUCT -- primer plano de la etiqueta sobre la tela, no se ve la camiseta
    "/itm/286434156997",  # clubamerica-retro-202122-home: WRONG_KIT -- camiseta gris/negra = la alternativa, ficha es la local amarilla
    "/itm/158051166584",  # dinamarca-retro-201213-home: WRONG_TEAM -- camiseta celeste del FC Nordsjaelland (club), ficha es la selección de Dinamarca
    "/itm/318625158284",  # estadosunidos-retro-199495-home: WRONG_KIT -- camiseta 'denim' de estrellas = la visitante del 94, ficha es la local a rayas
    "/itm/158282039150",  # italia-retro-200607-away: WRONG_TEAM -- camiseta del AC Milan final Champions 2007 (parches UCL), ficha es italia
    "/itm/157164898302",  # japon-retro-201415-away: WRONG_KIT -- camiseta amarillo fluor de arquero, la away 2014 de Japon es blanca
    "/itm/235030242408",  # newcastle-retro-199395-home: NOT_JERSEY -- alfombrilla de bar (bar mat runner), no es camiseta
    "/itm/355311641897",  # psg-retro-1992-home: WRONG_KIT -- camiseta blanca Muller = la visitante del PSG, la local 92/93 es azul marino
    "/itm/168220072133",  # senegal-retro-2002-home: WRONG_KIT -- camiseta verde Le Coq Sportif = la visitante 2002 de Senegal, la local es blanca
    "/itm/336414957204",  # werderbremen-retro-201920-home: WRONG_KIT -- camiseta negra = la tercera 19/20 (igual a n=12/13), la local es verde
    "/itm/389487781388",  # westham-retro-1999-third: WRONG_KIT -- camiseta bordo con mangas celestes Fila Dr Martens = la local, ficha es third
    "/itm/236909919042",  # canada-retro-2017-away: WRONG_TEAM -- camiseta del club Impact Montreal (BMO), ficha es seleccion de canada
    "/itm/157839864142",  # eslovenia-retro-201112-home: WRONG_TEAM -- camiseta violeta del club NK Maribor (Andjelkovic), ficha es seleccion de eslovenia
    "/itm/158049739885",  # honduras-retro-202223-away: WRONG_TEAM -- camiseta roja del club Real Espana (Claro), ficha es seleccion de honduras
    "/itm/277854758497",  # paraguay-retro-202425-away: WRONG_TEAM -- camiseta del club Cerro Porteno (ueno, tigo), ficha es seleccion de paraguay
    "/itm/397705254609",  # paraguay-retro-2023-third: WRONG_TEAM -- camiseta del club Olimpia (escudo y tigo), ficha es seleccion de paraguay
    "/itm/226715094524",  # bolivia-retro-2024-home: WRONG_TEAM -- camiseta celeste del club Bolivar (Suzuki), ficha es seleccion de bolivia
    "/itm/267622121684",  # alemania-prematch-2026: WRONG_KIT -- pre-match visitante menta/azul, el resto de la ficha es la pre-match local roja/negra/dorada
    "1054106_list.jpg",  # argelia-prematch-2026: WRONG_KIT -- pre-match segunda (estampado crema/verde), la ficha es la pre-match local blanca con mangas verdes
    "Argentina2026WorldCupPre-MatchShirt_1.webp",  # argentina-prematch-2026: WRONG_KIT -- pre-match local blanca con rayos celestes/azules, la ficha es la pre-match visitante azul/negra
    "/itm/168504992304",  # mexico-prematch-2026: WRONG_KIT -- pre-match visitante negra/verde, el resto de la ficha es la pre-match local verde estampada
    "/itm/327300964300",  # barcelona-prematch-202526: WRONG_KIT -- pre-match away negra edicion Kobe Bryant, la ficha es la Academy Pro local morada/azul
    "adidas-jd7410-bleu-marine-1.jpg&feedId=89032&k=04ce039c772a3353a7d53ed3a354ee79c9060a3b",  # parisfc-home-202526: NOT_JERSEY -- foto de un short azul solo, no camiseta
    "adidas-jd7410-bleu-marine-1.jpg&feedId=89044&k=04ce039c772a3353a7d53ed3a354ee79c9060a3b",  # parisfc-home-202526: NOT_JERSEY -- foto de un short azul solo, no camiseta
    "/itm/335525911724",  # santos-retro-2024-home: WRONG_TEAM -- camiseta del Santos Laguna de Mexico (Soriana, verde y blanca), ficha es Santos de Brasil
    "/itm/406951283143",  # acmilan-retro-199900-away: WRONG_KIT -- camiseta negra/roja a rayas, la away del Milan 99/00 es blanca
    "/itm/315927023786",  # alittihad-retro-201718-home: WRONG_TEAM -- titulo y foto son del Al-Ittihad Tripoli (Libia), roja con Afriqiyah; ficha es Al-Ittihad saudi
    "/itm/277854759450",  # almirantebrown-retro-2024-away: WRONG_KIT -- bastones amarillos y negros = la local de Almirante Brown, ficha away
    "/itm/178207752073",  # austria-retro-2008-away: WRONG_TEAM -- titulo y escudo del club Austria Wien (naranja Nike), ficha es la seleccion de Austria
    "/itm/158120608057",  # austria-retro-1999-home: WRONG_TEAM -- titulo Austria Wien FAK, camiseta violeta del club; ficha es la seleccion de Austria
    "/itm/117211217527",  # braga-retro-202223-home: WRONG_KIT -- camiseta dorada/beige con laterales negros, la local del Braga es roja
    "/itm/318721803772",  # brasil-retro-201819-home: WRONG_KIT -- camiseta BLANCA de Brasil, la local es amarilla
    "/itm/206151395653",  # brescia-retro-200304-home: WRONG_KIT -- camiseta blanca con V azul = la away del Brescia, ficha home (azul)
    "/itm/128107599301",  # celtic-retro-202324-home: WRONG_KIT -- camiseta verde lisa con una franja blanca, no es la local a aros del Celtic
    "/itm/157870709796",  # coreadelsur-retro-200203-away: WRONG_KIT -- camisetas ROJAS de Corea 2002 = la local, la away era blanca
    "/itm/366574346949",  # cruzazul-retro-2024-home: AI_RENDER -- mock-up digital frente/espalda "ANY NAME 00" de camiseta custom 3D, no es foto real
    "/itm/375275915909",  # estadosunidos-retro-2022-away: NO_PRODUCT -- primer plano de la etiqueta interior Nike, no se ve la camiseta
    "/itm/188836375567",  # fiorentina-retro-199900-home: WRONG_KIT -- camiseta BLANCA Fila Toyota = la away de la Fiorentina, la local es violeta
    "/itm/318248081378",  # galatasaray-retro-1998-home: WRONG_KIT -- camiseta NEGRA con detalles naranja, la local del Galatasaray es rojo/amarilla
    "/itm/318740512438",  # gales-retro-2023-home: WRONG_TEAM -- titulo 'Wales Bonner Jamaica': camiseta amarilla de JAMAICA, no de Gales
    "/itm/406793240910",  # ghana-retro-202223-home: WRONG_TEAM -- titulo y escudo del club Bibiani Goldstars (Ghana), ficha es la seleccion de Ghana
    "/itm/355287627373",  # hullcity-retro-201617-away: NOT_JERSEY -- conjunto camiseta+short+medias, no camiseta sola
    "/itm/236729242418",  # independiente-retro-202223-home: WRONG_KIT -- camiseta blanca = alternativa de Independiente, ficha es home (roja)
    "/itm/158338014641",  # italia-retro-200203-away: WRONG_TEAM -- camiseta del AC Milan final Champions 2003 (Maldini, starball), no de Italia
    "/itm/387289457446",  # japon-retro-2024-home: WRONG_TEAM -- camiseta del Thespa Gunma (Kelme, CAINZ), no de la seleccion de Japon
    "/itm/287213127806",  # lagalaxy-retro-1997-third: NOT_JERSEY -- solo set de estampados (nombre/numero/sponsor Campos 9), no una camiseta
    "/itm/198379870337",  # leicester-retro-201415-away: WRONG_TEAM -- camiseta amarilla Fly Emirates del Arsenal, titulo dice Arsenal
    "/itm/224480514160",  # leicester-retro-201617-home: WRONG_KIT -- camiseta roja Puma = la visitante 2016/17, ficha es home (azul)
    "/itm/264951509343",  # liverpool-retro-1978-away: WRONG_KIT -- camiseta roja Hitachi = la local del Liverpool, ficha es away
    "/itm/800504662476",  # mancity-retro-201516-home: WRONG_KIT -- camiseta oscura con detalles turquesa = visitante 2015/16, ficha es home (celeste)
    "/itm/820131581920",  # norwich-retro-201516-home: WRONG_KIT -- camiseta verde con rayas amarillas = la alternativa, la local de Norwich es amarilla
    "/itm/318076866406",  # nuevazelanda-retro-202425-home: NOT_JERSEY -- camiseta de RUGBY de los All Blacks (adidas, Altrad)
    "/itm/147521503737",  # nuevazelanda-retro-202425-home: NOT_JERSEY -- camiseta de RUGBY de los All Blacks (adidas, Altrad)
    "/itm/326729037809",  # perugia-retro-202425-home: NOT_JERSEY -- camiseta de VOLEY del Sir Safety Perugia (Ishikawa 14), no de futbol
    "/itm/315651050074",  # prestonnorthend-retro-2021-home: WRONG_KIT -- camiseta amarilla (codigo -719), la local del Preston es blanca
    "/itm/128030852129",  # pumasunam-retro-2023-away: AI_RENDER -- mock-up digital de remera 3D personalizada, no foto real del producto
    "/itm/366623989137",  # leon-retro-202425-away: AI_RENDER -- mock-up digital de remera 3D personalizada (mismo vendedor Custom Name 3D), no foto real
    "/itm/178484239244",  # pumasunam-retro-2023-away: NO_PRODUCT -- imagen placeholder de foto rota, sin producto
    "/itm/377465756728",  # pumasunam-retro-202324-away: AI_RENDER -- mock-up digital con 'ANY NAME 00', no es foto del producto
    "/itm/174509700126",  # racingclub-retro-201314-away: WRONG_TEAM -- camiseta del RC Lens, ficha es Racing Club
    "/itm/277854759444",  # racingclub-retro-2023-home: WRONG_TEAM -- Racing de Cordoba (GEA, Bancor), ficha es Racing Club Avellaneda
    "/itm/266920231211",  # racingclub-retro-202122-third: WRONG_TEAM -- camiseta del RC Lens (Auchan), ficha es Racing Club
    "/itm/134922098478",  # rangers-retro-201819-away: WRONG_KIT -- camiseta azul = la local del Rangers, ficha es away
    "/itm/155883201701",  # sanjoseearthquakes-retro-2020-home: NOT_JERSEY -- gorra New Era snapback, no camiseta
    "/itm/168260072179",  # stlouiscity-retro-202425-home: WRONG_KIT -- camiseta blanca = la away 24/25 (identica a las fichas away), local es roja
    "/itm/257291460256",  # stlouiscity-retro-202425-home: WRONG_KIT -- camiseta blanca = la away 24/25 (identica a las fichas away), local es roja
    "/itm/188801578431",  # tottenham-retro-2023-away: WRONG_KIT -- camiseta gris/taupe = la third 23/24 (titulo dice 3rd kit), away 23/24 es azul marino
    "/itm/366118101783",  # venezia-retro-202223-away: WRONG_KIT -- celeste con mangas negras = la third 21/22 (igual a n=23/24), away 22/23 es blanca
    "/itm/398313735643",  # venezuela-retro-202425-away: WRONG_TEAM -- camiseta del club Academia Puerto Cabello (titulo), ficha es la seleccion de Venezuela
    "/itm/178393947318",  # watford-retro-202122-home: NO_PRODUCT -- captura de pantalla de celular (barra de estado, '1 of 5') con la camiseta diminuta
    "/itm/336596438723",  # austria-home-kids: NOT_JERSEY -- conjunto camiseta+short ('KIDS SET'), no camiseta sola
    "/itm/366246587112",  # leon-away-kids: NOT_JERSEY -- camiseta + gorra juntas (varios articulos), titulo 'Jersey & Hat'
    "/itm/178386866333",  # mancity-home-202627: WRONG_KIT -- camiseta gris con banda dorada, no es la local celeste del City
    "/itm/336814470584",  # marruecos-away-2026: KIDS_MISMATCH -- conjunto infantil camiseta+short (boy size 16 set), ficha adulto
    "/itm/336642383627",  # ghana-away-2026: WRONG_KIT -- camiseta blanca = la local de Ghana; la visitante es amarilla (fotos 5 y 7)
    "/itm/188881396027",  # clubtijuana-home-202526: AI_RENDER -- mock-up digital de personalizacion (Any Name 00), no foto real
    "4002759_list.jpg",  # intermilan-away-202627: NOT_JERSEY -- camisa de beisbol con botones (NSW Surf Baseball Shirt), no camiseta de futbol
    "nike-iu4543-330-gorge-green-6a033e2eeea1c-1.jpg&feedId=89044&k=d507ad8a82797f34a27177b5bbfda525bbf943ea",  # sudafrica-home-202627: NOT_JERSEY -- camiseta de RUGBY de los Springboks (cuello polo, emblema springbok)
    "nike-ib6784-331-gorge-green-6a2fb9fe99f5c-1.webp",  # sudafrica-home-202627: NOT_JERSEY -- camiseta de RUGBY de los Springboks (FNB, emblema springbok)
    "1045513_list.jpg",  # sudafrica-home-202627: NOT_JERSEY -- camiseta de RUGBY Springboks, el titulo lo dice (South Africa Springboks Home Replica)
    "/itm/407190629885",  # leeds-third-202627: NO_PRODUCT -- captura de pantalla de una pagina web con miniaturas
    "/itm/407222766778",  # chelsea-away-202627: WRONG_KIT -- camiseta azul = la local del Chelsea; la visitante 26/27 es negra (fotos 9,11,12)
    "adidas-km2005-actpnk-6a6926d56e90d-1.jpg&feedId=89032&k=93d9343325f8025e9bbc4b8cff08918f5019ad7f",  # lyon-away-202627: WRONG_TEAM -- titulo y foto son de OL Lyonnes (club femenino, escudo y sponsor Mastercard disti
    "adidas-km2005-actpnk-6a6926d56e90d-1.webp",  # lyon-away-202627: WRONG_TEAM -- titulo y foto son de OL Lyonnes (club femenino, escudo y sponsor Mastercard distintos), no del Olympique Lyonnais
    "/itm/189020334005",  # tottenham-away-202627: WRONG_KIT -- camiseta violeta a rayas verticales en bolsa = la tercera 26/27; la visitante es azul marino con lineas diagonales
    "camiseta-nike-sporting-portugal-tercera-equipacion-120-aniversario-2026-2027-green-1.jpg",  # portugal-third-202627: WRONG_TEAM -- es del Sporting CP (titulo Sporting Portugal 120 aniversario, sponsor Super Bock), f
    "259594_1.jpg",  # westham-training-202627: WRONG_TEAM -- camiseta del Everton (escudo Everton, sponsor CMC Markets), ficha es West Ham
    "/itm/267768897902",  # swansea-retro-2017-home: WRONG_KIT -- camiseta granate/azul marino = la visitante 17/18; la local del Swansea es blanca
    "/itm/377442404285",  # bolivia-retro-2024-away: WRONG_TEAM -- camiseta del club Always Ready, no de la seleccion de Bolivia
    "/itm/227474416890",  # botswana-retro-202122-third: WRONG_TEAM -- camiseta del club Township Rollers, no de la seleccion de Botswana
    "/itm/398196822285",  # brasil-retro-2002-home: NOT_JERSEY -- mini camiseta de coleccion en vitrina, no es una camiseta para usar
    "/itm/278062879781",  # clubtijuana-retro-202122-home: WRONG_KIT -- camiseta negra (titulo dice 3rd), la local de Tijuana es roja/negra a rayas
    "/itm/327138761932",  # georgia-retro-2023-third: WRONG_TEAM -- camiseta de Atlanta United (MLS), ficha es la seleccion de Georgia
    "/itm/267534994765",  # israel-retro-200001-home: WRONG_TEAM -- camiseta del club Maccabi Netanya, no de la seleccion de Israel
    "/itm/800597531482",  # jordania-retro-2022-home: WRONG_TEAM -- camiseta del club Al-Wehdat, no de la seleccion de Jordania
    "/itm/137421114557",  # myanmar-retro-2012-home: WRONG_TEAM -- camiseta del club Yangon United, no de la seleccion de Myanmar
    "/itm/405180569315",  # acmilan-retro-201718-home: WRONG_KIT -- camiseta negra (Lapadula 9), no la local rojinegra a rayas
    "/itm/196445461732",  # australia-retro-202425-home: NOT_JERSEY -- camiseta amarilla Asics de rugby (Wallabies), no la de futbol Nike de Australia
    "/itm/336587245711",  # belgica-retro-201213-away: WRONG_TEAM -- camiseta del club Standard Lieja (Joma), no de la seleccion de Belgica
    "/itm/336368157015",  # belgica-retro-201819-third: WRONG_TEAM -- camiseta del club Standard Lieja (New Balance), no de la seleccion de Belgica
    "/itm/389705785996",  # chelsea-retro-201920-home: WRONG_KIT -- camiseta gris/blanca de Chelsea, no la local azul
    "/itm/137699206992",  # chile-retro-2017-away: WRONG_TEAM -- camiseta del club Colo-Colo (Under Armour), no de la seleccion de Chile
    "/itm/137428715472",  # escocia-retro-2020-home: WRONG_TEAM -- camiseta del club Hibernian (verde, Macron), no de la seleccion de Escocia
    "/itm/800651673984",  # estadosunidos-retro-2015-home: WRONG_KIT -- camiseta azul degradada (suplente), la local de USA es blanca
    "/itm/226944134120",  # gales-retro-201618-away: WRONG_TEAM -- camiseta del Cardiff City (Malaysia), no de la seleccion de Gales
    "/itm/407034608865",  # japon-retro-202122-home: WRONG_TEAM -- camiseta del club Urawa Red Diamonds, no de la seleccion de Japon
    "/itm/325694289472",  # peru-retro-1999-away: WRONG_TEAM -- camiseta del club Alianza Lima, no de la seleccion de Peru
    "/itm/325694150251",  # peru-retro-2019-away: WRONG_TEAM -- camiseta de un club peruano (titulo Atletico Grau, sponsor Caja Huancayo), no de la seleccion
    "/itm/357674508652",  # peru-retro-2020-away: WRONG_TEAM -- camiseta del club Alianza Lima (negra Nike), no de la seleccion de Peru
    "/itm/357703680788",  # peru-retro-2021-away: WRONG_TEAM -- camiseta del club Sporting Cristal, no de la seleccion de Peru
    "/itm/178459163933",  # realmadrid-retro-1999-away: WRONG_KIT -- camiseta blanca Teka = la local del Madrid, ficha es visitante
    "/itm/188489128738",  # realsociedad-retro-2014-away: WRONG_KIT -- rayas azul/blanco = la local de la Real Sociedad, ficha es visitante
    "/itm/188836387017",  # saopaulo-retro-1992-away: WRONG_KIT -- camiseta blanca con franja tricolor = la local del Sao Paulo, ficha es visitante
    "/itm/800548014830",  # sunderland-retro-200102-home: WRONG_KIT -- camiseta azul/roja (la misma visitante de n=5), la local del Sunderland es a rayas rojiblancas
    "/itm/267430753823",  # turquia-retro-2021-away: WRONG_TEAM -- camiseta del club Kocaelispor, no de la seleccion de Turquia
    "/itm/193494698019",  # turquia-retro-201819-home: WRONG_TEAM -- camiseta del Galatasaray, no de la seleccion de Turquia
    "/itm/304174318670",  # turquia-retro-201920-home: WRONG_TEAM -- camiseta del club Goztepe (rayas rojo/amarillo), no de la seleccion de Turquia
    "/itm/206299265157",  # ucrania-retro-2012-away: WRONG_KIT -- camiseta amarilla = la local de Ucrania, ficha es visitante (azul)
    "/itm/356355371931",  # ucrania-retro-2024-home: WRONG_TEAM -- camiseta del club Nyva Ternopil, no de la seleccion de Ucrania
    "/itm/237007941212",  # china-retro-2014-home: WRONG_TEAM -- camiseta del club Shanghai Shenhua (azul), no de la seleccion de China
    "/itm/178500626771",  # mancity-retro-201920-home: WRONG_KIT -- camiseta gris plateada, no la local celeste del City
    "/itm/800686479002",  # colombia-retro-2016-home: WRONG_KIT -- camiseta blanca, la local de Colombia es amarilla
    # Barrido de fotos 2026-10-04 (todas las fotos del catálogo, verificadas a mano):
    "/itm/277526675543",  # caboverde-retro-1989-home: AI_RENDER -- Modelo estilo IA en calle colonial desenfocada, camiseta verde generica con texto Terra di Morabeza, sin marca ni diseno real del retro 1989
    "/itm/267752462352",  # tottenham-retro-1980-away: AI_RENDER -- Imagen de referencia: modelo IA en gimnasio con remera amarilla lisa y escudo pegado; no es la Score Draw 1980-82 away
    "/itm/407134873626",  # esp-home-2026: AI_RENDER -- Modelo IA en cancha desenfocada; camiseta roja/azul genérica sin logo adidas ni detalles reales de la España 2026
    "/itm/406991543200",  # ale-home-2026: AI_RENDER -- Modelo IA en cancha; prenda estilo Alemania 1990 sin marca, no es el diseño adidas 2026
    "/itm/406991584990",  # ing-home-2026: AI_RENDER -- Modelo IA en cancha; remera blanca lisa con escudo pegado, sin swoosh Nike ni diseño real de Inglaterra 2026
    "/itm/800355711650",  # noruega-home-2026: AI_RENDER -- mock-up digital de camiseta personalizada "YOUR NAME 9" (print-on-demand), no es la camiseta oficial
    "/itm/358338453846",  # guatemala-retro-1996-away: AI_RENDER -- render plano digital print-on-demand (polo azul con rayas diagonales, sin costuras/etiqueta/pliegues), no es foto de una camiseta física; diseño probabl
    "/itm/358497468718",  # guatemala-retro-1998-home: AI_RENDER -- render plano sublimado print-on-demand (polo blanco 'ABA sport' con ilustración gigante de león/figura maya), no es foto de camiseta física y el diseño 
    "/itm/358522332207",  # uruguay-retro-1992-home: AI_RENDER -- ilustracion/render plano vectorial sin costuras ni etiqueta, marca inventada; titulo tipo print-on-demand 'men gift', no es la camiseta real
    "/itm/358621979028",  # uruguay-retro-1994-home: AI_RENDER -- ilustracion/render plano vectorial sin costuras ni etiqueta, marca inventada; titulo tipo print-on-demand 'team apparel men gift', no es la camiseta real
    "/itm/406991618283",  # canada-home-2026: AI_RENDER -- modelo estilo IA en campo desenfocado (arcos de futbol americano), remera roja generica con escudo pegado, sin marca Nike ni diseno real del Canada 2026
    "/itm/405040181169",  # inglaterra-retro-2014-home: AI_RENDER -- remera blanca lisa con el escudo de Inglaterra pegado en el centro del pecho, sin Nike ni detalles del diseño 2014
    "/itm/128039439945",  # clubtijuana-retro-202425-home: AI_RENDER -- mock-up digital "Custom Name ... Shirt 3D" print-on-demand, render plano, no es la camiseta oficial
    "/itm/318591943530",  # pumasunam-away-202627: AI_RENDER -- mock-up digital 3D de "maglia personalizzata ... design" print-on-demand, no es foto de la camiseta fisica
    # --- Daily pass 2026-10-05, CSV feeds: three rugby shirts and one
    # volleyball shirt, all from Sport is Good ES/FR, all mined under a
    # NATIONAL-TEAM football key and only settled by the photo. Blocklisted
    # by MANUFACTURER STYLE CODE (stable across both mirror stores and both
    # languages), per the 2026-10-02 rule -- the store slug is not stable.
    "ib6784",            # sudafrica|home: Nike SPRINGBOKS rugby, crest reads "SOUTH AFRICA RUGBY", FNB sponsor
    "iu4543",            # sudafrica|home: Nike Springboks rugby polo, springbok crest, yellow collar
    "600155310001",      # gales|home: Macron WRU (Welsh Rugby Union), Vodafone sponsor, feathers crest
    "smkh6c0041100frv",  # francia|away: Errea FRANCE VOLLEYBALL (MAIF + Betclic, no FFF cockerel crest)

    # --- Daily pass 2026-10-05, eBay CURRENT drops (bare /itm/<id>, per 10-02) ---
    "/itm/287625719346",  # tigresuanl|training: all-over sublimated "NUEVO LEON TIGRES DE MEXICO" text TEE, no club crest, floor photo -- unlicensed repro, not a training jersey
    "/itm/117404434836",  # tigresuanl|away 26/27: adidas ORIGINALS trefoil and NO club crest (only a "U") -- the documented Originals-lifestyle class, not the match kit
    "/itm/237014499846",  # estudiantes|training 2026: grey COTTON ringer t-shirt with an EdeLP patch, no supplier logo, no sponsor -- lifestyle tee, same class as the 10-04 Mexico kids "Maglietta"
    "/itm/398156613262",  # santos|home 26/27: photo is the BLACK/WHITE STRIPED shirt while Santos' home on file is plain white -- type unverifiable, skip rather than guess
    "/itm/168752181571",  # chile|third: its own retail tag reads "ANFP A JSY AU" (AWAY) and the garment is identical to chile-away-2026 already on file -- wrong type, already in catalog
    "/itm/198642658222",  # mexico|third: a COLLAGE of 5 different Mexico kits in one listing, every one player-numbered -- template listing, type unresolvable

    # --- Daily pass 2026-10-05, eBay KIDS drops ---
    "/itm/236728990335",  # sanlorenzo|away kids: title says "ENNERRE - VOLLEY" -- a VOLLEYBALL shirt, not football
    "/itm/178288447157",  # lagalaxy|home kids: player-printed "Riqui Puig 26/27"
    "/itm/820000544938",  # vancouverwhitecaps|third kids: NOT A GARMENT -- a New Era 9TWENTY baseball CAP, confirmed by photo
    "/itm/128113157807",  # escocia|away kids: player-printed "Scott McTominay"
    "/itm/117318213863",  # estadosunidos|home kids: USWNT (women's team) + player print "Lindsey Horan #10", filed on the men's key
    "/itm/175793531677",  # estadosunidos|away kids: FOUR STARS over the USA crest = USWNT, not the men's team (photo); also the 2020 blue-camo kit
    "/itm/377483027161",  # japon|home kids: "Conjunto corto y camiseta" = shirt-and-shorts SET, plus a "Mitoma #7" print

    # --- Daily pass 2026-10-05, eBay RETRO drops (bare /itm/<id>, per 10-02) ---
    "/itm/116629601689",  # australia|away|2023/24: SHORTS, not a jersey
    "/itm/314816556407",  # australia|home|2019: Football TASMANIA (state body), not the Socceroos
    "/itm/317734654841",  # coreadelsur|away|2023/24: match-detail shirt, #7 printed, AFC Asian Cup semi-final detailing
    "/itm/117424535187",  # coreadelsur|away|2024/26: BACK-ONLY photo + "KANGIN 18" player print
    "/itm/116860840928",  # coreadelsur|home|2020/22: BACK-ONLY photo + "H M SON 7" player print
    "/itm/128044881413",  # cruzazul|third|2024/25: print-on-demand MOCKUP render showing "ANY NAME 00"
    "/itm/157963326835",  # escocia|away|1994/95: BACK-ONLY photo + "DONNELLY 7" player print
    "/itm/168379725681",  # escocia|home|1982: unlicensed repro -- no supplier mark anywhere, modern shiny polyester
    "/itm/168313966553",  # escocia|third|2011/12: CELTIC (club) under a national key, BACK-ONLY, "STOKES 10"
    "/itm/257417557240",  # escocia|third|2021/23: club shirt (SPFL number badges) under a national key, BACK-ONLY, "HENDERSON 22"
    "/itm/117238558571",  # flamengo|away|1996: BACK-ONLY photo + "ROMARIO 11" player print
    "/itm/157915615743",  # gales|home|2006/07: unlicensed repro -- no supplier mark, throwback styling
    "/itm/366623993739",  # leon|home|2024/25: AI/print-on-demand MOCKUP render, seller watermark
    "/itm/377511057850",  # mexico|away|2014/15: BACK-ONLY photo + "C. BLANCO 10" player print
    "/itm/377007080059",  # mexico|home|2017: maroon adidas TRAINING top, not the green home kit
    "/itm/157202019176",  # nigeria|home|2002/04: "KANU 4" player print, front and back
    "/itm/227321387334",  # nigeria|home|2023/24: neck tape reads SUPER FALCONS = the WOMEN national team, on the men key
    "/itm/178402529203",  # noruega|away|2022: Nike PRE-MATCH top (big swoosh graphic), not the away kit
    "/itm/406550893610",  # palmeiras|home|2019: it is a PARAGUAY shirt (APF crest, Copa America Brasil 2019) -- wrong team
    "/itm/257780314196",  # suecia|home|2007: SIGNED -- visible autograph on the chest, the title never said so
    "/itm/358864891571",  # turquia|home|2006/08: generic Nike "Turkiye" shirt with a flag patch and NO TFF crest
    "/itm/168453369244",  # ucrania|away|2021: KRYVBAS (club) under a national key, BACK-ONLY, "P'YATOV 5"
    "/itm/266920231197",  # ucrania|third|2021: SHAKHTAR (club) under a national key, BACK-ONLY, "MYKOLAIV 3"
    "/itm/188946250669",  # velez|home|1996/97: modern reproduction sold as retro at $28.98 (documented template line)
    "/itm/157915617695",  # ucrania|away|2004: match-worn ENGLAND vs UKRAINE shirt -- which team it is cannot be settled
    # chile|home|2015 was dropped, but NOT blocklisted: it is the SAME eBay item
    # as peru|home|2015 (only the _skw tracking param differs), and it landed
    # correctly on peru-retro-2015-home. Blocklisting it would have killed the
    # real Peru offer. Compare the bare /itm/<id>, not the full tracked URL.
    "/itm/366464301890",  # gremio|home|2020/21: player print "Everton Cebolinha 11"
    "/itm/406349343532",  # penarol|home|2015: player print "Federico Valverde"
    "/itm/405840040677",  # penarol|home|2014: player print "Federico Valverde"
    "/itm/405840527030",  # penarol|home|2022: player print "Pablo Bengoechea"
    "/itm/127988762754",  # ajax|away|2020/21: player print "Sergino Dest"
    "/itm/227379515811",  # ecuador|home|2022: player print "Enner Valencia"

    # --- Daily pass 2026-10-05, eBay GB retro (ebay_gb_retro.py) ---
    # The GB pass filters kids/women (KIDS_EXTRA_RE, 10-03) but has NO player-print,
    # no back-only and no not-a-garment check, so 19 of its 103 inserts tonight were
    # printed shirts or bare namesets. Found by a title scan after a 4-item photo
    # spot-check turned up a back-only "KAKA 22". Worth a real filter in that script.
    "/itm/800556538613",  # chelsea-retro-201011-away: Drogba 11 NAMESET heat transfer -- not a garment
    "/itm/394816053864",  # chelsea-retro-202223-home: kids "T Shirt ... 13-15yrs" -- kids tee, not the men shirt
    "/itm/358858900268",  # arsenal-retro-200405-away: player print "No 14 Henry On The Back"
    "/itm/167753269347",  # intermiami-retro-202324-home: player print "Messi 10"
    "/itm/158287204831",  # westham-retro-202425-away: player print "10#PAQUETA"
    "/itm/820131581920",  # norwich-retro-201516-home: player print "Naismith #7", match issue
    "/itm/377544186592",  # acmilan-retro-2007-away: BACK-ONLY photo + player print "KAKA 22" (confirmed by photo)
    "/itm/237102428885",  # gales-retro-2020-away: player print "gunter 2 on the back"
    "/itm/298342268448",  # juventus-retro-199596-home: player number print "#4"
    "/itm/405648425238",  # juventus-retro-2019-home: player print "RABIOT #25", player issue
    "/itm/157782272070",  # liverpool-retro-202324-third: player print "Alexander-Arnold #66"
    "/itm/168573089763",  # mancity-retro-2022-home: player print "Haaland 9"
    "/itm/235880049779",  # manutd-retro-200506-home: player print "Gabriel Heinze #4"
    "/itm/178364438400",  # psg-retro-2018-home: player print "Neymar JR 10"
    "/itm/800561637275",  # psg-retro-201920-third: Verratti 6 NAMESET heat press transfer -- not a garment
    "/itm/298611735731",  # roma-retro-199798-home: player print "Francesco Totti 10"
    "/itm/147202331914",  # roma-retro-201415-home: player print "Totti #10"
    "/itm/278210765932",  # tottenham-retro-2020-home: player print "KANE 10"
    "/itm/358103130098",  # egipto-retro-2018-home: player print "ELMOHAMADY 3"

    # --- Daily pass 2026-10-06: Sport is Good ES/FR, OTHER SPORTS on football
    # national-team keys. Found by scanning each pick's own feed `description`,
    # which states the sport outright ("la pasión del rugby sudafricano", "los
    # apasionados del balonmano") while the TITLE says only "Maillot Domicile
    # France 2025/26" and the collision scan sees nothing. The supplier is the
    # same tell 10-05 named: France football is NIKE, Italy football is ADIDAS,
    # South Africa football is ADIDAS -- so an adidas "France", a Macron
    # "Italie" and a Nike "Sudáfrica" are all a different sport's shirt.
    # 6 of these 9 picks were ALREADY LIVE on the real football fichas from
    # earlier nightly passes (fra-home-2026, fra-away-2026, ita-home-2026,
    # francia-training-202526) and were removed in this pass.
    # Blocklisted by manufacturer style code per the 10-02 rule -- the ES
    # mirror's deep link is an opaque `pclick.php?p=<id>`, so the code only
    # appears in its aw_image_url, which is exactly why is_manually_excluded()
    # takes the image URL alongside the link.
    "iu4616",        # Nike South Africa RUGBY (Springboks) LS home 26/27 -- mined as sudafrica|home
    "kg7514",        # adidas France HANDBALL away 26/27 -- mined as francia|away
    "jp4334",        # adidas France HANDBALL home 25/26 (ES listing) -- mined as francia|home
    "jp4335",        # adidas France HANDBALL home 25/26 (FR listing, same shirt) -- francia|home
    "jp4256",        # adidas France HANDBALL training 25/26 (both mirrors) -- francia|training
    "jy0843",        # adidas France RUGBY away 25/26 -- mined as francia|away
    "700092080001",  # Macron ITALY RUGBY home 25/26 -- mined as italia|home

    # 2026-10-06, PlanetFoot: the Spain 26/27 home+away sold as a "Lamine
    # Yamal 19" PLAYER PRINT, not the plain kit. 10-05 flagged exactly these
    # two and dropped them by hand; they came straight back, so per the
    # README's own rule a class that recurs gets a blocklist entry. One
    # substring covers both colourways and any future variant of it.
    "-lamine-yamal-19-",

    # 2026-10-06, segunda vuelta del mismo barrido: la pasada de MUJER tenia
    # la misma contaminacion y nadie la habia mirado. `francia-third-women` y
    # `francia-training-women` estaban hechas ENTERAS de camisetas de balonmano
    # femenino de Francia (sus dos unicas ofertas cada una), asi que las dos
    # fichas se borraron -- no son cartas vacias, son productos que no debian
    # existir, y el README dice explicitamente que en ese caso NO va alias.
    # KF1713 aparecio al re-correr el pick: con el balonmano fuera, el
    # siguiente candidato de `francia|home` era la camiseta de RUGBY autentica
    # de Francia. Es la razon por la que este filtro se mide dos veces -- sacar
    # un falso positivo puede destapar otro abajo.
    "kl2448",          # adidas Francia BALONMANO femenino third 26/27
    "jp4290",          # adidas Francia BALONMANO femenino entrenamiento 25/26
    "kf1713",          # adidas Francia RUGBY home autentica 25/26
    "smug6s00490frv",  # Macron Francia VOLEIBOL femenino visitante ("FRV" = France Volley)
    "smug6s06800frv",  # Macron Francia VOLEIBOL femenino local

    # --- Daily pass 2026-10-06, eBay US/IT/ES ---
    # CURRENT: equipos equivocados y prendas que no son la camiseta del kit.
    "/itm/407145733240",  # egipto|third: es el LIVERPOOL third con estampado "Mohamed Salah" (Salah es egipcio)
    "/itm/920002876538",  # qatar|away: adidas ORIGINALS (trefoil + "climacool"), prenda de calle, no el kit Nike de la QFA
    "/itm/800187841012",  # costamarfil|home: el titulo vende "Home / Away" en un solo anuncio y la foto es la BLANCA (away)
    "/itm/336494790316",  # celtic|away IT: el titulo dice "DIFETTO" -- prenda con falla, ademas temporada vieja
    "/itm/318851042431",  # intermiami|home IT: estampado de jugador "Lionel Messi #10"
    "/itm/407208681946",  # chivas|away IT: "personalizzata" -- camiseta ya personalizada con nombre/numero
    # RETRO: colisiones de nombre que solo vio el team_collision_scan, mas repros.
    # OJO -- las colisiones Qatar/PSG y Qatar/Argentina de esta noche NO van en
    # esta lista, por la misma razon que las dos de Irlanda del Norte de mas
    # arriba: los cuatro anuncios (PSG third /itm/127925627465, PSG prematch
    # /itm/117117031483, PSG juvenil /itm/389944753123 y Argentina 2023
    # /itm/126714555022) son camisetas LEGITIMAS de equipos que SI estan en el
    # catalogo, y dos de ellas ya estaban vivas en su ficha correcta
    # (`psg-home-kids` y `argentina-retro-2023-home`). Bloquear por id las
    # habria matado ahi tambien, y ademas refresh.py habria dejado de
    # refrescarles el precio para siempre.
    #
    # REGLA, de esta pasada: el id del anuncio solo va a la lista negra cuando
    # la prenda es mala en CUALQUIER clave -- estampado de jugador, no es una
    # prenda, reproduccion, foto que no muestra la camiseta, talle de nino en
    # ficha de adulto, otro deporte. Si el problema es solo que se minó bajo la
    # clave equivocada y el equipo de verdad existe en el catalogo, lo que se
    # excluye es la CLAVE (5o argumento de refresh.py), nunca el anuncio.
    # OJO -- dos anuncios de IRLANDA DEL NORTE minados tambien bajo `irlanda`
    # (/itm/318888620547 current y /itm/396561239768 retro 2020) NO van en esta
    # lista, aunque la colision de equipo sea real: los dos son camisetas
    # GENUINAS que el mismo barrido fileteo correctamente bajo
    # `irlandadelnorte`, que es un TeamKey que si existe en el catalogo. Esta
    # lista casa por URL y no sabe de claves, asi que bloquear el item por id
    # habria borrado tambien la oferta BUENA. Para una colision donde el equipo
    # de verdad SI esta en el catalogo, lo que corresponde es excluir la clave
    # equivocada (5o argumento de refresh.py), no el anuncio. Distinto del caso
    # LDU Quito/Kerala Blasters mas arriba, donde el club real no existe aca y
    # el anuncio no tiene ninguna ficha correcta a la que ir.
    "/itm/388913928460",  # iran|home|2022: es INGLATERRA con estampado Rashford ("World Cup Vs Iran")
    "/itm/178421219869",  # celtic|home|2024/25: "AliExpress ... Sublimata" -- repro sublimada sin licencia (mismo item en IT y ES)
    "/itm/397555334594",  # celtic|home|2006: estampado de jugador "Shunsuke Nakamura"
    # Seis camisetas del INTER DE MILAN minadas bajo `internacional` (Inter de
    # Porto Alegre), todas ademas con estampado "#9 Icardi". La colision de
    # nombre Internacional/Inter no estaba documentada todavia; va aca entera.
    "/itm/158307975077",  # internacional|home|2014/15 -> Inter de Milan #9 Icardi
    "/itm/158307956076",  # internacional|home|2015/16 -> Inter de Milan #9 Icardi
    "/itm/158310565096",  # internacional|home|2017/18 -> Inter de Milan #9 Icardi
    "/itm/158173904347",  # internacional|away|2018/19 -> Inter de Milan #9 Icardi
    "/itm/158158536075",  # internacional|away|2013/14 -> Inter de Milan #9 Icardi
    "/itm/158194960717",  # internacional|third|2015/16 -> Inter de Milan #9 Icardi

    # --- Daily pass 2026-10-06, eBay KIDS ---
    "/itm/297303150327",  # irlanda|home kids: Umbro con patrocinio EIRCOM (1996-2008) -- retro en la pasada actual,
                          # y las fichas de ninos llevan season "2026" fija, asi que entraria fechada mal
    "/itm/204247419112",  # chivas|home kids: roja lisa con "GUADALAJARA" al pecho -- la primera de Chivas es a RAYAS
                          # rojiblancas; esta es una alternativa, y de una temporada vieja
    "/itm/318032057089",  # clubamerica|home kids: "ALVARO FIDALGO NOME SET NUMERI" -- lleva nombre y numero estampados
    "/itm/236792022317",  # intermiami|away kids: la foto es ROSA, que es la PRIMERA de Inter Miami, no la suplente

    # --- Daily pass 2026-10-06, RETRO descartados (21 claves / 21 anuncios) ---
    "/itm/158233687935",  # camerun|away|2016/17: ANTALYASPOR (club turco) bajo clave de Camerun + estampado "#9 Eto'o"
    "/itm/158185197769",  # camerun|home|2015/16: ANTALYASPOR + estampado "#9 Eto'o"
    "/itm/158240131475",  # camerun|home|2016/17: ANTALYASPOR + estampado "#9 Eto'o"
    "/itm/156483440373",  # camerun|home|2020/21: "Forces Armees Et Police" -- equipo militar/policial, no la seleccion
    "/itm/257395446445",  # egipto|away|2020/21: AL AHLY (club) bajo clave de seleccion; el club no existe como TeamKey
    "/itm/278360551610",  # egipto|home|2021/22: AL AHLY (club) bajo clave de seleccion
    "/itm/315860674909",  # guinea|home|2015/16: estampado de jugador "HEITA #15"
    "/itm/304090566471",  # hibernian|away|2019/20: estampado de jugador "Christian Doidge"
    "/itm/185870160992",  # iran|home|2016/17: MALAVAN (club irani) bajo clave de seleccion
    "/itm/188889958159",  # lagalaxy|away|2007: estampado de jugador "Beckham #23"
    "/itm/404777153620",  # orlandocity|home|2018: estampado de jugador "Yoshimar Yotun"
    "/itm/407269014547",  # palmeiras|third|2017: el titulo dice "Replica (Nueva)" -- reproduccion moderna vendida como retro
    "/itm/236723044880",  # portlandtimbers|away|2023/24: "giovane" = talle juvenil
    "/itm/387169359979",  # porto|home|2019/20: "Giovanile (Bambini)" = ninos; el filtro de texto tenia "bambino" pero no "bambini"
    "/itm/168511233943",  # rangers|away|1989: es QPR (QUEENS PARK RANGERS), no el Rangers de Glasgow
    "/itm/226822301314",  # rangers|away|2013: es QPR otra vez, ademas con "#42"
    "/itm/396647995674",  # rangers|away|1990: "SCORE DRAW" -- marca de reproducciones retro con licencia, no la prenda de epoca
    "/itm/267778035809",  # charlton|away|2003/05: la foto es la camiseta ROJA con escudo del Charlton = su PRIMERA, no la suplente
    "/itm/335710717959",  # hibernian|away|2020/21: la unica foto es la BOLSA Macron precintada: la prenda no se ve nunca
    "/itm/168304250079",  # qatar|away|2022/23: la unica foto es una bolsa precintada con una etiqueta de papel: la prenda no se ve
    "/itm/257770547452",  # rangers|away|2011/12: foto SOLO DE ESPALDA, estampado "BUTCHER 6", y ademas AZUL (color de la primera)

    # --- Daily pass 2026-10-06, eBay GB retro: 20 de 106 con estampado de
    # jugador o talle de nino. El filtro nuevo (has_player_print /
    # GB_SINGLE_AGE_RE en ebay_gb_retro.py) habria refusado 18 de estos 20
    # en origen; van igual a la lista negra porque el state file guarda los
    # picks ya encontrados y apply() los re-chequea contra esta lista.
    "/itm/236619315959",  # alhilal-retro-201415-away: AL Hilal Long Sleeve Away Football Shirt 2014-2015 (M) #77 Samaras Jer
    "/itm/178538467108",  # argentina-retro-200607-home: Argentina Football Shirt 2006/2007/2008 Messi 19 Reissue Home Mens 3XL
    "/itm/189038811132",  # portugal-retro-2016-away: 🚨 LAST ONE | Portugal Nike Away 2016 T-shirt | Ronaldo #7 ⭐️ | Small ✅
    "/itm/800436393055",  # tottenham-retro-1991-home: Tottenham Hotspur 1991 Home Shirt Sheringham #10 Umbro NWT XL
    "/itm/257516483694",  # inglaterra-retro-2004-away: Original England Away Football Shirt Jersey 2004 Beckham 7 Adults XL W
    "/itm/377387363219",  # manutd-retro-200910-home: Manchester United Rooney #10 Football Shirt Home Kit 2009/10 Size Medi
    "/itm/366333243086",  # chelsea-retro-2011-away: Chelsea Football Club 2011 2012 Away Shirt Fernando Torres 9  Adidas S
    "/itm/137796825754",  # chelsea-retro-2021-away: Chelsea Away 2021 Football Shirt - UK Size 13 Years (XL) - RRP £64.99.
    "/itm/376374696965",  # juventus-retro-2024-home: JUVENTUS 2024 2025 HOME FOOTBALL SHIRT #4 GATTI ADIDAS JERSEY SIZE M
    "/itm/137722361574",  # arsenal-retro-2006-away: Nike Arsenal 2006 away Shirt Vieira 4 Burgundy Adult Size M Long Sleev
    "/itm/366695241279",  # arsenal-retro-201112-away: Arsenal 2011/12 Away Jersey Mikel Arteta #8 125th Anniversary Edition 
    "/itm/278072039106",  # arsenal-retro-2024-away: NWT 2024 2025 Arsenal Adidas away football shirt SAKA 7 mens Large
    "/itm/157996671853",  # chelsea-retro-201314-away: BNWT CHELSEA 2013/2014 AWAY  SHIRT - Adidas - Men’s Small #10 MATA
    "/itm/398041385825",  # manutd-retro-201718-third: Manchester United 2017/18 Third Shirt Dewitt 10 XL New Tags Defects
    "/itm/157270917443",  # realmadrid-retro-200405-away: RONALDO 9 Real Madrid Shirt  XL - 2004/2005 - Adidas Away Jersey authe
    "/itm/117416415041",  # villarreal-retro-201011-home: 2010-11 Villarreal Home Shirt Cazorla #8
    "/itm/398431466587",  # juventus-retro-200304-away: BNWT Juventus 2003/04 Away Shirt Del Piero 10 (L)
    "/itm/287257495598",  # atleticomadrid-retro-201415-home: BNWT Nike Atlético Madrid Griezmann 7 2014/15 home Football Shirt Play
    "/itm/206604950998",  # acmilan-retro-199798-home: AC Milan Maldini Home 1997-98 Retro Football Shirt Jersey Lotto 23\" P
    "/itm/178325023362",  # mexico-retro-201516-away: Adidas Mexico Away Shirt 2015/16 #14 Chicharito Football Shirt

    # --- Daily pass 2026-10-08, eBay current ---
    "/itm/117141099094",  # ES current intermiami|third: player print Messi #10
    "/itm/117396430018",  # ES current clubamerica|away: personalizada, sin marca
    "/itm/237062477342",  # ES current chivas|home: personalizada (custom print)
    "/itm/318591989998",  # ES current tigresuanl|home: personalizada (custom print)
    "/itm/377495100441",  # ES current cruzazul|third: personalizada (custom print)
    "/itm/398247787068",  # US current rdcongo|away: player print Bakambu #17
    "/itm/137584565454",  # US current alnassr|home: player print Ronaldo #7
    "/itm/267706776222",  # US current alnassr|third: player print RONALDO 7
    "/itm/198412970396",  # US current panama|third: Reebok-labelled Panama fake (Panama is New Balance)
    "/itm/307106252268",  # IT current tigresuanl|home: personalizzata (custom print)
    "/itm/188850339320",  # IT current argelia|home: Messi #10 Argentina shirt filed under Algeria: wrong team + player print
    "/itm/117349522401",  # IT current egipto|home: player print Salah #10
    "/itm/206398318491",  # IT current cruzazul|away: kids size + #8 MIRAYA print
    "/itm/227517990518",  # IT current atleticomineiro|training: training VEST (gilet), not a jersey
    "/itm/136551009470",  # IT current fluminense|home: player print J. Arias
    "/itm/137752536630",  # ES current clubamerica|third: template/unverified brown "Aguilas" shirt labelled America third 26-27
    "/itm/307106243401",  # ES current tigresuanl|away: custom navy/gold home-style shirt titled away
    "/itm/206361070829",  # US current rdcongo|home: player print WISSA #20 + multi-kit template
    "/itm/336774961905",  # US current alnassr|away: player print Ronaldo 7 custom
    "/itm/198389718288",  # US current panama|home: Reebok-labelled Panama fake
    "/itm/198412966890",  # US current panama|away: Reebok-labelled Panama fake
    # --- Daily pass 2026-10-08, eBay kids ---
    "/itm/204224450943",  # ES kids: "GUADALAJARA" training-style shirt, not the home kit
    "/itm/366477551838",  # US kids: Nike 2021/22-era Galatasaray (club is Puma now), old stock
    "/itm/178282680919",  # ES kids: Messi #10 player print
    "/itm/206288404317",  # US kids: Ronaldo 7 print, jersey set
    # --- Daily pass 2026-10-08, eBay retro ---
    "/itm/257760371772",  # retro rangers|away|2011/12: back-only photo + BUTCHER 6 print
    "/itm/167402066892",  # retro rangers|away|2017: Queens Park Rangers (QPR) under rangers
    "/itm/158310281713",  # retro austria|away|2010: Wacker Innsbruck (club) under austria
    "/itm/387467508552",  # retro cruzazul|home|2019/20: kids (giovanile/bambini)
    "/itm/387464954679",  # retro cruzazul|away|2020/21: kids (giovanile/bambini)
    "/itm/176892033970",  # retro leon|away|2023/24: back-only photo with GUARDADO 17 print
    # --- Daily pass 2026-10-08, eBay GB ---
    "/itm/318567698306",  # GB retro: "Score Draw" reproduction sold as RETRO rangers|away|1990
    # --- Daily pass 2026-10-11, eBay ---
    "/itm/198642796126",  # current arminiabielefeld|home: $28.98 no-brand dropship template "JERSEY ... 26-27"
    "/itm/198642796114",  # current arminiabielefeld|away: $28.98 no-brand dropship template "JERSEY ... 26-27"
    "/itm/267768668495",  # current asse|home (eBay ES): same no-brand dropship template "JERSEY ... 26-27"
    "/itm/398011411095",  # retro seattlesounders|home|2024/25: Camiseta Adidas Seattle Sounders Player Home 2024-2025 | XS 
    "/itm/267462668875",  # retro seattlesounders|away|2023/24: Camiseta Adidas Para Hombre M Roja Seattle Sounders FC 2024 
    "/itm/227469700069",  # retro genoa|away|1999/00: Camisa Jersey Kappa 1999-2000 Genoa CFC Reedición Visitante 
    "/itm/880001931707",  # retro nycfc|away|2015: Camiseta Adidas New York City FC 2015 Inaugural Para Hombre 
    "/itm/396254038704",  # retro nycfc|away|2022/23: Camiseta Adidas New York City FC 22/23 Sean Johnson visitant
    "/itm/388693466942",  # retro nyredbulls|home|2023/24: Auténtica camiseta Adidas New York Red Bulls local 2023/24 D
    "/itm/226497436353",  # retro nyredbulls|home|2019: Camiseta de fútbol local grande Amir Murillo Adidas New York
    "/itm/226497438048",  # retro nyredbulls|away|2019: Camiseta de fútbol Amir Murillo Adidas New York Red Bulls 20
    "/itm/167678190298",  # retro nyredbulls|away|2023/24: Camiseta de visitante Daniel Patrick 23/24 de los New York R
    "/itm/158010291254",  # retro nyredbulls|home|2011/12: CAMISETA DE FUTBOL LOCAL NEW YORK RED BULLS MLS 2011/2012 14
    "/itm/206596463153",  # retro nyredbulls|home|2012: Camiseta de fútbol New York Red Bulls pequeña blanca Home Ki
    "/itm/198683287655",  # retro wrexham|away|2024/25: only photo is the sealed bag
    "/itm/135070014832",  # retro wrexham|home|2024: press/model photo; same kit as 2024/25 key
    "/itm/206181331861",  # retro sandiegofc|home|2024/25: SDFC first season is 2025, this is the 2025 shirt (10-09 class)
    # --- Daily pass 2026-10-11, Pro:Direct Soccer: RUGBY shirts on football keys ---
    "castore-england-26-27-home-replica-shirt",  # England RUGBY (Castore, O2, rose) under inglaterra|home
    "castore-england-26-27-alternate-replica-shirt",  # England RUGBY alternate under inglaterra|away
    "macron-wales-26-27-home-replica-shirt",  # Wales RUGBY (Macron, Vodafone, WRU) under gales|home
    # --- Daily pass 2026-10-12, ebay_gb_retro.py (cached re-apply must not bring these back) ---
    "/itm/318408630458",  # arsenal-retro-200607-home: player print Henry; Arsenal Nike 2006/2007 Henry Home Football Shirt Size XL Sphere Dry Ne
    "/itm/257695379132",  # bayern-retro-201819-home: photo does not match 18/19 kit; Bayern Munich Football Shirt Jersey 2018/19 Home (M) 1682
    "/itm/406593112863",  # chelsea-retro-200608-home: signed Lampard; FRANK LAMPARD SIGNED CHELSEA 2006/08 HOME SHIRT (ACG CERT AG17429)
    "/itm/257745284195",  # flamengo-retro-202223-third: player print David Luiz; NEW 2022 2023 Flamengo David Luiz Adidas Third Jersey Shirt Kit Red Ho
    "/itm/407101470033",  # gladbach-retro-201213-home: long sleeve; Borussia Mönchengladbach L/s  Home Shirt 2012/13 SIZE Small bnwt
    "/itm/407059313067",  # liverpool-retro-200708-home: signed Gerrard; STEVEN GERRARD SIGNED LIVERPOOL FC 2007/08 HOME SHIRT (ACG CERT AG1921
    "/itm/277710834096",  # lyon-retro-202021-home: women cut; adidas Ladies Olympique Lyonnais Home Jersey 2020-21 Size M RRP £70 Br
    "/itm/178458556466",  # manutd-retro-200607-away: long sleeve; Manchester United 2006/07 Away Shirt Long Sleeve Adult Small - NEW 
    "/itm/377025680146",  # psg-retro-2020-away: player; RARE PARIS ST GERMAIN 2020 AIR JORDAN PINK PURPLE AWAY SHIRT NEYMAR JR
    "/itm/168647120700",  # realmadrid-retro-2022-home: player print Vinicius; Real Madrid Vinicius Jr 20 Home Jersey 2022 23 Adidas Size 4/M UEFA
    "/itm/406614009756",  # suiza-retro-2024-home: signed Schar; Fabian Schär switzerland 2024 25 Signed Home Shirt with proof
    "/itm/820188422363",  # sportingcp-retro-202425-home: player print Gyokeres; BNWT Sporting CP Original Nike Super Bock Gyokeres 2024/25 Home Shirt 
    "/itm/304421813536",  # francia-retro-2018-away: kids size 7-8; France National Team 2018 Away Football Shirt Size 7-8 Nike Euros Rare
    "/itm/188458254797",  # inglaterra-retro-1982-away: Admiral x Rolling Stones reproduction; Admiral x The Rolling Stones England 1982 Away Shirt Jersey Red S M L 
    "/itm/227204390424",  # bayern-retro-202122-away: player print Kimmich; FC Bayern Munich 2021 2022 Away Jersey Shirt Kimmich Adidas Bundesliga
    "/itm/178482502488",  # bournemouth-retro-202425-home: template render no sponsor; Men's Home Football Shirt Red 2024-2025 Bournemouth Soccer Sport Jerse
    "/itm/365631068903",  # alemania-retro-200405-home: 4-star modern shirt, not 2004; Germany National Team Jersey 2004/05 Home Football Shirt Piet Adidas S
    "/itm/306679094295",  # alemania-retro-199496-away: repro/custom/vest; 1994/96 Germany Away Jersey Shirt Mens L Teal Soccer Football Adidas D
    "/itm/128069241919",  # arsenal-retro-200204-home: repro/custom/vest; Arsenal 2002/04 Home Retro Nike Invincibles Shirt Size L -XL- XXL BNWT
    "/itm/398358978555",  # chelsea-retro-1997-home: repro/custom/vest; Chelsea 1997 Score Draw Home Football Shirt Blue Men's Large
    "/itm/127958709973",  # realmadrid-retro-201920-home: player print Benzema; Real Madrid 2019-20 Home Shirt 9 Benzema
    "/itm/800595642754",  # atleticomadrid-retro-199596-home: repro/custom/vest; Retro Atletico Madrid 1995 1996 Home Football Shirt Puma Marbella Size
    "/itm/820062025967",  # lazio-retro-199900-away: repro/custom/vest; Lazio 1999/00 Away Large Retro Football Shirt Vintage Jersey
    "/itm/178464685575",  # acmilan-retro-199596-away: repro/custom/vest; AC MILAN MILAN HISTORICAL AWAY JERSEY 1995/96 Reissue Men’s Size 3XL
    "/itm/257618321285",  # lazio-retro-202021-home: player print Immobile; Lazio 2020/21 Champions League Home shirt size Medium Immobile
    # --- Daily pass 2026-10-12, AdidasES: Man Utd 26/27 WARM-UP shirts (4 colourways) were
    # replacing the Tiro training shirt KC4872 on manutd-training-202627 (different garment) ---
    "Camiseta_calentamiento_Manchester_United_26-27",
    # --- Daily pass 2026-10-12, eBay GB current, by title/photo ---
    "/itm/318767470265",  # gb current liverpool|away: player print Robertson 26; Liverpool 25/26 Away jersey Size Medium Robertson 26 On The Back
    "/itm/147577777389",  # gb current chelsea|goalkeeper: name print Bonetti No.1; Chelsea 2025-26 Nike Goalkeeper Shirt. XL. Bonetti No.1. NWT
    "/itm/206607763823",  # gb current everton|third: player print 11 Barry; Everton FC 2025/26 Third Shirt 11 Barry BNWT Authentic Size M
    "/itm/366705954979",  # gb current arsenal|home: template collage seller, Player Edition at 19 GBP; Arsenal Home Shirt 26/27 Player Edition Size Large Men’s
    "/itm/168751715810",  # gb current crystalpalace|away: red-blue lightning = 26/27 THIRD (Eagle Wings), away is black; Crystal Palace Away Red and Blue Shirt Adults Medium 26/27 season
    "/itm/198696181991",  # gb current chelsea|home: sponsorless unverifiable 26/27; Chelsea FC Home Jersey Size M Blue Yellow Aero-Fit Soccer Shirt NEW 26
    "/itm/318886884048",  # gb current nottinghamforest|away: only photo is the sealed bag; Nottingham Forest Away Shirt Medium 2026
    "/itm/327383102751",  # gb current ipswichtown|third: long sleeve; Ipswich Town 2025/26 Third Away Long Sleeve Football Shirt XL BNWT
    "/itm/398446867427",  # gb current ipswichtown|goalkeeper: UK 12 = women/kids size; Ipswich Town Purple Goalkeeper Football Shirt 2025/26 BNWT Size  UK 🇬🇧
    "/itm/298535172268",  # gb current burnley|home: wire-mesh replica-factory backdrop, 22 GBP; Burnley F.C. Home Jersey 25/26
    # --- Daily pass 2026-10-12, eBay retro, by title/photo ---
    "/itm/388693448234",  # retro nyredbulls|home|2023/24: player name Daniel Patrick; Autentica maglia Adidas New York Red Bulls Home 2023/24 Daniel Patrick
    "/itm/820150453261",  # retro nyredbulls|away|2022/23: kids 14Y; Adidas New York Red Bulls Maglia Calcio Away Blu 2022/2023 Giovanile 1
    "/itm/265089699630",  # retro lafc|home|2020: kids; Maglia calcio Adidas MLS Los Angeles FC home 2020 giovanile nuova con 
    "/itm/366628236890",  # retro lafc|home|2020: long sleeve; Camiseta de manga larga LAFC 2020 Home nueva con etiquetas
    "/itm/226806591834",  # retro cerclebrugge|home|2013/14: long sleeve; Maglia calcio nuova con etichette Cercle Brugge 2013/14 L Home Masita 
    "/itm/226806591834",  # retro cerclebrugge|home|2013/14: long sleeve; NUEVO CON ETIQUETAS CERCLE BRUGGE 2013/14 L Home Masita L/S Camiseta d
    "/itm/198341250478",  # retro sandiegofc|away|2024: SDFC first season is 2025, not 2024 (10-09/10-11 class); Adidas San Diego FC 2024 maglia away 'bianca' nuova con etichetta tagl
    "/itm/318398065998",  # retro sandiegofc|away|2024: SDFC first season is 2025, not 2024 (10-09/10-11 class); Adidas x San Diego FC 24/25 Autentica Maglia Away Bianca - Taglia - X-
    "/itm/157915621235",  # retro portsmouth|home|2015/16: long sleeve; CAMISETA DE FUTBOL LOCAL PORTSMOUTH 2015/2016 SONDICO TALLA L ADULTO L
    "/itm/317858904420",  # retro dynamokyiv|away|2011/13: signed match-issue Shevchenko; DYNAMO KIEV SHEVCHENKO 2011/2013 MATCH ISSUE FOOTBALL JERSEY AWAY ADID
    "/itm/236934666665",  # retro dynamokyiv|away|2017/18: long sleeve; Dynamo Kyiv 2017 2018 Away Shirt Longsleeve Football Soccer Jersey Adi
    "/itm/196285888957",  # retro dynamokyiv|away|2013/14: long sleeve (photo); Dynamo Kiev 2013 - 2014 Away football Adidas jersey size Small
    "/itm/800761078303",  # retro lafc|home|2021/22: long sleeve; Adidas Maglia Calcio Uomo Los Angeles FC Home Manica Lunga 2021/22 Tag
    "/itm/800761078303",  # retro lafc|home|2021/22: long sleeve; Camiseta de fútbol de manga larga para hombre Adidas Los Angeles FC Ho
    # --- Daily pass 2026-10-13, eBay retro and kids, by title/photo ---
    "/itm/188489126108",  # retro leicester|home|2014/15: used (condition score in title); 4.5/5 Leicester City adults L 2014 home football shirt jersey trikot s
    "/itm/157962811187",  # retro leicester|home|2018/19: player print/name; LEICESTER CITY 2018/2019 HOME FOOTBALL SHIRT ADIDAS 15 SIZE M ADULT
    "/itm/137505219290",  # retro southampton|home|2023/24: long sleeve; Hummel 2023/24 Southampton FC Longsleeve Home Jersey, Shirt, Size Larg
    "/itm/168587810385",  # retro norwich|home|2020: player print/name; NORWICH CITY 2020 2021 HOME FOOTBALL SHIRT 8 SIZE L ADULT MATCH WORN R
    "/itm/166520183394",  # retro norwich|home|2021/22: kids 10Y; Norwich City Joma Soccer Jersey Home Kit 2021-22 English Premier Leagu
    "/itm/236556371299",  # retro norwich|away|2019/20: long sleeve; 2019-20 Errea Norwich Men's Soccer Long Sleeve Away Jersey XXL 2XL Can
    "/itm/158014334094",  # retro blackburn|away|2005: long sleeve; BLACKBURN ROVERS 2005 2006 AWAY FOOTBALL SHIRT LONSDALE LONG SIZE XXL 
    "/itm/278321945392",  # retro millwall|third|2020: long sleeve; Millwall 2020 2021 Third Shirt Size XXL Long Sleeve BNWT Macron Soccer
    "/itm/227313997260",  # retro reading|home|2016/17: long sleeve; NWT READING FC 2016/17 L Home Puma L/S Football Shirt Soccer Jersey Ro
    "/itm/116889116279",  # retro swansea|away|2014: player print/name; Swansea City AFC Jersey - 2014 Away Jersey 6 Ashley Williams - Men's 3
    "/itm/366388128760",  # retro westbrom|home|2006: long sleeve; West Brom 2006 2008 Home Shirt XL Long Sleeve Umbro T Mobile Jersey BN
    "/itm/206211031804",  # retro huddersfield|home|2017/18: used (condition score in title); 2017/18 Huddersfield Town Puma Home Football Shirt - 7/10 - (S)
    "/itm/158091047693",  # retro huddersfield|home|2002: long sleeve; HUDDERSFIELD TOWN 2002 2003 HOME FOOTBALL SHIRT VOI SIZE 2XL ADULT LON
    "/itm/206211030094",  # retro huddersfield|away|2014/15: used (condition score in title); 2014/15 Huddersfield Town Puma Away Football Shirt - 7/10 - (S)
    "/itm/236556402262",  # retro mkdons|away|2019/20: long sleeve; 2019-20 Errea MK Dons SET Men’s Away Long Sleeve Soccer Jersey Extra L
    "/itm/168423718479",  # retro birminghamcity|home|2004: long sleeve; BIRMINGHAM CITY 2004 2005 HOME FOOTBALL SHIRT DIADORA SIZE XXL ADULT L
    "/itm/168477328774",  # retro birminghamcity|away|2020: player print/name; BIRMINGHAM CITY 2020 2021 AWAY FOOTBALL SHIRT NIKE BAILLIE SIZE L ADUL
    "/itm/405005282882",  # retro wrexham|home|2024/25: player print/name; Maglia calcio Home 2024 Macron Wrexham AFC Paul Mullin uomo S Ryan Rey
    "/itm/307222061776",  # retro blackburn|home|2007/08: long sleeve; Blackburn 2007 - 2008 Official Home Long Sleeve Jersey Shirt Kit – US 
    "/itm/376779796231",  # kids southampton|home: Under Armour = 2017-2021 shirt, kids fichas carry no season; Under Armor Southampton Home Soccer Jersey. Youth Medium
    # --- Daily pass 2026-10-14, ebay_gb_retro.py ---
    "/itm/327244088964",  # acmilan-retro-1996-third: reproduction render, Official Licensed Teamwear 40 USD; AC Milan Football Shirt Third 1996 Mens Serie A Official Licensed Team
    "/itm/267498613985",  # watford-retro-2021-home: not the yellow home shirt (cream/navy hoops); Watford Football Shirt Kelme Medium Home Kit Jersey The Hornets 2021 2
    "/itm/286964744666",  # oaklandroots-retro-2023-away: name+number print on back; Oakland Roots SC SOCCER away shirt jersey  Meyba  2023 USL adult SIZE 
    "/itm/236585312558",  # dinamarca-retro-201819-home: Esbjerg FB club shirt under national key; Esbjerg FB Home Football Shirt 2018-2019 (M) Jersey Nike Trikot Denmar
    "/itm/168530105575",  # indonesia-retro-202425-home: pink shirt, home is red - ambiguous; Indonesia National Football Team 2024-25 Home Erspo Red Size 3XL socce
    # --- Daily pass 2026-10-14, eBay current (US/GB) ---
    "/itm/236915929028",  # anderlecht; home: 28.98 USD template seller|JERSEY R.S.C. Anderlecht HOME  26-27
    "/itm/227066315093",  # heerenveen; home: 28.98 USD template seller|JERSEY Heerenveen Mens Home 2025-26
    "/itm/206434444742",  # tottenham; away: outlier 152 GBP stadium replica|Nike Tottenham Hotspur 2025/26 S
    "/itm/407270918602",  # westham; away: long sleeve|Umbro West Ham United 25/26 Long Sleeve Away Shirt L
    "/itm/860036672516",  # westham; third: pre-order P.O|West Ham 2026/27 Third Shirt P.O (Read Descriptio
    "/itm/860036684921",  # wrexham; home: pre-order P.O|Wrexham 2026/27 Home Shirt P.O (Read Description)
    "/itm/198642796125",  # hannover96; home: 28.98 USD template seller|JERSEY Hannover 96 Home Mens 26-27
    "/itm/198642796120",  # hannover96; away: 28.98 USD template seller|JERSEY Hannover 96 Away Mens 26-27
    "/itm/800474733183",  # westham; goalkeeper: sponsorless blank, unverifiable|West Ham United 2025/26 Se
    # --- Daily pass 2026-10-14, eBay retro (US/IT/ES) ---
    "/itm/227531672438",  # anderlecht; home|2019/20: player name Amir Murillo|Amir Murillo Joma RSC Anderlech
    "/itm/226163371441",  # anderlecht; away|2020/21: player name Amir Murillo|Amir Murillo Joma RSC Anderlech
    "/itm/389001135709",  # anderlecht; home|2024: player name Chino Huerta|2024 Authentic R.S.C. Anderlecht H
    "/itm/389001182959",  # anderlecht; away|2024: player name Chino Huerta|2024 Authentic R.S.C. Anderlecht A
    "/itm/193937315669",  # clubbrugge; away|2003: long sleeve|Club Brugge 2003 - 2004 Away Adidas Long Sleeve
    "/itm/177336970962",  # leicester; away|2017/18: long sleeve + VARDY|⚽Maglia manica lunga originale LEICE
    "/itm/236022345564",  # norwich; away|2019/20: long sleeve|Maglia maglia away Norwich City 2019 2020 ma
    "/itm/137420785555",  # southampton; home|2012/13: player name Lallana|Maglia Home Umbro 2012/13 Southampto
    "/itm/137420785555",  # southampton; home|2012/13: player name Lallana|Camiseta Umbro 2012/13 Southampton F
    "/itm/168529677411",  # southampton; home|2003/05: signed (firmata)|MAGLIA CALCIO HOME SAINTS FIRMATA SOUTH
    "/itm/157963324272",  # blackburn; home|2004: signed (firmata)|MAGLIA HOME FOOTBALL BLACKBURN ROVERS 2004
    "/itm/257777873258",  # reading; home|2016/17: player name Quinn|Quinn Reading Jersey Home Football Shi
    "/itm/257777873258",  # reading; home|2016/17: player name Quinn|Camiseta de fútbol local Quinn Reading
    "/itm/117373910974",  # swansea; away|2013/14: 6 Ashley Williams print|Swansea City AFC Jersey - 2014 A
    "/itm/158107699222",  # birminghamcity; home|1971: reedicion (reissue)|CAMISETA DE FUTBOL LOCAL BIRMINGHAM CIT
    "/itm/171843960916",  # watford; away|2011/12: L&S sleeve ambiguous|MAGLIA MAGLIA CALCIO BURRDA MANICA 
    "/itm/171843960916",  # watford; away|2011/12: L&S sleeve ambiguous|CAMISETA DE FUTBOL WATFORD 2011/12 
    # --- Daily pass 2026-10-15, eBay US current ---
    "/itm/267787249725",  # palermo; home: $28.98 JERSEY template seller|JERSEY Palermo Soccer Home Men 26-
    "/itm/267787249727",  # palermo; away: $28.98 JERSEY template seller|JERSEY Palermo Soccer Away Men 26-
    "/itm/376366241249",  # shakhtar; home: $28.98 JERSEY template seller|JERSEY FC Shakhtar Donetsk Mens Ho
    "/itm/227264619518",  # kashimaantlers; home: $28.98 JERSEY template seller|JERSEY Kashima Antlers Home 2026
    "/itm/227264619528",  # urawareds; home: $28.98 JERSEY template seller|JERSEY Urawa Red Diamonds Home 202
    "/itm/366644728237",  # alhilal; home: replica-factory wall photo, generic 26-27 title|26-27 Al-Hilal H
    # --- Daily pass 2026-10-15, eBay retro ---
    "/itm/137148490515",  # palermo; away|2010: player name / signed|Boca Juniors Away Jersey 2010 Martin P
    "/itm/358092430907",  # palermo; away|2004/05: player name / signed|Boca Juniors Away Jersey 2004/05. P
    "/itm/287190462984",  # ssvjahnregensburg; home|2023/24: player name / signed|Maglia SSV Jahn Regensburg 2023/202
    "/itm/900010634178",  # clubbrugge; third|2024/25: player name / signed|Camiseta de fútbol Club Brugge KV 
    "/itm/287190462984",  # ssvjahnregensburg; home|2023/24: player name / signed|Camiseta SSV Jahn Regensburg 2023/2
    # --- Daily pass 2026-10-16, ebay_gb_retro ---
    "/itm/278077283194",  # prestonnorthend-retro-202425-home: womens cut (Ladies Size 18); Preston North End PNE Football Shirt 2024-25 Home - Womans Ladies Size
    # --- Daily pass 2026-10-16, CSV refresh ---
    "nike_ib4606-480",  # FootStoreES francia-training-202526: LONG-SLEEVE Strike top, swapped onto the short-sleeve ficha 10-15 and 10-16
    # --- Daily pass 2026-10-16, eBay current ---
    "/itm/227264619533",  # cerezoosaka-away-2026: $28.98 template seller (JERSEY X Home 2026); JERSEY Cerezo Osaka Away 2026 Mens
    "/itm/287192268345",  # kawasakifrontale-away-2026: $28.98 template seller (JERSEY X Home 2026); JERSEY Kawasaki Frontale Away 2026
    "/itm/227264619530",  # kawasakifrontale-home-2026: $28.98 template seller (JERSEY X Home 2026); JERSEY Kawasaki Frontale Home 2026
    "/itm/137012563714",  # shimizuspulse-home-2026: $28.98 template seller (JERSEY X Home 2026); Shimizu S-Pulse Home Jersey 2026 Mens
    "/itm/227496041873",  # cerezoosaka-home-2026: $28.98 template seller (JERSEY X Home 2026); JERSEY Cerezo Osaka Home 2026 Mens
    "/itm/336811263122",  # arsenal-away-202627: 17.99 GBP player-fit 26/27, implausible price; Arsenal 26/27 Away Player Fit Shirt Size large Men’s
    # --- Daily pass 2026-10-16, eBay retro ---
    "/itm/267158347112",  # wanted ad (*LOOKING FOR*); Oakland Roots 2019 Jersey Home New *LOOKING FOR*
    "/itm/157241468982",  # Al Hilal home listed as purple United, reproduction title; Camiseta de fútbol local para hombre púrpura 2023-2024 Al Hilal United
    # --- Daily pass 2026-10-17, eBay retro by eye ---
    "/itm/257229731550",  # jubiloiwata; home|2018/19 player name|Maglia calcio Jubilo Iwata 2018/2019 Shunsuke
    "/itm/177872334231",  # clubtijuana; home|2023/24 kids|Maglia calcio Club Tijuana Xolos 23/24 Home Futbol n
    "/itm/178442836897",  # clubtijuana; home|2021/22 kids|Maglia calcio Club Tijuana Xolos 21/22 Home Futbol n
    "/itm/176298989471",  # clubtijuana; home|2022/23 kids|Maglia Charly Club Tijuana Xolos 22/23 Home Futbol n
    "/itm/920007785360",  # latvia; home|2009/10 club under national key|LIEPAJAS METALURGS Home 2009-2010
    "/itm/388860651021",  # clubtijuana; home|2020/21 kids|Maglia Charly Club Tijuana Xoloitzcuintles Xolos 20/
    "/itm/178159566465",  # tampicomadero; home|2019/20 kids|Maglia Charly Tampico Madero Jaiba Brava 19/20 Home 
    "/itm/177464485660",  # tampicomadero; home|2021/22 kids|Maglia Charly Tampico Madero Jaiba Brava 21/22 Home 
    # --- Daily pass 2026-10-17, CSV refresh swaps ---
    "maillot-portugal-domicile-nuno-mendes-25-2026",  # PlanetFoot por-home-2026: player print (Nuno Mendes N°25) swapped onto the plain home
    "camiseta-replica-real-betis-primera-equipacion-001478",  # Shop Real Betis realbetis-home-202627: older (Apr 2025) 39.95 replica swapped in for the 26/27 home
    # --- Daily pass 2026-10-18, eBay current ---
    "/itm/257198480493",  # 28.98 template seller; Venezia F.C. Third 2025-26 Jersey
    "/itm/206316063797",  # 28.98 template seller; CURAÇAO Home Mens Jersey 26-27
    "/itm/198081667272",  # name+number print; Atletico Nacional de Medellin Away Jersey 2026 + name + number. BNWT. 
    "/itm/336789435023",  # render-only photo at 17.54 GBP; Millwall 26/27 Home Shirt Size Adults XL
    # --- Daily pass 2026-10-18, eBay retro ---
    "/itm/117346398147",  # player name print (Rivaldo); AEK Athens 2007-08 Puma Home Kit Soccer Jersey Football Shirt Rivaldo 
    "/itm/396362126786",  # damaged (danneggiata); Adidas 19/20 Sporting Kansas City Autentica Maglia Home Uomo Taglia La
    # --- Daily pass 2026-10-18, CSV refresh swaps ---
    "maillot-portugal-domicile-rafael-leao-17-2026",  # PlanetFoot por-home-2026: player print (Rafael Leao N17) swapped onto the plain home
    "adidas-km2002-white",  # FootStoreES lyon-home-202627: "OL Lyonnes" = the women's club's own kit (other crest, Mastercard), not Lyon's
    # --- Daily pass 2026-10-19, CSV swaps ---
    "maillot-portugal-ronaldo-home-rouge-vert-2026-homme",  # por-home-2026: PlanetFoot Ronaldo N°7 print swapped in
    # --- Daily pass 2026-10-19, eBay current ---
    "/itm/188812062363",  # replica player version; Bahia Soccer Jersey Home 26/27 - Player Version ( M, L, XL and 2XL siz
    "/itm/188205496042",  # wire-mesh replica wall; 25-26 Men's Le Havre AC Third Jersey 
    "/itm/336225662944",  # wire-mesh replica wall; JERSEY AJ Auxerre Home 2025-26
    "/itm/820163504039",  # template seller render; Paris FC Home Men Jersey 26-27
    "/itm/267790169013",  # replica-factory hanger 31 EUR; Venezia F.C. Camiseta local 26-27
    "/itm/267790169015",  # replica-factory hanger 31 EUR; Venezia F.C. Camiseta visitante 26-27
    "/itm/227531276400",  # replica-factory hanger 31 EUR; Venezia F.C. Tercera camiseta 26-27
    "/itm/267790169013",  # replica-factory hanger 31 EUR; Venezia F.C. Maglia Home 26-27
    "/itm/178449512638",  # youth size; Maglia calcio futbol portiere Nike Pumas UNAM 2026 nuova con etichette
    # --- Daily pass 2026-10-19, eBay retro ---
    "/itm/157878167703",  # long sleeve; STOKE CITY 2013/2014 AWAY FOOTBALL SHIRT JERSEY ADIDAS SIZE XXL ADULT 
    "/itm/266920227885",  # long sleeve; BNWT HELLAS VERONA 2018 2019 AWAY FOOTBALL SHIRT JERSEY MACRON SIZE S 
    "/itm/177494427454",  # kids (giovani bambini); Maglia Calcio Futbol Lotto Pumas UNAM 08/09 Away Giovani Bambini Tagli
    "/itm/205763308754",  # kids (giovane); Maglia home Nike Pumas UNAM 2018 nuova con etichette giovane media pre
    "/itm/175885826862",  # kids (giovane); Maglia calcio Nike Dri-Fit Pumas UNAM 20/21 Home Futbol nuova con etic
    "/itm/198619561215",  # kids (giovane); PUMA Pumas UNAM 2013/2014 maglia home giovane grande
    # --- Daily pass 2026-12-15, ebay_gb_retro ---
    "/itm/257281400127",  # player print (Ibrahimovic 10) on suecia-retro-2016-home
    "/itm/960245919969",  # Bloemfontein Celtic (South Africa) on celtic-retro-201819-away
    # --- Daily pass 2026-12-16, eBay ---
    "/itm/257899523323",  # back-only BUTCHER 6 print on rangers-retro-201112-away (eBay ES)
    # --- Daily pass 2026-12-19, eBay (photo/title rejects) ---
    "/itm/188934024880",  # 2026-12-19 rejected eBay ES current panama|home; Camiseta roja de fútbol local Reebok Panamá 2026 nueva con etiquetas p
    "/itm/167550913297",  # 2026-12-19 rejected eBay ES current panama|away; JERSEY Panama NATIONAL Soccer Away 2025-26
    "/itm/198381136243",  # 2026-12-19 rejected eBay ES current alnassr|home; Camiseta deportiva local Adidas Christiano Ronaldo Al-Nassr FC 2025/26
    "/itm/188519245052",  # 2026-12-19 rejected eBay ES current fccopenhagen|home; JERSEY FC Copenhagen Home 26-27
    "/itm/960085832283",  # 2026-12-19 rejected eBay ES current realvalladolid|home; CAMISETA LOCAL REAL VALLADOLID 26/27 RÉPLICA
    "/itm/940099976890",  # 2026-12-19 rejected eBay ES current fcmetz|third; FC METZ camiseta para hombre THIRD ML 25/26 POLY mod. KOMBAT 2026 TERC
    "/itm/960324901677",  # 2026-12-19 rejected eBay ES retro venezuela|home|2024/25; Camisa Selección Vinotinto Venezuela FVF 24/25 HOME AWAY JERSEY Rondon
    "/itm/178335321390",  # 2026-12-19 rejected eBay ES retro venezuela|away|1998; Camiseta retro de fútbol para hombre Venezuela visitante 1998
    "/itm/900176619974",  # 2026-12-19 rejected eBay ES retro fenerbahce|away|2024/25; Fenerbahce SK 24/25 Puma DryCell Away Soccer Jersey Shirt Kit Türkiye 
    "/itm/327511340153",  # 2026-12-19 rejected eBay ES retro galatasaray|third|2008/09; Galatasaray 2008-2009 Third Jersey Football Shirt Adidas Avea BNWT Siz
    "/itm/800884771972",  # 2026-12-19 rejected eBay ES retro stpauli|home|1999/00; Maglia calcio Retro FC St. Pauli 1999/00 PUMA Home  TAGLIE DALLA S ALL
    "/itm/800944942269",  # 2026-12-19 rejected eBay US current sandiegofc|home; NWT Adidas San Diego FC 2025-26 Replica Home Jersey Size Medium
    "/itm/287789773731",  # 2026-12-19 rejected eBay US current redstarbelgrade|away; JERSEY Red Star Belgrade Away Mens 26-27
    "/itm/287789773326",  # 2026-12-19 rejected eBay US current leganes|third; JERSEY Leganes Third Mens 26-27
    "/itm/315801605652",  # 2026-12-19 rejected eBay US kids lafc|home; NWT adidas Authentic LAFC Los Angeles Soccer Youth Home Jersey LARGE 1
    "/itm/307221859467",  # 2026-12-19 rejected eBay US kids lafc|away; Adidas x LAFC Away Jersey MLS On-Field Youth Size XL (15-16Y) Green NW
    "/itm/267854468035",  # 2026-12-19 rejected eBay US kids lafc|third; Adidas LAFC Los Angeles FC Third Soccer Jersey Youth Large 13-14Y MLS 
    "/itm/267858080766",  # 2026-12-19 rejected eBay US retro realzaragoza|home|1986/87; NWT Real Zaragoza 86/87 Home Retro Jersey (Large) 
    "/itm/336227424834",  # 2026-12-19 rejected eBay IT current fccopenhagen|home; MAGLIA FC Copenhagen Home 2025-26
    "/itm/287270678660",  # 2026-12-19 rejected eBay IT current nyredbulls|home; ⚽ Maglia Red Bull New York 25/26 Home Autentica Large - NUOVA - MLS Ca
    "/itm/137909047777",  # 2026-12-19 rejected eBay IT kids nyredbulls|away; Adidas New York Red Bulls Jersey Kids XL Red Polyester MLS Away Climal
    "/itm/187335215800",  # 2026-12-19 rejected eBay IT retro stpauli|home|2017/18; St Pauli FC 2017-2018 Home Under Armour Bundesliga Germany football sh
    "/itm/206542176649",  # 2026-12-19 rejected eBay IT retro hullcity|away|2014/15; ⚽ MAILLOT HULL CITY AFC AWAY 2014 2015 LARGE MEYLER 🏴󠁧󠁢󠁥󠁮󠁧󠁿
    "/itm/206622559475",  # 2026-12-19 rejected eBay IT retro seattlesounders|away|2021/22; Maglia calcio away Seattle Sounders 21/22 Adidas autentica taglia XS
    "/itm/198838556355",  # 2026-12-19 rejected eBay IT retro nycfc|home|2015; Maglia Home Adidas New York City FC MLS 2015 Uomo XL Nuova con etichet
    "/itm/324512982616",  # 2026-12-19 rejected eBay IT retro nyredbulls|home|2019/20; Adidas New York Red Bulls Jersey Gray Authentic Home Kit 19-20 Footbal
    "/itm/377320573205",  # 2026-12-19 rejected eBay FR current argelia|home; Maillot Algérie 2026 Domicile Taille L
    "/itm/287567153685",  # 2026-12-19 rejected eBay FR current argelia|away; Maillot Algérie Extérieur 2026-2027
    "/itm/188707448055",  # 2026-12-19 rejected eBay FR current costarica|home; Maillot de foot du Costa Rica domicile 2026
    "/itm/406793442459",  # 2026-12-19 rejected eBay FR retro ghana|home|2022/23; Maillot domicile Bibiani Goldstars S.C. Ghana 2022-23 BNWT taille L
    "/itm/318433230730",  # 2026-12-19 rejected eBay FR retro argelia|home|2022; Maillot Algérie 2022 Adidas Domicile Officiel - Taille L - Neuf avec é
    "/itm/800422344079",  # 2026-12-19 rejected eBay FR retro argelia|home|2024/25; Maillot Algérie Domicile 2024-2025 x Adidas Officiel Neuf Étiquette S 
    "/itm/178552023164",  # 2026-12-19 rejected eBay FR retro argelia|away|2024/25; adidas Maillot Algérie Extérieur 2024-2025 Homme S Blanc/Vert manches 
    "/itm/168688449005",  # 2026-12-19 rejected eBay FR retro argelia|away|2022/23; adidas Maillot Algérie Extérieur 2022-2023 Homme L Manches courtes Bla
    "/itm/307158988013",  # 2026-12-19 rejected eBay FR retro argelia|away|2020/21; adidas Maillot  Algérie extérieur 2020-2021 blanc/vert manches courtes
    "/itm/388988672134",  # 2026-12-19 rejected eBay FR retro argelia|away|2022; Maillot Officiel  de l'Algérie extérieur 2022-Champion du Monde
    "/itm/168914474499",  # 2026-12-19 rejected eBay FR retro austria|away|2010; Maillot de football extérieur Wacker Innsbruck Austria Centenary 2010 
    "/itm/227572718800",  # 2026-12-19 rejected eBay FR retro serbia|home|2022/23; Maillot de football PUMA Serbia 2022/23 domicile BNWT homme
    "/itm/287677898235",  # 2026-12-19 rejected eBay FR retro qatar|home|2022; Marathon Équateur maillot domicile homme XL Qualifiers Qatar 2022
    "/itm/277899594450",  # 2026-12-19 rejected eBay DE current sanlorenzo|third; SAN LORENZO - ORIGINAL DRITTES TRIKOT 2026 - ATOMIK - VERFÜGBARE GRÖßE
    "/itm/366782287854",  # 2026-12-19 rejected eBay DE retro tigresuanl|home|1993/94; Tigres UANL 1993 1994 Retro Home Football Shirt Jersey MASECA Vintage 
    "/itm/178487748752",  # 2026-12-19 rejected eBay DE retro monterrey|home|2024/25; MONTERREY PUMA Heimtrikot 2024-2025 Neu Herren M Kurzarm Jersey mit Mä
    "/itm/358755636852",  # 2026-12-19 rejected eBay DE retro botafogo|away|1995/96; Botafogo 1995/96 Away Medium Retro Football Shirt Vintage Jersey
    "/itm/267413877794",  # 2026-12-19 rejected eBay DE retro fluminense|home|2021; Fluminense Fußball Trikot 2021 Größe L Brasilien Heimtrikot
    "/itm/174839935723",  # 2026-12-19 rejected eBay DE retro egipto|home|2018; Trikot Adidas Ägypten WM 2018 Heim - M. Salah 11 [XL] Home Egypt Muste
    "/itm/174136757019",  # 2026-12-19 rejected eBay DE retro ghana|home|2010; Trikot Puma Ghana 2010 Home [Größe XL] WM 2010 Südafrika. Boateng Sarp
    "/itm/226892762774",  # 2026-12-19 rejected eBay DE retro argelia|away|2024; adidas Men's Algeria Away Shirt 2024 Adult Football Jersey
    "/itm/307115156673",  # 2026-12-19 rejected eBay DE retro costamarfil|home|2024; Ivory Coast Côte d'Ivoire Men's 2024 Kessie Home Shirt Jersey - XL - N
    "/itm/960001669125",  # 2026-12-19 rejected eBay DE retro irlandadelnorte|home|2024/25; NORTHERN IRELAND 2024/25 ADIDAS FOOTBALL HOME SHIRT JERSEY IQ0781 ,MEN
    "/itm/306862128955",  # 2026-12-19 rejected eBay DE retro irlandadelnorte|home|2022/23; Northern Ireland Adidas 2022/2023 Home Football Shirt Jersey - XL - Ne
    "/itm/336936700743",  # 2026-12-19 rejected eBay GB current ipswichtown|away; Ipswich Town FC 2025/26 Adult Away Long-Sleeve Shirt made by Umbro, Si
    "/itm/920251623694",  # 2026-12-19 rejected eBay GB current ipswichtown|goalkeeper; Ipswich Town Lime Goalkeeper Football Shirt 2025/26 BNWT Size XL Men’s
    "/itm/900179644184",  # 2026-12-19 rejected eBay GB current manutd|home; Manchester United Home Shirt 2025/26 Adidas Red – Size M – Snapdragon
    "/itm/128039482018",  # 2026-12-19 rejected eBay GB current manutd|goalkeeper; Size L - Manchester United 25/26 3rd Goalkeeper Shirt Adidas Original
    "/itm/366637052310",  # 2026-12-19 rejected eBay GB current manutd|prematch; Manchester United 25/26 Pre Match Jersey Adults
    "/itm/920156047177",  # 2026-12-19 rejected eBay GB current liverpool|home; Adidas Mens Liverpool FC 25/26 Home Authentic Jersey XXL
    "/itm/278001718070",  # 2026-12-19 rejected eBay GB current liverpool|away; Authentic Liverpool Away Jersey 25/26 Long Sleeve Small Excellent Cond
    "/itm/326720464117",  # 2026-12-19 rejected eBay GB current liverpool|goalkeeper; Liverpool Football Shirt Home Goalkeeper 2025-26 adidas Mint Mens Prem
    "/itm/267870592590",  # 2026-12-19 rejected eBay GB current arsenal|goalkeeper; Adidas Arsenal Goalkeeper Shirt 25/26 Football Shirt Men’s Size L
    "/itm/840182133385",  # 2026-12-19 rejected eBay GB current arsenal|training; adidas 25/26 ‘Madueke 20’ Arsenal exclusive Arsenal Training Shirt Jer
    "/itm/840168927868",  # 2026-12-19 rejected eBay GB current astonvilla|third; Aston Villa Football Shirt Size:L Adidas 2025-26 Third Soccer Top BNWT
    "/itm/336947171238",  # 2026-12-19 rejected eBay GB current astonvilla|training; Aston Villa Adidas 2025/26 Training Shirt Mens Medium Navy Blue JC6981
    "/itm/198780234709",  # 2026-12-19 rejected eBay GB current bournemouth|home; Bournemouth AFC home Shirt season 26/27 Size S - XXL 
    "/itm/178479723852",  # 2026-12-19 rejected eBay GB current bournemouth|goalkeeper; AFC Bournemouth Goalkeeper Shirt 2025/26 Umbro Size L BNWT Long Sleeve
    "/itm/147734512733",  # 2026-12-19 rejected eBay GB current crystalpalace|third; Crystal Palace 25/26 Third Shirt ‘Mitchell’ XXL BNWT
    "/itm/960137006392",  # 2026-12-19 rejected eBay GB current newcastle|third; Adidas Newcastle United 2025/26 Third Shirt Jersey Blue Orange JJ2243 
    "/itm/860122660916",  # 2026-12-19 rejected eBay GB current nottinghamforest|home; Nottingham Forest Home Shirt 25/26 XL
    "/itm/366888868956",  # 2026-12-19 rejected eBay GB current nottinghamforest|away; Replica Nottingham Forest Away Shirt 2026/27
    "/itm/860085983764",  # 2026-12-19 rejected eBay GB current nottinghamforest|third; Nottingham Forest Third Shirt  25/26 Meduim
    "/itm/820393067076",  # 2026-12-20 rejected eBay US current wrexham|home; Macron Wrexham AFC 2026/27 Home Soccer Jersey Sponsorless Men's Small 
    "/itm/900155708733",  # 2026-12-20 rejected eBay US current dynamokyiv|away; FC DYNAMO KYIV AWAY FOOTBALL JERSEY 2026/2027 NEW WITH TAG SIZE M 
    "/itm/940129786115",  # 2026-12-20 rejected eBay US retro coventry|home|2012/13; Coventry City 2012/13 Home Football Shirt Puma 3XL XXXL BNWT Soccer Je
    "/itm/147647858674",  # 2026-12-20 rejected eBay US retro portsmouth|third|2002/03; VINTAGE DSWT  Portsmouth FC 2002-03 Gold Third Jersey TY Sponsor Size 
    "/itm/900175921544",  # 2026-12-20 rejected eBay US retro hearts|home|2024/25; Heart of Midlothian FC Hearts Umbro 24/25 Home Soccer Jersey Shirt Kit
    "/itm/900183476082",  # 2026-12-20 rejected eBay US retro hearts|away|2024/25; Heart of Midlothian FC Hearts Umbro 24/25 Away Soccer Jersey Shirt Kit
    "/itm/820497651908",  # 2026-12-20 rejected eBay US retro bastia|home|2006/07; New Uhlsport 2006-07 SC Bastia Home Soccer jersey XL France Corsica Ra
    "/itm/358310205479",  # 2026-12-20 rejected eBay IT kids sandiegofc|away; Maglia Adidas San Diego FC 2025-26 Youth Away Stadium taglia XS
    "/itm/168855185691",  # 2026-12-20 rejected eBay ES kids nyredbulls|home; Camiseta de fútbol local blanca Adidas MLS de los New York Red Bulls p
    "/itm/840235311197",  # 2026-12-20 rejected eBay ES retro seattlesounders|third|2014; Seattle Sounders FC 2014 Third Jersey Adidas Black Green XL NWT DEADST
    "/itm/305959998815",  # 2026-12-20 rejected eBay ES retro nyredbulls|home|2019; NWT! Adidas New York Red Bulls 2019 Home Player Version Men’s XL Jerse
    "/itm/800908865821",  # 2026-12-20 rejected eBay FR retro galatasaray|away|2024/25; Maillot Galatasaray Extérieur 2024-2025 x Puma Officiel Neuf Étiquette
    "/itm/206542097345",  # 2026-12-20 rejected eBay FR retro galatasaray|third|2020/21; ⚽ MAILLOT  GALATASARAY THIRD 2020 2021 LARGE AKTÜRKOĞLU 🇹🇷
    "/itm/920100902095",  # 2026-12-20 rejected eBay FR retro realvalladolid|home|2020/21; Maillot Real Valladolid Adidas 2020/2021 Domicile Taille M Liga Espagn
    "/itm/168914475061",  # 2026-12-20 rejected eBay FR retro stpauli|home|2013/14; Maillot de football domicile FC St. Pauli Allemagne 2013/2014 Do You..
    "/itm/188059727603",  # 2026-12-20 rejected eBay FR retro stpauli|home|2017/18; St Pauli FC 2017-2018 Home Under Armour Bundesliga Germany football sh
    "/itm/840108071849",  # 2026-12-20 rejected eBay DE current qatar|prematch; Adidas Qatar Pre Match Shirt Bnwt 2026 World Cup Size Medium
    "/itm/267652812672",  # 2026-12-20 rejected eBay DE current fenerbahce|training; Fenerbahce 2025/26 First Team Navy T-Shirt Official Training Jersey He
    "/itm/227592611640",  # 2026-12-20 rejected eBay DE retro serbia|home|2022/23; Serbia Pro Home Shirt 2022/23 PUMA Player Version Jersey BNWT Men's La
    "/itm/137542347607",  # 2026-12-20 rejected eBay DE retro china|away|2018; Guangdong South China Tiger Shirt Herren Large blau Kelme Auswärtstrik
    "/itm/285718066780",  # 2026-12-20 rejected eBay DE retro nuevazelanda|home|2024; Dynasty New Zealand Warriors 2024 NRL Heim Trikot Neu mit Etikett S M 
    "/itm/285718072585",  # 2026-12-20 rejected eBay DE retro nuevazelanda|away|2024; Dynasty New Zealand Warriors 2024 NRL Away Trikot Neu mit Etikett S M 
    "/itm/900137114058",  # 2026-12-20 rejected eBay DE retro jamaica|home|2004/06; BNWT Authentic Jamaica 2004/06 Home Shirt (XL) New Rare Soccer Jersey 
    "/itm/178539005490",  # 2026-12-20 rejected eBay DE retro galatasaray|home|2018/19; Trikot Nike Galatasaray Istanbul 2018-2019 Home | Heim Gala
    "/itm/188542925655",  # 2026-12-20 rejected eBay DE retro galatasaray|away|2024/25; PUMA Galatasaray Istanbul Auswärtstrikot Away Jersey 2024/2025 [779652
    "/itm/198780203379",  # 2026-12-20 rejected eBay GB current sunderland|home; Sunderland Fc home football t-shirt season 26/27 Size S -XXL
    "/itm/407442228810",  # 2026-12-20 rejected eBay GB current westham|home; Umbro West Ham United 25/26 Home Shirt XXL(BNWT)
    "/itm/407433294818",  # 2026-12-20 rejected eBay GB current westham|away; Umbro West Ham United  Men’s Away Shirt 25/26 XL(BNWT)
    "/itm/377725393953",  # 2026-12-20 rejected eBay GB current westham|third; Umbro West Ham United 25/26 Third Football Jersey
    "/itm/117571890693",  # 2026-12-20 rejected eBay GB current wolves|third; Wolves Wolverhampton Wanderers 2025/26 Third Shirt Men’s Size Small Su
    "/itm/366856764915",  # 2026-12-20 rejected eBay GB current celtic|home; Celtic FC Home Football Shirt 26/27 ADULT SIZE LARGE
    "/itm/366856719215",  # 2026-12-20 rejected eBay GB current celtic|away; Celtic FC Away Football Shirt 26/27 ADULT SIZE XL
    "/itm/840206834823",  # 2026-12-20 rejected eBay GB current rangers|away; RANGERS AWAY SHIRT 2026 2027- SIZE LARGE - BRAND NEW WITH TAGS
    "/itm/377732734083",  # 2026-12-20 rejected eBay GB current rangers|goalkeeper; Glasgow Rangers Large Home Goalkeeper Shirt - 2025/26
    "/itm/327446418336",  # 2026-12-20 rejected eBay GB current coventry|away; COVENTRY CITY FC AWAY CHAMPIONSHIP WIN Shirt 2025/26 2XL BNWT £60.00
    "/itm/327490596959",  # 2026-12-20 rejected eBay GB current coventry|goalkeeper; COVENTRY CITY FC 2025/26 GoalKeeper Keeper Shirt (N.o 13 on shirt back
    "/itm/801020217065",  # 2026-12-21 rejected eBay US current hibernian|home; JERSEY Hibernian Home Mens 26-27
    "/itm/801020221947",  # 2026-12-21 rejected eBay US current hibernian|away; JERSEY Hibernian Away Mens 26-27
    "/itm/801020220286",  # 2026-12-21 rejected eBay US current hibernian|third; JERSEY Hibernian Third Mens 26-27
    "/itm/366777642581",  # 2026-12-21 rejected eBay US current norwich|home; Joma Norwich City 2026-27 Home Jersey Yellow Green New
    "/itm/336860211342",  # 2026-12-21 rejected eBay FR current nyredbulls|away; New York Red Bulls - Maillot extérieur motif/style Adidas 25/26 - Homm
    "/itm/137044406148",  # 2026-12-21 rejected eBay IT current dynamokyiv|home; KUDRIVKA 2025-26 HOME Match ISSUE SHIRT JERSEY GUSEV #30 Ukraine DYNAM
    "/itm/900179410880",  # 2026-12-21 rejected eBay IT current wrexham|third; Wrexham AFC Macron Authentic Third Soccer Football Jersey Shirt EU 4XL
    "/itm/364094896733",  # 2026-12-21 rejected eBay ES retro sampdoria|home|2010/11; 7471 UC SAMPDORIA SPONSOR ERG MÓVIL PARA CAMISETA DE CASA Y COPA 2010/
    "/itm/287490755139",  # 2026-12-21 rejected eBay DE retro hullcity|away|2016/17; 2016 2017 Hull City neu mit Etikett signiertes Auswärts Fußballtrikot 
    "/itm/128142804144",  # 2026-12-21 rejected eBay DE retro seattlesounders|home|2014; Seattle Sounders 2014 Adidas Heim Fußball Shirt Trikot Dempsey 2 Herre
    "/itm/900183209279",  # 2026-12-21 rejected eBay IT retro hearts|home|2024/25; Heart of Midlothian FC Hearts Umbro 24/25 Home Soccer Jersey Shirt Kit
    "/itm/960289388889",  # 2026-12-21 rejected eBay FR retro nyredbulls|home|2010/11; Maillot de football domicile New York Red Bulls 2010/2011 Adidas taill
    "/itm/298171795029",  # 2026-12-21 rejected eBay DE retro seattlesounders|home|2018; neu Adidas Trikot MLS Seattle Sounders XBOX grün Heim home Gr. S USA e
    "/itm/389734839419",  # 2026-12-21 rejected eBay DE retro seattlesounders|home|2024/25; Seattle Sounders Adidas Heimtrikot 2024-2025 Neu Herren Größen Trikot 
    "/itm/137911503525",  # 2026-12-21 rejected eBay US retro huddersfield|home|2024/25; Men's Replica Umbro Huddersfield Town Home Jersey 24/25 Size 2XL NWT
    "/itm/174831289662",  # 2026-12-21 rejected eBay US retro huddersfield|home|2020/21; HUDDERSFIELD TOWN 2020/21 HOME (XL, L) UMBRO SH/SLEEVE BLUE/WHITE SOCC
    "/itm/178063038906",  # 2026-12-21 rejected eBay DE retro hullcity|home|2024/25; HULL CITY FOOTBALL SHIRT Größe M 2024-25 Trikot Fußball Trikot Home To
    "/itm/178307762261",  # 2026-12-21 rejected eBay IT retro portsmouth|away|2009/10; MAGLIA CALCIO FIRMATA PORTSMOUTH FC 2009 2010 AWAY #32 YEBDA TAGLIA XL
    "/itm/398235805965",  # 2026-12-21 rejected eBay IT retro wrexham|third|2024; Authentic Wrexham AFC Football 2024 Forbidden EFL Third Jersey Soccer 
    "/itm/960266629678",  # 2026-12-21 rejected eBay ES retro hearts|home|2022/23; Camiseta de fútbol local 22/23 Umbro Heart of Midlothian FC kit de man
    "/itm/116146501106",  # 2026-12-21 rejected eBay US retro almagro|home|2024; #24 Camiseta De Almagro Titular 2024 Il  (s-M-L-XL-) consulta el Talle
    "/itm/168703280074",  # 2026-12-21 rejected eBay US retro leicester|home|2015/16; Mahrez #26 Leicester City 2015/16 Home Shirt Retro Jersey -Mens Size L
    "/itm/800691813499",  # 2026-12-21 rejected eBay US retro leicester|home|2016; Mahrez #26 Leicester City 15/2016 Home Jersey Retro Shirt - Size Men L
    "/itm/407380898463",  # 2026-12-21 rejected eBay US retro leicester|home|2023; Adidas Leicester City 2023 Home Jersey L Souttar - Signed Match Issue 
    "/itm/406223908642",  # 2026-12-21 rejected eBay US retro leicester|home|2014/15; LEICESTER CITY 2014 2015 HOME SHIRT JERSEY PUMA sz M MEN #3 CHILWELL
    "/itm/227586082961",  # 2026-12-21 rejected eBay US retro leicester|away|2020/21; Leicester City 2020/21 Away Vardy # 9 Jersey name Set ProSoccer Appare
    "/itm/800934539102",  # 2026-12-21 rejected eBay US retro blackburn|home|2007/08; Umbro Blackburn Rovers 2007-08 Home Long Sleeve Soccer Jersey Men's M
    "/itm/227624347271",  # 2026-12-21 rejected eBay US retro hibernian|home|2007/08; BNWT HIBERNIAN 2007/2008 HOME FOOTBALL SHIRT SOCCER JERSEY SQUAD SIGNE
    "/itm/287151255019",  # 2026-12-21 rejected eBay DE retro hullcity|away|2015/16; 2015 2016 Hull City Brandneu mit Etikett L/S Auswärts Fußballtrikot Er
    "/itm/287727124776",  # 2026-12-21 rejected eBay GB current norwich|home; Long Sleeve 2025-26 Norwich City Home Shirt
    "/itm/860002114547",  # 2026-12-21 rejected eBay GB current millwall|home; Millwall 26/27 Home Shirt Size Adults XL
    "/itm/188441685130",  # 2026-12-21 rejected eBay GB current peterboroughunited|home; Peterborough United Football Shirt 3XL Home Top 2025-26 Jersey soccer 
    "/itm/178176246786",  # 2026-12-21 rejected eBay GB current peterboroughunited|away; Peterborough United Football Shirt medium Away 2025-26 Jersey soccer O
    "/itm/188295494763",  # 2026-12-21 rejected eBay GB current watford|home; Watford FC Football Shirt Home Large, XL, XXL Soccer Jersey 2025/26 Fo
    "/itm/227658170543",  # 2026-12-21 rejected eBay GB current norwich|goalkeeper; BNWT Norwich City Goalkeeper L/S Silver Football Shirt 2026/27 - Size 
    "/itm/227663724466",  # 2026-12-21 rejected eBay GB current watford|away; Watford away shirt, small adult, 2026-27, BNWT see comments re authent
    "/itm/880194829168",  # 2026-12-21 rejected eBay GB retro leicester|home|1994; 1994 Leicester City Home Retro Shirt (modern reproduction)
    "/itm/800733408775",  # 2026-12-21 rejected eBay GB retro realvalladolid|home|2024/25; same photo as the eBay DE line (cross-listing)
    "/itm/284180362132",  # 2026-12-21 rejected eBay FR retro lafc|away|2020/21; same photo as the line already on lafc-retro-2020-away
    "/itm/267414259888",  # 2026-12-22 rejected eBay US retro cheltenhamtown|home|2022/24; title drop: BNWT Cheltenham Town Signed Home Football Shirt 2022/24 Adul
    "/itm/226197798033",  # 2026-12-22 rejected eBay US retro anderlecht|home|2020/21; Murillo print: Amir Murillo Joma 2020/21 RSC Anderlecht Home Soccer Jersey 
    "/itm/267832332547",  # 2026-12-22 rejected eBay US retro hertaberlin|home|2009/10; template: JERSEY Hertha Berlin Mens Home 09-10
    "/itm/336931518876",  # 2026-12-22 rejected eBay US retro hertaberlin|home|2023/24; title drop: Nike Hertha BSC 2023/24 Home Football Shirt Jindaoui #17 Siz
    "/itm/800904745013",  # 2026-12-22 rejected eBay US retro hertaberlin|home|2004/05; template: JERSEY Hertha Berlin Home Mens 04-05
    "/itm/287794782347",  # 2026-12-22 rejected eBay US retro hertaberlin|home|1973/74; title drop: JERSEY Hertha Berlin Home LS Retro Mens 73-74
    "/itm/336923210708",  # 2026-12-22 rejected eBay US retro holsteinkiel|away|2018/19; same photo as the ficha: Puma Holstein Kiel 2018-19 Away Jersey Unisex Small White Bl
    "/itm/307338424818",  # 2026-12-22 rejected eBay US retro vflbochum|third|2024/25; price outlier 160+40 USD: Mizuno VfL Bochum 2024-25 Third Soccer Jersey Shirt L NWT P2
    "/itm/407444667374",  # 2026-12-22 rejected eBay IT retro leicester|away|2018/19; same photo as the ficha: AUTHENTIC Adidas Classic Leicester City 2018-2019 Away Jerse
    "/itm/317693764406",  # 2026-12-22 rejected eBay IT retro watford|home|2017/18; title drop: Watford (The Hornets) maglia home 2017/18 n.25 "Mummy" magli
    "/itm/183669747290",  # 2026-12-22 rejected eBay IT retro reading|home|2012/13; multi-size reproduction: READING 2012/13 HOME (2XL, M, S) BLUE/WHITE PUMA SH/SLEEVE S
    "/itm/407437294108",  # 2026-12-22 rejected eBay FR retro sampdoria|home|2010/11; ERG sponsor patch: 7471 UC SAMPDORIA Sponsorship Maillot Domicile + Coupe 2010/
    "/itm/236786287311",  # 2026-12-22 rejected eBay FR retro cesena|third|2018/19; same photo as the ficha: Maillot de football Cesena FC Third 2018-2019 (M) Mizuno Mag
    "/itm/860131783750",  # 2026-12-22 rejected eBay FR retro portsmouth|away|2003/04; +2.78 seller: Portsmouth FC maillot extérieur 2003-2004 bleu/rouge taille 
    "/itm/307325907055",  # 2026-12-22 rejected eBay DE retro rbsalzburg|home|2024/25; same photo as the ficha: Puma RB Salzburg Heimtrikot 24/25 Trikot Fußballtrikot Fansh
    "/itm/167805183808",  # 2026-12-22 rejected eBay DE retro eibar|away|2015/16; title drop: SD Eibar Puma 2015-16 Player Issue Away Shirt NEU Spanien Fu
    "/itm/167805186124",  # 2026-12-22 rejected eBay DE retro granada|away|2014/15; title drop: Granada CF Joma Player Issue 2014-15 Away Shirt NEU Spanien 
    "/itm/407427686983",  # 2026-12-22 rejected eBay DE retro sampdoria|home|2010/11; ERG sponsor patch: DECOGRAPHICS UC SAMPDORIA Sponsor ERG Mobile Für Heim Trikot
    "/itm/267839968905",  # 2026-12-22 rejected eBay US current hertaberlin|third; template: JERSEY Hertha Berlin Third Mens 26-27
    "/itm/336374501099",  # 2026-12-22 rejected eBay FR current sampdoria|training; grey training vs the blue ficha: UC SAMPDORIA – MAILLOT D'ENTRAÎNEMENT PLAYER - MACRON - Sais
    "/itm/800980153770",  # 2026-12-22 rejected eBay GB current nottinghamforest|away; Murillo print: Murillo Nottingham Forest 2025/26 Away Shirt - Size Medium
    "/itm/336947142068",  # 2026-12-22 rejected eBay GB current astonvilla|training; under 32 GBP: Aston Villa Adidas 2025/26 Training Shirt Jersey Blue Men's 
    "/itm/366860611481",  # 2026-12-22 rejected eBay FR retro sampdoria|home|2010; Kappa 301GNK0 without sponsor, season 09/10 vs 10/11 unverifiable
    "/itm/198403455682",  # 2026-12-23 rejected eBay US palermo-retro-200304-home
    "/itm/287595563868",  # 2026-12-23 rejected eBay US palermo-retro-201213-home
    "/itm/800904745006",  # 2026-12-23 rejected eBay US palermo-retro-200708-home
    "/itm/407029227947",  # 2026-12-23 rejected eBay US perugia-retro-200304-third
    "/itm/820472658921",  # 2026-12-23 rejected eBay US spartaprague-retro-199697-home
    "/itm/287701084219",  # 2026-12-23 rejected eBay US kaizerchiefs-retro-199899-home
    "/itm/377640869162",  # 2026-12-23 rejected eBay US yokohamafmarinos-retro-2023-third
    "/itm/960222168835",  # 2026-12-23 rejected eBay IT prestonnorthend-retro-202425-home
    "/itm/900179410874",  # 2026-12-23 rejected eBay IT clubbrugge-retro-202425-third
    "/itm/820093492413",  # 2026-12-23 rejected eBay IT hertaberlin-retro-199899-home
    "/itm/287236800964",  # 2026-12-23 rejected eBay IT vflbochum-retro-202425-home
    "/itm/287737127703",  # 2026-12-23 rejected eBay US yokohamafmarinos|home
    "/itm/198660179665",  # 2026-12-23 rejected eBay US dinamozagreb|home
    "/itm/198878279441",  # 2026-12-23 rejected eBay US palermo|away
    "/itm/157241457464",  # 2026-12-23 rejected eBay ES leicester-retro-202324-third
    "/itm/186831559978",  # 2026-12-23 rejected eBay ES mkdons-retro-201415-away
    "/itm/405853889661",  # 2026-12-23 rejected eBay FR parisfc-retro-1900-third
    "/itm/860239073727",  # 2026-12-23 rejected eBay FR psg-retro-201516-home
    "/itm/336420960304",  # 2026-12-23 rejected eBay FR psg-retro-200304-home
    "/itm/860221894969",  # 2026-12-23 rejected eBay FR psg-retro-201314-home
    "/itm/860220744709",  # 2026-12-23 rejected eBay FR psg-retro-200405-home
    "/itm/860241448798",  # 2026-12-23 rejected eBay FR psg-retro-201920-away
    "/itm/257889265450",  # 2026-12-23 rejected eBay FR psg-retro-200304-third
    "/itm/801054474097",  # 2026-12-23 rejected eBay FR marseille-retro-201920-home
    "/itm/137577324008",  # 2026-12-23 rejected eBay FR marseille-retro-2020-home
    "/itm/168914459339",  # 2026-12-23 rejected eBay FR marseille-retro-199293-home
    "/itm/860213919222",  # 2026-12-23 rejected eBay FR marseille-retro-202324-away
    "/itm/800692079374",  # 2026-12-23 rejected eBay FR marseille-retro-2024-third
    "/itm/226824170763",  # 2026-12-23 rejected eBay FR marseille-retro-2011-third
    "/itm/366700106191",  # 2026-12-23 rejected eBay FR lyon-retro-202021-home
    "/itm/820268156119",  # 2026-12-23 rejected eBay FR lyon-retro-202122-home
    "/itm/128173409057",  # 2026-12-23 rejected eBay FR lille-retro-202425-home
    "/itm/236290919913",  # 2026-12-23 rejected eBay FR lille-retro-201819-home
    "/itm/800666572362",  # 2026-12-23 rejected eBay FR lens-retro-201920-home
    "/itm/840231047035",  # 2026-12-23 rejected eBay FR toulouse-retro-201213-home
    "/itm/336830781802",  # 2026-12-23 rejected eBay FR toulouse-retro-201920-away
    "/itm/377460220489",  # 2026-12-23 rejected eBay FR fcmetz-retro-200001-away
    "/itm/178473464375",  # 2026-12-23 rejected eBay FR lorient-retro-202021-away
    "/itm/960289395925",  # 2026-12-23 rejected eBay FR anderlecht-retro-201516-home
    "/itm/287251393242",  # 2026-12-23 rejected eBay FR strasbourg|goalkeeper
    "/itm/365797079240",  # 2026-12-23 rejected eBay FR parisfc|third
    "/itm/287805680542",  # 2026-12-23 rejected eBay FR psg|home
    "/itm/287805679375",  # 2026-12-23 rejected eBay FR psg|away
    "/itm/900153671398",  # 2026-12-23 rejected eBay FR psg|third
    "/itm/147715710960",  # 2026-12-23 rejected eBay FR psg|training
    "/itm/318823098932",  # 2026-12-23 rejected eBay FR marseille|home
    "/itm/137743355798",  # 2026-12-23 rejected eBay FR marseille|away
    "/itm/206092192672",  # 2026-12-23 rejected eBay FR marseille|third
    "/itm/801016717129",  # 2026-12-23 rejected eBay FR monaco|home
    "/itm/237040678487",  # 2026-12-23 rejected eBay FR lille|home
    "/itm/287626825844",  # 2026-12-23 rejected eBay FR strasbourg|home
    "/itm/366533418803",  # 2026-12-23 rejected eBay FR kids psg|home
    "/itm/137881955941",  # 2026-12-23 rejected eBay FR kids psg|away
    "/itm/820405399804",  # 2026-12-23 rejected eBay DE coventry-retro-199496-home
    "/itm/326724488321",  # 2026-12-23 rejected eBay DE coventry-retro-202324-away
    "/itm/117530387308",  # 2026-12-23 rejected eBay DE hearts-retro-202324-home
    "/itm/116889432872",  # 2026-12-23 rejected eBay DE hearts-retro-201819-away
    "/itm/800384617610",  # 2026-12-23 rejected eBay DE dynamokyiv-retro-202425-home
    "/itm/860162571258",  # 2026-12-23 rejected eBay GB sunderland|home
    "/itm/407451162343",  # 2026-12-23 rejected eBay GB tottenham|third
    "/itm/407265212343",  # 2026-12-23 rejected eBay GB westham|away
    "/itm/377756294264",  # 2026-12-23 rejected eBay GB celtic|away
    "/itm/960307227764",  # 2026-12-23 rejected eBay GB rangers|away
    "/itm/860186706064",  # 2026-12-23 rejected eBay GB hullcity|home
    "/itm/860186713121",  # 2026-12-23 rejected eBay GB hullcity|away
    "/itm/128216599978",  # 2026-12-23 rejected eBay GB celtic|home
    "/itm/327444976774",  # 2026-12-23 rejected eBay GB coventry|away
    "/itm/157359595812",  # 2026-12-23 rejected eBay GB hearts-retro-201920-away
    "/itm/189040407388",  # 2026-12-23 rejected eBay GB monza-retro-202324-third
    "/itm/237237475019",  # 2026-12-23 rejected eBay GB ssvjahnregensburg-retro-202324-home
    "/itm/960062207573",  # 2026-12-23 rejected eBay GB hearts-retro-201011-home
    "/itm/307213025669",  # 2026-12-23 rejected eBay outlier price (J-League import 225-298 USD / Coventry 97/98 272 EUR / Wrexham 23/24 DE 280 EUR)
    "/itm/158308431524",  # 2026-12-23 rejected eBay outlier price (J-League import 225-298 USD / Coventry 97/98 272 EUR / Wrexham 23/24 DE 280 EUR)
    "/itm/158335993756",  # 2026-12-23 rejected eBay outlier price (J-League import 225-298 USD / Coventry 97/98 272 EUR / Wrexham 23/24 DE 280 EUR)
    "/itm/307293025507",  # 2026-12-23 rejected eBay outlier price (J-League import 225-298 USD / Coventry 97/98 272 EUR / Wrexham 23/24 DE 280 EUR)
    "/itm/137736573333",  # 2026-12-23 rejected eBay outlier price (J-League import 225-298 USD / Coventry 97/98 272 EUR / Wrexham 23/24 DE 280 EUR)
    "/itm/386853664076",  # 2026-12-23 rejected eBay outlier price (J-League import 225-298 USD / Coventry 97/98 272 EUR / Wrexham 23/24 DE 280 EUR)
    "/itm/377242359780",  # 2026-12-24 eBay rangers-retro-202324-home: es la de entrenamiento celeste 32Red, no la titular
    "/itm/158308280260",  # 2026-12-25 rejected eBay ES kashimaantlers|home: Camiseta deportiva local Nike de Kashima Antlers 2
    "/itm/158336138809",  # 2026-12-25 rejected eBay ES yokohamafmarinos|home: Camiseta local Yokohama F. Marinos 2026 Adidas J.L
    "/itm/267787249724",  # 2026-12-25 rejected eBay ES palermo|home|1993/94: JERSEY Palermo Retro 93-94 Home Hombre
    "/itm/157260303071",  # 2026-12-25 rejected eBay ES palermo|third|2023/24: Camiseta de fútbol para hombre blanca 2023-2024 Pa
    "/itm/296770846715",  # 2026-12-25 rejected eBay ES bari|home|2024/25: SSC Bari Errea Home 2024-25 Camiseta M #19 Fallett
    "/itm/365229847790",  # 2026-12-25 rejected eBay ES bari|away|2011/12: Camiseta Camiseta Rara Camiseta Camiseta As Bari 2
    "/itm/275190999778",  # 2026-12-25 rejected eBay ES numancia|away|2017/18: 2560/165 ERREA C.D.NUMANCIA DE SORIA CAMISETA CARR
    "/itm/364478967024",  # 2026-12-25 rejected eBay ES numancia|third|2018/19: 4800/523 ERREA NUMANCIA DE SORIA CD TERCERA CAMISE
    "/itm/205585267084",  # 2026-12-25 rejected eBay ES palermo|home|2024/25: Camiseta deportiva de fútbol local Puma Palermo au
    "/itm/327479770778",  # 2026-12-25 rejected eBay ES perugia|home|2019/20: Perugia Jersey 2019/2020 Home NEW Football Soccer 
    "/itm/318820162757",  # 2026-12-25 rejected eBay ES perugia|home|1998/99: Maglia Nakata Perugia 1998-1999 Home Taglia L
    "/itm/900193995657",  # 2026-12-25 rejected eBay ES dinamozagreb|third|2024/25: Dinamo Zagreb 24/25 Castore Third Soccer Jersey Sh
    "/itm/388065085682",  # 2026-12-25 rejected eBay ES numancia|away|2024/25: Numancia CD Errea visitante camiseta de fútbol 202
    "/itm/157952822647",  # 2026-12-25 rejected eBay ES alhilal|home|2024/25: Camiseta Al Hilal Home 2024/25 Puma Neymar Jr 10 A
    "/itm/157241472105",  # 2026-12-25 rejected eBay ES alhilal|away|2023/24: Camiseta de fútbol para hombre visitante blanca 20
    "/itm/167714091945",  # 2026-12-25 rejected eBay ES alhilal|third|2023/24: Camiseta de fútbol para hombre Third negra 2023-20
    "/itm/175137536696",  # 2026-12-25 rejected eBay US cuba|third|2013/15: CUBA 2013/15 THIRD KIT (3XL,2XL,XL,L,M) BLUE S/SLV
    "/itm/156040575523",  # 2026-12-25 rejected eBay US cambodia|home|2024/25: Cambodia National Football Team Home Jersey 2024/2
    "/itm/840223408949",  # 2026-12-25 rejected eBay US keralablasters|home|2023/24: 2023-24 Kerala Blasters Player Edition Home Shirt 
    "/itm/900072299321",  # 2026-12-25 rejected eBay US brescia|home|2000/01: Brescia Calcio 00/01 Home #10 BAGGIO Jersey | BNWO
    "/itm/900072306988",  # 2026-12-25 rejected eBay US brescia|home|2001/02: Brescia Calcio 01/02 Home #10 BAGGIO Jersey | BNWO
    "/itm/900072300289",  # 2026-12-25 rejected eBay US brescia|away|2000/01: Brescia Calcio 00/01 Away #5 PIRLO Jersey | BNWOT 
    "/itm/900072313858",  # 2026-12-25 rejected eBay US brescia|away|2001/02: Brescia Calcio 01/02 Away #10 BAGGIO Jersey | BNWO
    "/itm/801060644807",  # 2026-12-25 rejected eBay US brescia|home|2003/04: BRESCIA Home/Away Jersey 2003/2004 #10 ROBY BAGGIO
    "/itm/157318502407",  # 2026-12-25 rejected eBay US brescia|home|2024/25: Brescia Home Shirt 2024/25 Kappa Serie B Original 
    "/itm/960086192468",  # 2026-12-25 rejected eBay IT jefunited|home: Maglia Home Jef United Chiba 2026-27 Hummel J.Leag
    "/itm/168844831414",  # 2026-12-25 rejected eBay IT kawasakifrontale|home: JERSEY Kawasaki Frontale Mens Home 26-27
    "/itm/801020215120",  # 2026-12-25 rejected eBay IT kawasakifrontale|away: MAGLIA KAWASAKI FRONTALE AWAY UOMO 26-27
    "/itm/960082042983",  # 2026-12-25 rejected eBay IT omiyaardija|home: Maglia Home Red Bull Omiya Ardija 2026-2027 Nuova 
    "/itm/366798483880",  # 2026-12-25 rejected eBay IT cerezoosaka|home: JERSEY Cerezo Osaka Home Mens 26-27
    "/itm/801020213408",  # 2026-12-25 rejected eBay IT cerezoosaka|away: MAGLIA Cerezo Osaka Away Uomo 26-27
    "/itm/960046912092",  # 2026-12-25 rejected eBay IT shimizuspulse|home: Shimizu S-Pulse 2026-2027 Home Jersey Puma J-Leagu
    "/itm/900033991458",  # 2026-12-25 rejected eBay IT clubtijuana|home: Maglia calcio LIGA MX Club Tijuana personalizzata 
    "/itm/366777298066",  # 2026-12-25 rejected eBay IT doradossinaloa|away: Keuka Dorados de Sinaloa 2026 Away Jersey White Bl
    "/itm/366775446538",  # 2026-12-25 rejected eBay IT doradossinaloa|third|2022: Charly Dorados de Sinaloa 2022 Third Jersey Cream 
    "/itm/389411686216",  # 2026-12-25 rejected eBay IT tampicomadero|home|2020/21: Maglia calcio uomo Charly Tampico Madero Home 20/2
    "/itm/366805616107",  # 2026-12-25 rejected eBay IT tampicomadero|home|2023: Keuka Tampico Madero Jaibas Bravas 2023 Home Jerse
    "/itm/366855291829",  # 2026-12-25 rejected eBay IT tampicomadero|away|2023: Maglia calcio away Keuka Tampico Madero 2023 bianc
    "/itm/800958570303",  # 2026-12-25 rejected eBay IT kawasakifrontale|home|2023: Kit Maglia Maglia Home Ufficiale Kawasaki Frontale
    "/itm/147736450649",  # 2026-12-25 rejected eBay IT clubtijuana|away|2019/20: CHARLY CLUB TIJUANA XOLOS 2019-2020 AWAY JERSEY
    "/itm/389021909499",  # 2026-12-25 rejected eBay IT leonesnegros|home|2019/20: Maglia calcio LEONES NEGROS UDG Umbro Home 2019-20
    "/itm/940127408939",  # 2026-12-25 rejected eBay IT forwardmadison|home|2024: Maglia calcio Forward Madison FC Hummel 2024 Home 
    "/itm/168914471212",  # 2026-12-25 rejected eBay FR reading|home|2003/04: Maillot de foot domicile Reading 2003/2004 taille 
    "/itm/940176969881",  # 2026-12-25 rejected eBay FR reading|third|2024/25: 10864 Macron Reading FC Maillot Course Third 24/25
    "/itm/407446820139",  # 2026-12-25 rejected eBay FR adodenhaag|home|2017/18: MN172 ERREA ADO DEN HAAG 1' MAILLOT DE MATCH DOMIC
    "/itm/940176970845",  # 2026-12-25 rejected eBay FR adodenhaag|away|2017/18: MN184 Erreà ADO Den Haag Maillot Extérieur 2017/20
    "/itm/407434478182",  # 2026-12-25 rejected eBay FR reading|away|2024/25: 10855 MACRON READING FC Maillot De Match Extérieur
    "/itm/168914459271",  # 2026-12-25 rejected eBay FR swansea|away|2015/16: MAILLOT DE FOOTBALL EXTÉRIEUR SWANSEA CITY 2015 20
    "/itm/168914484278",  # 2026-12-25 rejected eBay FR swansea|away|2011/12: Maillot de football extérieur Swansea City 2011/20
    "/itm/168914448698",  # 2026-12-25 rejected eBay FR huddersfield|home|2001/02: MAILLOT DE FOOTBALL DOMICILE HUDDERSFIELD TOWN 200
    "/itm/366856160451",  # 2026-12-25 rejected eBay FR mkdons|home|2017/18: MN187 ERREA MK DONS Première Maillot Homme Match D
    "/itm/960287515714",  # 2026-12-25 rejected eBay FR hibernian|away|2003/04: Maillot De Foot Extérieur Hibernian 2003-2004 Purp
    "/itm/307345196650",  # 2026-12-25 rejected eBay DE nurnberg|goalkeeper: Adidas 1. FC Nürnberg Torwart Trikot 25/26 M / NEU
    "/itm/900158824975",  # 2026-12-25 rejected eBay DE watford|home: Brand New With Tags 25/26 Watford FC Adults Home S
    "/itm/117570729629",  # 2026-12-25 rejected eBay DE schalke04|home: Adidas FC Schalke 04 Heim-Trikot Kinder (Größe 140
    "/itm/168654832725",  # 2026-12-25 rejected eBay DE hannover96|third|2018/19: Hannover 96 Jako Ausweich Trikot 2018/19 "Heinz vo
    "/itm/168654832728",  # 2026-12-25 rejected eBay DE vflbochum|home|2010/11: VfL Bochum Original Langarm Heim Trikot 2010/11 "o
    "/itm/158245384980",  # 2026-12-25 rejected eBay DE vflbochum|third|2015/16: VfL Bochum Nike Ausweich Trikot 2015/16 "BOOSTER" 
    "/itm/158245385569",  # 2026-12-25 rejected eBay DE nurnberg|home|2011/12: 1.FC Nürnberg Adidas Heim Trikot 2011/12 "AREVA" +
    "/itm/168654832335",  # 2026-12-25 rejected eBay DE nurnberg|away|2010/11: 1.FC Nürnberg Adidas Auswärts Trikot 2010/11 "AREV
    "/itm/168617668885",  # 2026-12-25 rejected eBay DE schalke04|home|2017/18: FC Schalke 04 Adidas Heim Trikot 2017/18 "GAZPROM"
    "/itm/168617668975",  # 2026-12-25 rejected eBay DE schalke04|home|2015/16: FC Schalke 04 Adidas Heim Trikot 2015/16 "GAZPROM"
    "/itm/158245395670",  # 2026-12-25 rejected eBay DE schalke04|away|2007/08: FC Schalke 04 Adidas Auswärts Trikot 2007/08 "GAZP
    "/itm/158194055914",  # 2026-12-25 rejected eBay DE schalke04|away|2015/16: FC Schalke 04 Adidas Auswärts Trikot 2015/16 "GAZP
    "/itm/168904315975",  # 2026-12-25 rejected eBay DE leicester|home|2021/22: LEICESTER CITY 2021/22 Home Shirt BNWT #3 FOFANA L
    "/itm/327333160206",  # 2026-12-25 rejected eBay DE watford|home|2005/06: Watford Home 2005/06 Play Off Final Football Shirt
    "/itm/900172802582",  # 2026-12-25 rejected eBay DE southampton|home|1992: 🎄RARE NEW Southampton DEADSTOCK 1992 League Cup Fi
    "/itm/406861929664",  # 2026-12-25 rejected eBay DE southampton|home|2003/04: Southampton FC 2003/2004 Home UEFA Cup Shirt Playe
    "/itm/128144834998",  # 2026-12-25 rejected eBay DE norwich|home|2023/24: Norwich City 2023/24 Home Shirt ROWE 27 Joma Fußba
    "/itm/206393179246",  # 2026-12-25 rejected eBay DE norwich|home|2024: Joma Norwich City 2024 Home Jersey Men's Football 
    "/itm/407440690877",  # 2026-12-25 rejected eBay DE norwich|away|2017/18: MN178 ERREA NORWICH CITY FC 2017/18 Auswärts Triko
    "/itm/287474134136",  # 2026-12-25 rejected eBay DE schalke04|home|2020/21: FC Schalke 04 Trikot 2020/2021 Heim Suat Serdar Um
    "/itm/158194029959",  # 2026-12-25 rejected eBay DE schalke04|home|2016/17: FC Schalke 04 Adidas Heim Trikot 2016/17 "GAZPROM"
    "/itm/158245391116",  # 2026-12-25 rejected eBay DE schalke04|home|2012/13: FC Schalke 04 Adidas Heim Trikot 2012/13 "GAZPROM"
    "/itm/158245383377",  # 2026-12-25 rejected eBay DE schalke04|away|2018/19: FC Schalke 04 umbro Auswärts Trikot 2018/19 "GAZPR
    "/itm/296459714091",  # 2026-12-25 rejected eBay DE schalke04|away|2019/20: Fc Schalke Trikot Größe 40 Auswärts 2019/2020
    "/itm/158194055938",  # 2026-12-25 rejected eBay DE schalke04|third|2018/19: FC Schalke 04 umbro Ausweich Trikot 2018/19 "GAZPR
    "/itm/168617657007",  # 2026-12-25 rejected eBay DE schalke04|third|2022/23: FC Schalke 04 Adidas Ausweich Trikot 2022/23 "Mein
    "/itm/168617663453",  # 2026-12-25 rejected eBay DE schalke04|third|2013/14: FC Schalke 04 Adidas Ausweich Trikot 2013/14 "Gazp
    "/itm/860249121245",  # 2026-12-25 rejected eBay DE leicester|away|2024/25: Adidas Leicester City Away Shirt 24/25 XXL Schwarz
    "/itm/206743430359",  # 2026-12-25 rejected eBay DE watford|home|1986/87: Watford FC Heim Fußball Trikot 1986-87 Retro Le Co
    "/itm/186668530541",  # 2026-12-25 rejected eBay DE watford|home|2023/24: Watford Fußballtrikot Größe 13-14 Jahre Fußball Tr
    "/itm/188879418741",  # 2026-12-25 rejected eBay DE watford|home|2019/20: Watford Football Shirt Home 2019/20 Mens Size XL *
    "/itm/840159479085",  # 2026-12-25 rejected eBay DE watford|away|2023/24: Watford FC Fußball Trikot Away weiß Gr:M ohne Spon
    "/itm/377717048166",  # 2026-12-25 rejected eBay DE southampton|home|2019/20: Southampton FC 2019/20 Heim Fußball Trikot Under A
    "/itm/147339045850",  # 2026-12-25 rejected eBay DE southampton|home|2021/22: Southampton 21/22 Home Jersey medium mens long sle
    "/itm/267658060596",  # 2026-12-25 rejected eBay DE southampton|home|2016/17: Under Armour Medium Mens 2016/17 Southampton Home 
    "/itm/168924451988",  # 2026-12-25 rejected eBay DE southampton|away|2017/18: SOUTHAMPTON 2017/18 Away Shirt #17 VIRGIL Medium A
    "/itm/940157900754",  # 2026-12-25 rejected eBay DE norwich|away|2018/19: B218 ERREA NORWICH CITY FC Auswärts Trikot 2018/20
    "/itm/327319548244",  # 2026-12-25 rejected eBay GB mancity|goalkeeper: Manchester City Football Shirt Goalkeeper 2025-26 
    "/itm/327503733761",  # 2026-12-25 rejected eBay GB nottinghamforest|home: Nottingham Forest Home 2026/27 Long Sleeve Footbal
    "/itm/327503734742",  # 2026-12-25 rejected eBay GB nottinghamforest|away: Nottingham Forest Away 2026/27 Long Sleeve Footbal
    "/itm/940183096751",  # 2026-12-25 rejected eBay ES palermo|away: sin patrocinador
    "/itm/366882769379",  # 2026-12-25 rejected eBay GB cheltenhamtown-retro-202223-home: misma foto que el anuncio eBay FR
    "/itm/137907126313",  # 2026-12-27 rejected eBay IT aekathens|home JERSEY Aboubakary Koïta  AEK Athens Home Mens 26-27
    "/itm/327339475136",  # 2026-12-27 rejected eBay IT pumasunam|home Pumas UNAM 2026/27 Home Jersey 
    "/itm/327351226266",  # 2026-12-27 rejected eBay IT pumasunam|away Pumas UNAM 26/27 Away White Long Sleeve Jersey 
    "/itm/389699815130",  # 2026-12-27 rejected eBay IT pumasunam|third NIKE PUMAS UNAM 2025/26 TOTAL 90 STADIUM THIRD JERSEY MEN’S SIZE XL
    "/itm/286841758696",  # 2026-12-27 rejected eBay IT pumasunam|home|1964/65 Maglia calcio Pumas UNAM 1964-65 home football shirt top rara! Large X
    "/itm/880219211379",  # 2026-12-27 rejected eBay IT pumasunam|away|2023/24 Nike Pumas UNAM 2023 - 24 Away Jersey -Obsidian/Truly Gold
    "/itm/178106212135",  # 2026-12-27 rejected eBay IT pumasunam|third|2024/25 Nike Pumas UNAM 24/25 Third Chino Huerta Stadium Futbol Soccer Jersey 
    "/itm/317133598920",  # 2026-12-27 rejected eBay IT venezia|home|2023/24 Venezia FC Home Jersey 2023-2024 – Classic Retro Football Shirt - Size
    "/itm/358826230218",  # 2026-12-27 rejected eBay IT venezia|home|1992/93 Maglia Venezia FC 1992-93 Calcio Home Uomo Retro, per Uomo, Regalo Tif
    "/itm/168673140281",  # 2026-12-27 rejected eBay IT sanjoseearthquakes|away|2010/11 Adidas San Jose Earthquakes Auswärtstrikot Trikot Shirt Jersey 2010 20
    "/itm/177596265229",  # 2026-12-27 rejected eBay ES fcbasel|home Camiseta Macron FC Basel 2025-26 auténtica local - roja/azul real/dora
    "/itm/389260193124",  # 2026-12-27 rejected eBay ES fcbasel|away Camiseta Macron FC Basel 2025-26 auténtica visitante - púrpura/negro
    "/itm/860148010266",  # 2026-12-27 rejected eBay ES cuba|home|2019 Camiseta de fútbol local de la Selección Nacional de Cuba Joma 2019 Co
    "/itm/860148025991",  # 2026-12-27 rejected eBay ES cuba|away|2019 Camiseta de fútbol visitante de la selección de Cuba PARADELA #23 Joma
    "/itm/157221762266",  # 2026-12-27 rejected eBay ES gambia|away|2019/20 Men's Away Football Shirt Blue 2019-2020 Gambia Soccer Sport Jersey To
    "/itm/405051775701",  # 2026-12-27 rejected eBay ES malta|home|2024/26 44483 ERREA MALTA 2024-26 CAMISETA CARRERA HOME CAMISETA MANGA CORTA J
    "/itm/137719385420",  # 2026-12-27 rejected eBay ES brescia|home|1995/96 Maglia Brescia 95/96 Home Lele Adani talla L
    "/itm/157165083772",  # 2026-12-27 rejected eBay ES brescia|home|2001 Camisa Brescia 2001–02 Garman Reedición Home LS Talla 10 Manga Larga R
    "/itm/407314921989",  # 2026-12-27 rejected eBay ES brescia|home|1911 Camiseta Home Brescia 1911 Baggio 10
    "/itm/318820134354",  # 2026-12-27 rejected eBay ES brescia|away|2003/04 Maglia Baggio Brescia 2003-2004 Away Taglia L
    "/itm/227581947815",  # 2026-12-27 rejected eBay bahia|third JERSEY Bahia Mens Third 26
    "/itm/298702819993",  # 2026-12-27 rejected eBay bahia|goalkeeper 2026 Bahia Goalkeeper Jersey Red
    "/itm/820327221962",  # 2026-12-27 rejected eBay nashvillesc|third Adidas Nashville SC Eddi Tagseth #20 Authentic Third Jersey 2025/26 Me
    "/itm/267823316140",  # 2026-12-27 rejected eBay auxerre|home JERSEY Auxerre Home Mens 26-27
    "/itm/287672133563",  # 2026-12-27 rejected eBay auxerre|away JERSEY Auxerre Mens Away 26-27
    "/itm/287734279523",  # 2026-12-27 rejected eBay auxerre|third JERSEY Auxerre Third Mens 26-27
    "/itm/287667926345",  # 2026-12-27 rejected eBay cagliari|third JERSEY Cagliari Mens Third 26-27
    "/itm/307284534615",  # 2026-12-27 rejected eBay cremonese|away Cremonese 2025-26 Away Jersey - Vardy 10, Men's L, NEW w/tags
    "/itm/287734279569",  # 2026-12-27 rejected eBay hellasverona|away JERSEY Hellas Verona Away Mens 26-27
    "/itm/377598072755",  # 2026-12-27 rejected eBay lecce|home JERSEY Lecce Home Mens 26-27
    "/itm/198789280629",  # 2026-12-27 rejected eBay bahia|home|1998/99 JERSEY Bahia Home Retro Mens 98-99
    "/itm/357583098321",  # 2026-12-27 rejected eBay munich1860|home|1995/96 Vintage Nike MUNCHEN 1860 MUNICH 1995/1996/1997 HOME FOOTBALL JERSEY M
    "/itm/168614213127",  # 2026-12-27 rejected eBay stokecity|away|2015/16 STOKE CITY 2015 2016 AWAY FOOTBALL SHIRT NEW BALANCE SIZE S ADULT LONG
    "/itm/206211035981",  # 2026-12-27 rejected eBay minnesotaunited|home|2017/18 2017-18 Minnesota United Adidas Home Shirt - 8/10 - (S)
    "/itm/128263495627",  # 2026-12-27 rejected eBay minnesotaunited|away|2020/21 adidas Minnesota United Away Drift White 2020/21 Soccer Jersey
    "/itm/198836506213",  # 2026-12-27 rejected eBay burnley|away|2023/24 Burnley Football Club Umbro Lyle Foster #12 Jersey Away 23/24 Mens Med
    "/itm/407427647908",  # 2026-12-27 rejected eBay auxerre|home|1994/95 AJ Auxerre 1994 1995 Home Football Shirt Vintage Soccer Jersey Maillot
    "/itm/800458252787",  # 2026-12-27 rejected eBay cagliari|home|1992/93 92-93 Cagliari Calcio Home Jersey Retro Soccer Mens
    "/itm/267833719251",  # 2026-12-27 rejected eBay cagliari|home|1969/70 JERSEY Cagliari Mens White Home 69-70
    "/itm/137420944280",  # 2026-12-27 rejected eBay hellasverona|third|2015/16 Nike 2015/16 Hellas Verona Luca Toni Third Jersey, Shirt, Size Large
    "/itm/198548657103",  # 2026-12-27 rejected eBay lecce|home|1995/96 JERSEY Lecce Retro 95-96 Home Mens
    "/itm/920279650669",  # 2026-12-27 rejected eBay parmacalcio|home|1999/00 Parma A.C. 1999-2000 Home Soccer Jersey Parmalat Long Sleeve Mens New 
    "/itm/168791591098",  # 2026-12-27 rejected eBay parmacalcio|home|2003 Champion 02/2003 Parma FC Home Jersey Men’s Size 2XL (2XL EU XL US)
    "/itm/298522887073",  # 2026-12-27 rejected eBay parmacalcio|away|2021/22 PARMA ERREA 2021/2022 AWAY FOOTBALL JERSEY #1 BUFFON NEW WITH TAG SIZE
    "/itm/366903569385",  # 2026-12-27 rejected eBay FR alhilal|home Al Hilal SFC - Maillot domicile motif/style Puma 25/26 - Enfant (GT364
    "/itm/147638371666",  # 2026-12-27 rejected eBay FR alhilal|home|2023/24 Maillot Al Hilal 2023-24 Domicile Neymar Jr 10 Puma Taille M Neuf Étiq
    "/itm/366882768234",  # 2026-12-27 rejected eBay FR alhilal|home|2022/23 4800/935 ERREA AL HILAL UNITED Maillot Homme Domicile Édition 2022/23
    "/itm/940141413449",  # 2026-12-27 rejected eBay FR alhilal|away|2024/25 4900/165 Erreà Al Hilal Maillot De Match Extérieur Homme 2024-25
    "/itm/366869319923",  # 2026-12-27 rejected eBay FR alhilal|away|2022/23 4800/936 ERREA AL HILAL UNITED Maillot Homme Match Extérieur T-Shirt 2
    "/itm/227312684120",  # 2026-12-27 rejected eBay DE adodenhaag|home|2010/11 ADO Den Haag 2010/2011 SONDER Trikot BEWEGEN TEGEN KANKER Heim LS Humm
    "/itm/407414128947",  # 2026-12-27 rejected eBay DE adodenhaag|home|2020/21 7119 ERREA ADO DEN HAAG Heimtrikot 2020/2021 EREDIVISIE T-Shirt
    "/itm/407434476734",  # 2026-12-27 rejected eBay DE adodenhaag|away|2020/21 7120 ERREA ADO Den Haag Auswärtstrikot 2020/2021 Eredivisie Trikot Shi
    "/itm/407434476632",  # 2026-12-27 rejected eBay DE palermo|home|2012/13 7177 JOMA PALERMO Heimtrikot 2012/13 20 VAZQUEZ Kurzarm T-Shirt
    "/itm/407270861578",  # 2026-12-27 rejected eBay DE bari|home|2024/25 7643 ERREA SSC BARI SET TRIKOT+HOSE HOME JUNGE 24/25.
    "/itm/407437292865",  # 2026-12-27 rejected eBay DE bari|away|2024/25 ERREA SSC BARI Herren Trikot Auswärts Spiel 2024-25 Größe M 4900/169
    "/itm/388978046805",  # 2026-12-27 rejected eBay DE dinamozagreb|home|2024/25 Dinamo Zagreb Castore Heimtrikot 2024-25 Neu Herrengrößen Trikot mit E
    "/itm/377714562166",  # 2026-12-27 rejected eBay DE spartaprague|home|1996/97 AC Sparta Praha 1996/1997 Heimtrikot Retro Home Erwachsene rot Shirt
    "/itm/366867604386",  # 2026-12-27 rejected eBay DE numancia|home|2020/21 ERREA C.D. NUMANCIA DE SORIA Heim Trikot 2020/2021 T-Shirt 7124
    "/itm/366857748706",  # 2026-12-27 rejected eBay DE numancia|away|2016/17 ERREA B215 C.D. NUMANCIA 1945 Auswärts Trikot 2016/2017 Zweite Liga Sp
    "/itm/366869316515",  # 2026-12-27 rejected eBay DE numancia|away|2018 Erreà 171/74 Trikot Auswärts Heimspiel Herren NUMANCIA 2018 Club Depor
    "/itm/940186084393",  # 2026-12-27 rejected eBay DE numancia|away|2017/18 MN190 Erreà Club Deportivo Numancia de Soria Auswärts Trikot 2017/18
    "/itm/940165072972",  # 2026-12-27 rejected eBay DE alhilal|home|2022/23 4800/935 Erreà AL HILAL UNITED Herren Spiel Heim Trikot 2022/23 Größe 
    "/itm/377612940105",  # 2026-12-27 rejected eBay DE kaizerchiefs|home|1992/93 Kaizer Chiefs Retro Jersey 1992/93 Home Yellow Shirt
    "/itm/336889371768",  # 2026-12-27 rejected eBay DE kaizerchiefs|home|2017/18 Kaizer Chiefs 2017/18 Home Jersey Unreleased Prototype Authentic Puma 
    "/itm/366777638649",  # 2026-12-28 rejected eBay IT munich1860|home Joma TSV 1860 Munich 2026-27 Home Jersey Light Blue die Bayerische New
    "/itm/366777663588",  # 2026-12-28 rejected eBay IT munich1860|away Joma TSV 1860 Munich 2025-26 Away Jersey Navy Light Blue die Bayerisch
    "/itm/358355889413",  # 2026-12-28 rejected eBay IT parmacalcio|third|1995/97 Brand new! Men's Medium 1995-1997 Parma Calcio 1913 Reissue Third jers
    "/itm/137867924571",  # 2026-12-28 rejected eBay ES aekathens|home JERSEY AEK Athens Home Hombre 26-27
    "/itm/137867924562",  # 2026-12-28 rejected eBay ES aekathens|away JERSEY AEK Athens visitante para hombre 26-27
    "/itm/137867924537",  # 2026-12-28 rejected eBay ES aekathens|third JERSEY AEK Athens Third Hombre 26-27
    "/itm/407087090586",  # 2026-12-28 rejected eBay ES pumasunam|home Camiseta deportiva Pumas UNAM Home 2026
    "/itm/366838571117",  # 2026-12-28 rejected eBay ES pumasunam|away Camiseta deportiva de visitante Puma Pumas UNAM 2026-27 para hombre S-
    "/itm/840202278928",  # 2026-12-28 rejected eBay ES pumasunam|goalkeeper JERSEY Pumas UNAM Portero Naranja Hombre 2026
    "/itm/128190665147",  # 2026-12-28 rejected eBay ES curacao|away World Cup 2026 Curaçao National Team Cream/Blue Soccer Away Jersey
    "/itm/920253005118",  # 2026-12-28 rejected eBay ES venezia|third|2023/24 Camiseta de fútbol Venezia FC tercera edición limitada 2023/2024 gondo
    "/itm/860257733626",  # 2026-12-28 rejected eBay schalke04|home FC SCHALKE 04 Home Jersey 2026/2027 Jersey 26/27 Home Jersey 1. Bundes
    "/itm/920294081406",  # 2026-12-28 rejected eBay schalke04|away FC SCHALKE 04 Away Jersey 2026/2027 Jersey 26/27 Away Jersey S-XXXL
    "/itm/198423033591",  # 2026-12-28 rejected eBay bolivia|away Bolivia 2026 Away Jersey
    "/itm/800017218473",  # 2026-12-28 rejected eBay canada|third JERSEY Canada National Soccer Mens Third 2026
    "/itm/287443048445",  # 2026-12-28 rejected eBay canada|training RARE 2026 Nike Canada Soccer Football Training Olive Green Jersey
    "/itm/366353416359",  # 2026-12-28 rejected eBay honduras|home Honduras Soccer Jersey Home 2026 unisex Blue and White with tradicion
    "/itm/168861760991",  # 2026-12-28 rejected eBay elsalvador|home JERSEY El Salvador Home Mens 27
    "/itm/168861760978",  # 2026-12-28 rejected eBay elsalvador|away JERSEY El Salvador Away Mens 27
    "/itm/287727726802",  # 2026-12-28 rejected eBay elsalvador|training JERSEY El Salvador Training Blue Mens 27
    "/itm/377652743802",  # 2026-12-28 rejected eBay guatemala|home Umbro Men's 25/26 Guatemala National Team Home Long Sleeve Soccer Jers
    "/itm/167533372451",  # 2026-12-28 rejected eBay guatemala|third JERSEY Guatemala Soccer Third Men 2025-26
    "/itm/178130305742",  # 2026-12-28 rejected eBay guatemala|training JERSEY Guatemala Soccer Training Camouflage Men 2026
    "/itm/137848318864",  # 2026-12-28 rejected eBay chequia|home JERSEY Czech Republic Home Mens 26-27
    "/itm/137848318866",  # 2026-12-28 rejected eBay chequia|away JERSEY Czech Republic Away Mens 26-27
    "/itm/800017190890",  # 2026-12-28 rejected eBay finlandia|home JERSEY Finland national team Mens Home Soccer 2026
    "/itm/205582559323",  # 2026-12-28 rejected eBay finlandia|away JERSEY Finland national team Mens Away Soccer 2025-26
    "/itm/198389700861",  # 2026-12-28 rejected eBay bosnia|away Bosnia and Herzegovina 2026 Away Jersey
    "/itm/178130333919",  # 2026-12-28 rejected eBay iraq|home Iraq Home Mens Soccer Jersey 26
    "/itm/137367116348",  # 2026-12-28 rejected eBay iraq|away Iraq Away Mens Soccer Jersey 26-27
    "/itm/287299476900",  # 2026-12-28 rejected eBay canada|away Youth Team Canada Soccer 2026 Away White Stadium Replica Jersey - Mult
    "/itm/306801391441",  # 2026-12-28 rejected eBay guatemala|home Umbro Guatemala 2025/26 Home Jersey Kids White
    "/itm/800037103457",  # 2026-12-28 rejected eBay guatemala|away Umbro 2026 Guatemala Kids Away Soccer Jersey Set
    "/itm/276642530947",  # 2026-12-28 rejected eBay albania|away NEW ALBANIA KIDS CHILDREN JERSEY T-SHIRT-WHITE NATIONAL JERSEY-ALBANIA
    "/itm/198396225533",  # 2026-12-28 rejected eBay iraq|away Kids 2026 World Cup Iraq Away Jersey
    "/itm/920197628728",  # 2026-12-28 rejected eBay schalke04|home|2004/05 SCHALKE 04 ADIDAS 2004/2005 FOOTBALL HOME JERSEY #10 LINCOLN SIZE “M”
    "/itm/168656225173",  # 2026-12-28 rejected eBay schalke04|third|2021/22 Jersey FC Schalke 04 Umbro red 2021/2022 new S04 3rd third original si
    "/itm/227581947792",  # 2026-12-28 rejected eBay schalke04|third|1998/99 JERSEY Schalke 04 Mens Third 98-99
    "/itm/318768329972",  # 2026-12-28 rejected eBay schalke04|third|2015/16 Adidas 2015-16 FC Schalke 04 Goretzka #8 Third Jersey Player Issue!! S
    "/itm/206646493089",  # 2026-12-28 rejected eBay schalke04|third|2018 Umbro FC Schalke 04 2018 19 Third Kit Soccer Jersey Mens M Green Bunde
    "/itm/196354156132",  # 2026-12-28 rejected eBay paraguay|home|2024/25 Paraguay national team Home 2024-25 Jersey
    "/itm/860236273559",  # 2026-12-28 rejected eBay paraguay|home|2024 Puma Cerro Porteno 2024 Home Football Soccer Jersey Paraguay Ueno Tigo
    "/itm/307272166677",  # 2026-12-28 rejected eBay paraguay|away|2006/07 Valdez – Paraguay 2006 - 2007 Official Away Jersey Shirt Kit – US M –
    "/itm/285263364898",  # 2026-12-28 rejected eBay canada|home|2023 JERSEY Canada Soccer Home 2023
    "/itm/186333452349",  # 2026-12-28 rejected eBay canada|home|2018/19 NEW VAPORKNIT Nike Canada Home Soccer Football Jersey 2018 2019 S
    "/itm/156370933438",  # 2026-12-28 rejected eBay elsalvador|home|2021/22 2021/22 El Salvador Home Jersey Umbro Long Sleeve Soccer La Selecta NE
    "/itm/377635301730",  # 2026-12-28 rejected eBay elsalvador|home|2023/24 Umbro El Salvador 2023-24 Home Long Sleeve Soccer Jersey White Men's S
    "/itm/267622333619",  # 2026-12-28 rejected eBay elsalvador|away|2023/24 NWT Official Umbro El Salvador 23/24 Away Long Sleeve Goalie Jersey Me
    "/itm/920075267459",  # 2026-12-28 rejected eBay romania|home|1994/96 HAGI Jersey LARGE Romania Home Yellow 1994-96 Retro Vintage Kit Brand
    "/itm/135989155860",  # 2026-12-28 rejected eBay romania|home|2000 jERSEY Men Romania Soccer Home Retro in 2000
    "/itm/307311121386",  # 2026-12-28 rejected eBay eslovenia|home|2024 🇵🇹Nike Portugal FPF Cristiano Ronaldo #7 Euro 2024 Home Jersey Vs Slo
    "/itm/377754240196",  # 2026-12-28 rejected eBay bosnia|home|2014 Bosnia Herzegovina 2014 World Cup Adidas Adizero Dzeko #11 Home Jersey
    "/itm/296573437194",  # 2026-12-28 rejected eBay albania|away|2024 Albania 2024 Away Match Jersey Macron White Euros NEW M-XL Broja #11
    "/itm/296379466281",  # 2026-12-28 rejected eBay georgia|home|2024/25 Georgia national team Home 2024-25 Jersey
    "/itm/278118612126",  # 2026-12-28 rejected eBay georgia|away|2024/25 GEORGIA TEAM - ORIGINAL AWAY JERSEY - MACRON 2024/2025 - ASK FOR AVAIL
    "/itm/296573449635",  # 2026-12-28 rejected eBay georgia|third|2023/24 Georgia 2023/2024 Third Match NEW M-2XL Red Jersey Kvaratskhelia #7
    "/itm/366889473376",  # 2026-12-28 rejected eBay FR malta|away Erreà 4482 ERREA MALTA 2024-26 Maillot De Match Extérieur Manches Cour
    "/itm/960129018428",  # 2026-12-28 rejected eBay FR botswana|home|2020/21 Umbro Botswana 2020-2021 Maillot Football Domicile Bleu (Neuf) M Manch
    "/itm/407436069298",  # 2026-12-28 rejected eBay FR luxembourg|home|2018 Macron 6925 Nationale Calcio Luxembourg Maillot Domicile Homme 2018 M
    "/itm/394214627647",  # 2026-12-28 rejected eBay DE yokohamafmarinos|home BRANDNEU: 2022 YOKOHAMA F. MARINOS HOME FUSSBALL TRIKOT ADIDAS KOIKE N
    "/itm/860156383968",  # 2026-12-28 rejected eBay DE yokohamafmarinos|away Adidas Yokohama F. Marinos 26/27 Away Trikot weiß KM2391 Japan Größe
    "/itm/820383535520",  # 2026-12-28 rejected eBay DE kawasakifrontale|goalkeeper Puma Kawasaki Frontale 26/27 Torwart Trikot T-Shirt 789446-13 Japan Gr
    "/itm/820370548790",  # 2026-12-28 rejected eBay DE omiyaardija|home Adidas RB Omiya Ardija 26/27 Heim Trikot Royal Blau KM2392 Japan Größe
    "/itm/398051182717",  # 2026-12-29 rejected eBay uzbekistan|away Uzbekistan 2026 Away MEN Jersey White
    "/itm/820502828213",  # 2026-12-29 rejected eBay jordania|third Nike Jordan PSG 2026 27 Stadium Third Replica Soccer Jersey Mens L - I
    "/itm/298287850195",  # 2026-12-29 rejected eBay indonesia|home JERSEY Indonesia 2026 Home Mens
    "/itm/287734279576",  # 2026-12-29 rejected eBay indonesia|third JERSEY Indonesia Third Mens 26-27
    "/itm/307117881454",  # 2026-12-29 rejected eBay tailandia|home 2025-26 Chonburi Bluewave Thailand Football Soccer Jersey Shirt Home B
    "/itm/307117692934",  # 2026-12-29 rejected eBay tailandia|away 2025-26 Buriram United Thailand Football Soccer Jersey Shirt Away Beig
    "/itm/307117805545",  # 2026-12-29 rejected eBay tailandia|third 2025-26 Thailand National Team Third Football Soccer Jersey Shirt Whit
    "/itm/168513368216",  # 2026-12-29 rejected eBay caboverde|goalkeeper JERSEY Cape Verde Vozinha Yellow goalkeeper jersey 2026
    "/itm/236915911103",  # 2026-12-29 rejected eBay caboverde|prematch Cabo Verde Cape Verde 2026 World Cup Pre-Match Training Jersey Blue Sh
    "/itm/206763274337",  # 2026-12-29 rejected eBay argentina|home Argentina Home Jersey 2026/27 World Cup Soccer Jersey XL Long Sleeve W
    "/itm/840162857081",  # 2026-12-29 rejected eBay argentina|third River Plate 2025/26 Third Jersey - Men’s LARGE - adidas - Argentina - 
    "/itm/920150405866",  # 2026-12-29 rejected eBay argentina|prematch Argentina 2026 Messi Farwell Pre-match Jersey - Men L
    "/itm/377742602620",  # 2026-12-29 rejected eBay brasil|third Vasco da Gama Brazil - 2026 Third Nike Dri-Fit ADV Yellow Jersey Footb
    "/itm/198879719357",  # 2026-12-29 rejected eBay espana|away Spain 2026-27 Away Soccer Jersey 2-Star FIFA World Cup Champions Editi
    "/itm/267874515321",  # 2026-12-29 rejected eBay espana|third REAL MADRID SPAIN 2026 2027 THIRD PINK JERSEY SHIRT FOOTBALL XS #24 DU
    "/itm/407172680497",  # 2026-12-29 rejected eBay francia|home Nike France World Cup 2026 Home Soccer Football Jersey NWT 2XL  Aero-F
    "/itm/227679199876",  # 2026-12-29 rejected eBay francia|away France World Cup Away Jersey 2026/2027 Player Version 1-1 replica Size
    "/itm/336908216784",  # 2026-12-29 rejected eBay alemania|goalkeeper Men’s XL GERMANY 26 HOME GOALKEEPER LONG SLEEVE JERSEY
    "/itm/237142031201",  # 2026-12-29 rejected eBay espana|home Lamine Yamal #19 Spain 2026 World Cup Home Jersey - Youth/Kids Edition
    "/itm/405716152278",  # 2026-12-29 rejected eBay alemania|third 2025 Puma Borussia Dortmund Third Soccer Jersey Emre Can Kids XL UCL G
    "/itm/358879383578",  # 2026-12-29 rejected eBay italia|third Adidas AC MILAN Italy SERIE A Soccer THIRD Shirt Football Jersey YOUTH
    "/itm/900138622847",  # 2026-12-29 rejected eBay inglaterra|away Nike Youth Small England 2026 Aero Fit Match Away Soccer Jersey Red NW
    "/itm/377771865242",  # 2026-12-29 rejected eBay uruguay|home Uruguay Home Soccer Futbol Jersey Youth Size 14 World Cup NWT!
    "/itm/116706014911",  # 2026-12-29 rejected eBay jordania|away|2022/23 Nike Air Jordan Paris Saint G 2022/23 Away Soccer Jersey DJ7682-078 Me
    "/itm/237153297395",  # 2026-12-29 rejected eBay indonesia|away|2021 Reds Naga Emas Asri 2021 Away Soccer Jersey Mens XXL Indonesia Liga 3 
    "/itm/860178131092",  # 2026-12-29 rejected eBay mali|home|2022/23 Djoliba AC MALI Macron 2022-23 Home Football Shirt Jersey Soccer Afric
    "/itm/860148041084",  # 2026-12-29 rejected eBay mali|home|2021/22 USFAS Bamako MALI Joma #9 Home 2021-22 Football Shirt Jersey Soccer Af
    "/itm/960027902242",  # 2026-12-29 rejected eBay argentina|home|2011/13 2011/13 Argentina Home Jersey #10 Messi Large adidas Soccer Copa Ameri
    "/itm/168954108969",  # 2026-12-29 rejected eBay argentina|away|2022 Argentina 2022 World Cup Away Jersey Mens Size LARGE  Slim Adidas 
    "/itm/407461470199",  # 2026-12-29 rejected eBay brasil|home|2004 Ronaldinho Brazil Home Jersey 2004
    "/itm/358906806803",  # 2026-12-29 rejected eBay brasil|home|2002 2002 Retro Brazil Soccer Jersey Home Size Medium
    "/itm/206794703171",  # 2026-12-29 rejected eBay brasil|home|2011/12 Authentic Brazil 2011/12 Home Long Sleeve Player Jersey Nike Men's 2XL
    "/itm/377709763639",  # 2026-12-29 rejected eBay brasil|away|2006 Nike Brazil 2006 Away Soccer Jersey - Nike Men's XL NEW!
    "/itm/900102003658",  # 2026-12-29 rejected eBay brasil|away|2002 Brazil 2002 Away Retro Ronaldinho #11 Soccer Jersey Size Large
    "/itm/128184214481",  # 2026-12-29 rejected eBay brasil|away|1994 Romario #11 Brazil 1994 Size Extra Large Soccer Away Blue jersey
    "/itm/377721629526",  # 2026-12-29 rejected eBay brasil|third|2020 Portuguesa Desportos Brazil - Icone 2020 Third Centenary Jersey Footba
    "/itm/840191780325",  # 2026-12-29 rejected eBay espana|home|2014 NWT Adidas Spain 2014 World Cup Home Jersey Long Sleeve Mens 2XL M6043
    "/itm/960259289547",  # 2026-12-29 rejected eBay espana|home|2024/25 Adidas 2024 - 2025 Spain Home Jersey Cucurella #24 Euros
    "/itm/960216643866",  # 2026-12-29 rejected eBay espana|away|2006 Torres #9 Spain 2006 Medium Jersey Soccer Retro Away M White Fernando
    "/itm/960328304791",  # 2026-12-29 rejected eBay espana|away|2010 Xavi #8 Spain 2010 Large Final Jersey Soccer Football Retro Away L
    "/itm/154912375862",  # 2026-12-29 rejected eBay espana|third|2020 Joma Official Real Espana Third Home Jersey 2020 (Authentic)
    "/itm/900176820358",  # 2026-12-29 rejected eBay francia|home|1998 France 1998 Home Zidane #10 Retro World Cup Soccer Jersey Men's Size L
    "/itm/960316478342",  # 2026-12-29 rejected eBay francia|home|2010 2010 France Home Jersey #12 Thierry Henry 2XL adidas Soccer World Cup 
    "/itm/840215228887",  # 2026-12-29 rejected eBay francia|home|2004 NWT 2004 Adidas France Home Soccer Jersey Zinedine Zidane Men sz L
    "/itm/327475502553",  # 2026-12-29 rejected eBay francia|home|2016 Nike - 2016 France Home Jersey (Authentic/Aeroswift) - size M
    "/itm/336956744180",  # 2026-12-29 rejected eBay francia|away|2006 France 2006 Zinedine Zidane #10 Away Soccer Jersey World Cup 2006 (Med
    "/itm/960361607649",  # 2026-12-29 rejected eBay alemania|home|2014 Ozil #8 XL Germany 2014 Final Home Jersey Soccer Football White X Larg
    "/itm/960246328747",  # 2026-12-29 rejected eBay alemania|home|2004/05 2004/05 Germany Home Jersey #13 Ballack Large adidas Soccer Euro Deuts
    "/itm/267883421775",  # 2026-12-29 rejected eBay alemania|away|2014 Official 2026 Adidas reissue of Germany's iconic 2014 World Cup away s
    "/itm/960295631023",  # 2026-12-29 rejected eBay alemania|away|2010 Klose #11 XL 2010 Germany Away Jersey Retro Black Soccer Football X La
    "/itm/227671030895",  # 2026-12-29 rejected eBay alemania|away|2023 Germany Deutschland Kimmich 2023 Away Jersey Adidas Green Gold Soccer
    "/itm/960328311829",  # 2026-12-29 rejected eBay italia|home|2012 Balotelli #9 2012 Italy Home Jersey Medium Soccer Football Retro M
    "/itm/960111510194",  # 2026-12-29 rejected eBay italia|home|2008 2008 Italy Home Jersey #21 Pirlo Medium Puma Soccer Euro Legend Kit
    "/itm/860177795794",  # 2026-12-29 rejected eBay italia|home|2004/06 PUMA Italy 2004/06 Home Retro Soccer Jersey Francesco Totti #10 size 2
    "/itm/168948551227",  # 2026-12-29 rejected eBay italia|away|1994 Italy 1994 World Cup retro Away Jersey, R. Baggio #10 Size L
    "/itm/388758234321",  # 2026-12-29 rejected eBay italia|away|2015/16 Puma Italy Men's Away Long Sleeve Jersey 15/16 - White/Blue
    "/itm/960354036341",  # 2026-12-29 rejected eBay italia|away|2013/14 Balotelli #45 Small Fit 2013/2014 Away Retro Jersey Italy Soccer Gold 
    "/itm/820144210141",  # 2026-12-29 rejected eBay italia|away|2005/06 PUMA Italy Away Soccer Jersey 2005-06- Brand New-Mens Large-Collectibl
    "/itm/960354020580",  # 2026-12-29 rejected eBay italia|away|2006/07 Maldini #3 Small Fit 2006/2007 Final Away Retro Jersey Italy Soccer S 
    "/itm/800913062181",  # 2026-12-29 rejected eBay italia|away|2010/11 PUMA Italy 2010/11 Men's Away Stadium Long Sleeve Jersey Size Medium W
    "/itm/960176295251",  # 2026-12-29 rejected eBay italia|third|2006/07 Pirlo #21 XL 2006/2007 Third Black Retro Jersey Italy Soccer X Large
    "/itm/960216837731",  # 2026-12-29 rejected eBay italia|third|1998/99 Totti #10 Large 1998/1999 Italy Third Jersey Soccer Football Retro L B
    "/itm/158295487773",  # 2026-12-29 rejected eBay italia|third|2007/08 Kaka #22 Large 2007/2008 Black Third Retro Jersey Italy Soccer L
    "/itm/117540205867",  # 2026-12-29 rejected eBay inglaterra|home|2002 England 2002 WC Home Long Sleeve Jersey Umbro BECKHAM #7 Men’s M
    "/itm/960274048688",  # 2026-12-29 rejected eBay inglaterra|home|2004 Rooney #9 Medium 2004 England Soccer Jersey Football Retro Home M
    "/itm/960356974213",  # 2026-12-29 rejected eBay inglaterra|home|2011/12 Torres #9 Large 2011/2012 Home Retro Jersey England Soccer L Blue
    "/itm/960338469742",  # 2026-12-29 rejected eBay inglaterra|home|1998/99 Beckham #7 1998/1999 Medium Home Retro Jersey England Soccer M Red
    "/itm/336919994694",  # 2026-12-29 rejected eBay inglaterra|away|1997/98 ENGLAND 1997/1998 AWAY SOCCER JERSEY FOOTBALL SHIRT UMBRO SIZE LARGE R
    "/itm/960353968636",  # 2026-12-29 rejected eBay inglaterra|away|2011/12 Van Persie #10 Medium 2011/2012 Soccer Jersey Retro Away Blue M Englan
    "/itm/960223511823",  # 2026-12-29 rejected eBay inglaterra|away|1998 Beckham #7 Medium Fit 1998 England Soccer Jersey Red Retro Away
    "/itm/960361627791",  # 2026-12-29 rejected eBay inglaterra|away|2004/05 Drogba #15 Large Fit 2004/2005 Away Retro Jersey England Soccer White 
    "/itm/920098978586",  # 2026-12-29 rejected eBay inglaterra|third|1986 Score Draw England Third Blue 1986 Soccer Jersey Shirt Retro BNWT
    "/itm/147747501381",  # 2026-12-29 rejected eBay portugal|home|2004/05 Portugal 2004/2005 Ronaldo #17 Euro Final Home Retro Jersey 
    "/itm/366899966209",  # 2026-12-29 rejected eBay portugal|home|2016/17 2016/17 Portugal Home Jersey #7 Ronaldo Medium Nike Kit
    "/itm/920270453725",  # 2026-12-29 rejected eBay portugal|home|2008 2008 Nike Portugal Home Soccer Jersey Cristiano Ronaldo XL Eurocup
    "/itm/960354026155",  # 2026-12-29 rejected eBay portugal|home|2018 Ronaldo #7 Medium 2018 Portugal Home Jersey Soccer Retro M Red
    "/itm/800817807687",  # 2026-12-29 rejected eBay portugal|home|2024 Cristiano Ronaldo Portugal UEFA Euro 2024 Home Kit/Jersey #7 Player Ve
    "/itm/960200638728",  # 2026-12-29 rejected eBay portugal|home|2016 Ronaldo #7 Medium Euro 2016 Portugal Home Jersey Soccer Football Retro
    "/itm/960333252196",  # 2026-12-29 rejected eBay portugal|home|2014/15 2014/15 Portugal Home Jersey #7 Ronaldo Large Nike World Cup Soccer CR
    "/itm/357847318218",  # 2026-12-29 rejected eBay portugal|home|2020 Portugal Jersey 2020 Cristiano Ronaldo #7 Home Nations League Edition
    "/itm/158131877595",  # 2026-12-29 rejected eBay portugal|home|2010 2010 Portugal Home Jersey #7 Ronaldo XL Nike Soccer World Cup CR7 Kit
    "/itm/336967654535",  # 2026-12-29 rejected eBay portugal|away|2008/10 Nike Portugal 2008-2010 Away Jersey White Vintage Football Shirt XL 25
    "/itm/960331617562",  # 2026-12-29 rejected eBay portugal|away|2012 Ronaldo #7 Small 2012 Portugal Away Jersey Soccer Longsleeve Retro S W
    "/itm/960361614699",  # 2026-12-29 rejected eBay portugal|away|2010 Ronaldo #7 Medium 2010 Portugal Away Jersey Soccer Football Retro M Wh
    "/itm/117576383184",  # 2026-12-29 rejected eBay portugal|away|2014 Nike Portugal Ronaldo 7 Away white Jersey 2014 size medium
    "/itm/860235971230",  # 2026-12-29 rejected eBay portugal|away|2002 Nike PORTUGAL 2002 Away RETRO soccer jersey CRISTIANO RONALDO #16 size
    "/itm/407401225205",  # 2026-12-29 rejected eBay portugal|away|2006 RONALDO 17  Portugal 2006 World CupRetro Away Jersey size medium,large
    "/itm/237253032248",  # 2026-12-29 rejected eBay portugal|third|2017/18 NEW GD Chaves Third Football Shirt 2017-2018 (XL) Macron Jersey  Portu
    "/itm/117346914830",  # 2026-12-29 rejected eBay uruguay|home|1986 1986 Uruguay Home Jersey Retro Soccer Mens
    "/itm/117346914805",  # 2026-12-29 rejected eBay uruguay|home|1990 1990 Uruguay Home Jersey Retro Soccer Mens
    "/itm/406904247033",  # 2026-12-29 rejected eBay uruguay|third|2022 2022 Umbro Club Nacional Football Third Soccer Jersey Luis Suarez Men 
    "/itm/388120769636",  # 2026-12-29 rejected eBay IT elsalvador|home Maglia calcio Umbro El Salvador Home donna stadio 25/26
    "/itm/840229471532",  # 2026-12-29 rejected eBay IT paraguay|home|2015/16 Paraguay 2015/2016 Home Haedo Valdez #18 Authentic adidas Jersey XL Re
    "/itm/137323240729",  # 2026-12-29 rejected eBay IT elsalvador|home|2021/22 Umbro Authentic 2021/2022 El Salvador Home Long Sleeve La Selecta Jers
    "/itm/396329793587",  # 2026-12-29 rejected eBay IT elsalvador|home|2008 Generic El Salvador Signed Home 2008 Soccer Jersey White/Royal Size L 
    "/itm/396329684013",  # 2026-12-29 rejected eBay IT guatemala|home|2009 Puma Guatemala Signed Home 2009 Soccer Jersey White/Royal Size XL Men’
    "/itm/860143069218",  # 2026-12-29 rejected eBay IT chequia|home|2023/24 Czech Republic Jersey Home football shirt 2023 - 2024 Red Puma Men Siz
    "/itm/257826477755",  # 2026-12-29 rejected eBay IT eslovenia|home|2024 Slovenia National Team Nike 2024 Stadium Home White Match Jersey Men's
    "/itm/174794911728",  # 2026-12-29 rejected eBay IT finlandia|away|2020/21 Trikot Nike Finnland 2020 2021 EM Away I Auswärts EURO Finland Suomi
    "/itm/168531254090",  # 2026-12-29 rejected eBay IT bosnia|home|2020/21 Adidas Bosnia Erzegovina maglia home 2020/2021 shirt jersey # 69 Perko
    "/itm/138014270012",  # 2026-12-29 rejected eBay ES nashvillesc|third NUEVA CAMISETA DE FÚTBOL 2025/26 Adidas Nashville SC Qasem #37 tercera
    "/itm/198891845944",  # 2026-12-29 rejected eBay ES minnesotaunited|home|2024 Minnesota United FC MNUFC Loons Adidas 2024 Home Authentic MLS Soccer 
    "/itm/406763591767",  # 2026-12-29 rejected eBay ES auxerre|third|2023/24 10967 MACRON AUXERRE CAMISETA 3' CARRERA 23/24 TERCERA MANGA CORTA 400
    "/itm/157040247709",  # 2026-12-29 rejected eBay ES cagliari|third|2019/20 Tercera camiseta de fútbol Cagliari 2019/2020 original
    "/itm/147618165302",  # 2026-12-29 rejected eBay ES parmacalcio|home|2023/24 PARMA CALCIO 2023/24 MAGLIA HOME PUMA TAGLIA M PROMOZIONE SERIE A #BER
    "/itm/137962386516",  # 2026-12-29 rejected eBay ES parmacalcio|home|2003/04 Camiseta de fútbol vintage AC Parma 2003 2004 ADRIANO Champion Parmala
    "/itm/237021581239",  # 2026-12-29 rejected eBay ES parmacalcio|home|2024/25 RÉPLICA MUNDIAL CAMISETA PARMA FÚTBOL 1^ Home 2024/25 M. PEREGRINO # 3
    "/itm/276072362214",  # 2026-12-29 rejected eBay ES parmacalcio|home|2016/17 CAMISETA DE FÚTBOL A22 ERREA PARTIDO DE CASA PARMA LIGA PRO 16/17 CALA
    "/itm/277043137626",  # 2026-12-29 rejected eBay ES parmacalcio|home|2020/21 A134 ERREA AC PARMA 1A CAMISETA DE CARRERAS CAMISETA HOME 2020/2021 CA
    "/itm/233628636719",  # 2026-12-29 rejected eBay ES parmacalcio|home|2011/12 PARMA F.C. MAGLIA  1^ HOME Manica Lunga  2011 2012 Tg. XS  Originale E
    "/itm/335564188531",  # 2026-12-29 rejected eBay ES parmacalcio|away|2010/11 MAGLIA  PARMA F.C. 2010 2011 GIALLOBLU AWAY M/L NUMERATE VEDI NUMERI
    "/itm/234577829323",  # 2026-12-29 rejected eBay ES parmacalcio|away|2010 CAMISETA PARMA F.C. 2010 Gialloblu Away M/L nueva etiqueta sin número 
    "/itm/277022932135",  # 2026-12-29 rejected eBay ES parmacalcio|third|2019/20 A 103 ERREA PARMA 19/20 FÚTBOL CETILAR 3' CAMISETA CAMISETA CAMISETA T
    "/itm/277025910967",  # 2026-12-29 rejected eBay ES parmacalcio|third|1913 A 110 ERREA AC PARMA CENTENARIO 1913 2013 CAMISETA CAMISETA TERCERA NA
    "/itm/277040182755",  # 2026-12-29 rejected eBay ES parmacalcio|third|2020/21 A126 ERREA AC PARMA 3A CAMISETA DE CARRERA CAMISETA TERCER CETILAR VIE
    "/itm/920225486078",  # 2026-12-29 rejected eBay FR venezia|away|2024/25 NOCTA Venezia FC Maillot Extérieur 2024-2025 Cynar Spritz manches cour
    "/itm/366905118902",  # 2026-12-29 rejected eBay DE malta|away|2024/26 4482 ERREA MALTA 2024-26 TRIKOT AUSWÄRTS T-SHIRT KURZE ÄRMEL LT1
    "/itm/236942089211",  # 2026-12-29 rejected eBay DE fcbasel|home|2013/14 FC Basel Trikot Heim 2013/2014 Gr. L signiert mit Wimpel ungetragen
    "/itm/236832570923",  # 2026-12-29 rejected eBay eslovenia|away plantilla blanca, no es la visitante 2026
    "/itm/820352297732",  # 2026-12-30 rejected eBay croacia|away 2026/2027 Croatia Away Modric jersey player size nameset name number p
    "/itm/801096588930",  # 2026-12-30 rejected eBay barcelona|away Curbasí #5 FC Barcelona 2026/27 Away Jersey Size 3XL
    "/itm/307289366665",  # 2026-12-30 rejected eBay bayern|away Adidas Bayern Munich 2025/26 Away Müller #25 Special Edition Jersey
    "/itm/407383977206",  # 2026-12-30 rejected eBay bayern|third Bayern Munich 2026/27 Third Jersey Harry Kane #9 UCL Player Version XL
    "/itm/236728821535",  # 2026-12-30 rejected eBay riverplate|training RIVER PLATE - OFFICIAL JERSEY TRAINING ORIGINAL 2026 - Ask for availab
    "/itm/237014554254",  # 2026-12-30 rejected eBay riverplate|prematch RIVER PLATE - OFFICIAL JERSEY Pre-match ORIGINAL 2026 - Ask for availa
    "/itm/860184577853",  # 2026-12-30 rejected eBay chelsea|away Cole Palmer Chelsea 2026/27 Away Jersey #10 | Multiple Sizes Available
    "/itm/278156663725",  # 2026-12-30 rejected eBay independiente|prematch INDEPENDIENTE - OFFICIAL Polo Shirt 2026 Pre-match Blue  - Cotton - As
    "/itm/227610211920",  # 2026-12-30 rejected eBay como|away 2026-27 Como 1907 Away Fotball Jersey Nico Paz #10 White Soccer Shirt 
    "/itm/840210229429",  # 2026-12-30 rejected eBay astonvilla|home Aston Villa FC Authentic 2026 2027 Adidas Home Soccer Jersey Shirt JZ4
    "/itm/267858020086",  # 2026-12-30 rejected eBay brentford|away NWT Brentford 26/27 Away Jersey “Thiago 9” (Large)
    "/itm/237190028550",  # 2026-12-30 rejected eBay brentford|training Brentford football jersey training zip shirt 2025-26 size XL 
    "/itm/307311594994",  # 2026-12-30 rejected eBay croacia|home Nike Croatia Stadium Home Big Kids' Nike Dri-FIT Soccer Jersey, SIZE Y
    "/itm/840203768026",  # 2026-12-30 rejected eBay realmadrid|home Adidas Real Madrid Football Home Soccer Jersey Youth XL Blokecore NWT 
    "/itm/227652672326",  # 2026-12-30 rejected eBay realmadrid|away New Real Madrid Soccer Jersey Away green Kids Youth sizes ages 6 to 12
    "/itm/227545343933",  # 2026-12-30 rejected eBay realmadrid|third Adidas Real Madrid CF 2026/27 Youth Third Jersey Pink Replica size 26 
    "/itm/168636025285",  # 2026-12-30 rejected eBay boca|home Boca Junior Men's Home Jersey
    "/itm/860250962529",  # 2026-12-30 rejected eBay manutd|away Manchester United Taylor Youth 9-10Y White Away Jersey Adidas AEROREAD
    "/itm/116378559340",  # 2026-12-30 rejected eBay barcelona|home FC Barcelona Official Youth Soccer Poly Shirt Soccer Jersey Home Color
    "/itm/900175379346",  # 2026-12-30 rejected eBay barcelona|third Kids FC Barcelona Away Jersey Third youth soccer set 2026/27 - Raphinh
    "/itm/147725351366",  # 2026-12-30 rejected eBay liverpool|home NIKE Liverpool FC Stadium Home Gym Red S/S Soccer Jersey NEW Youth Sz 
    "/itm/128146613828",  # 2026-12-30 rejected eBay bayern|away Adidas Youth VTG FC Bayern Munich Jersey White Opel Away 1896-98 Size 
    "/itm/168933217720",  # 2026-12-30 rejected eBay juventus|away Adidas Juventus Away Jersey Youth XL White Pink IB0503 Soccer Shirt NE
    "/itm/227253149908",  # 2026-12-30 rejected eBay chelsea|home Kids Nike Chelsea Home Shirt 2025/26 Andrey Santos 17 BNWT Size 12-13 
    "/itm/377626359099",  # 2026-12-30 rejected eBay chelsea|away Youth Sizes/ Palmer 10 Chelsea Away 2026/27 Jersey Set (Kid Size 20)
    "/itm/117584716609",  # 2026-12-30 rejected eBay independiente|home #27 Camiseta Niño Independiente Titular Roja (6-XS-S-M-L) CONSULTA TAL
    "/itm/800983031138",  # 2026-12-30 rejected eBay arsenal|home PUMA Arsenal FC Home Jersey Youth Kids YL Red/ White
    "/itm/940187698873",  # 2026-12-30 rejected eBay arsenal|away Bukayo Saka #7 Arsenal FC adidas 2025/26 Away Soccer Jersey Youth 11-1
    "/itm/960267141756",  # 2026-12-30 rejected eBay colombia|home|2014 James #10 XL Colombia 2014 Soccer Jersey Retro Home X Large Yellow
    "/itm/960280918587",  # 2026-12-30 rejected eBay colombia|away|2001 Valderrama #10 Colombia 2001 Medium Fit Soccer Jersey Retro Away M Blu
    "/itm/138033414247",  # 2026-12-30 rejected eBay paisesbajos|home|2016/17 Nike Netherlands KNVB 2016 2017 Home Soccer Jersey Men's Size L Orange
    "/itm/960331237072",  # 2026-12-30 rejected eBay paisesbajos|away|2014 Robben #11 2014 Netherlands XL Away Blue Jersey Soccer Football Retro 
    "/itm/147350433920",  # 2026-12-30 rejected eBay paisesbajos|away|2013/14 New Netherlands 2013-14 Away Soccer Jersey Nike 447289-105 Men’s S L R
    "/itm/960119520630",  # 2026-12-30 rejected eBay paisesbajos|away|2002 V. Nistelrooy #8 2002 Large Netherlands Away Jersey Soccer Football Re
    "/itm/960089642642",  # 2026-12-30 rejected eBay paisesbajos|away|2010 Sneijder #10 2010 Netherlands Medium Away Jersey Soccer Football Retro
    "/itm/127863422792",  # 2026-12-30 rejected eBay paisesbajos|away|2018 Nike Netherlands 2018 Away #4 Virgil Stadium Soccer Jersey Blue Size M
    "/itm/227337793003",  # 2026-12-30 rejected eBay croacia|home|2018 Croatia 2018 Home Jersey Retro Mens Soccer
    "/itm/960197963466",  # 2026-12-30 rejected eBay croacia|away|2010/11 2010/11 Croatia Away Jersey #10 Modric Small Nike Soccer World Cup Blu
    "/itm/377643225349",  # 2026-12-30 rejected eBay croacia|away|2016 Croatia Euro 2016 Away Jersey Ivan Rakitic Size Medium Nike 724602-493
    "/itm/860254053725",  # 2026-12-30 rejected eBay realmadrid|home|2013/14 Real Madrid #7 Cristiano Ronaldo - White Home Retro Jersey 2013-14
    "/itm/128251043784",  # 2026-12-30 rejected eBay realmadrid|home|2011/12 Real Madrid 2011-12 Home Soccer Jersey SERGIO RAMOS #4 Adidas Men’s M
    "/itm/257687003001",  # 2026-12-30 rejected eBay realmadrid|home|2019/20 REAL MADRID HOME 2019 - 2020 # 10 MODRIC FOOTBALL SOCCER JERSEY Size L
    "/itm/366887469309",  # 2026-12-30 rejected eBay realmadrid|third|2011/12 Real Madrid 2011-12 Third Soccer Long Sleeve Jersey RONALDO #7 Men’s
    "/itm/117127863053",  # 2026-12-30 rejected eBay realmadrid|third|2016/17 Real Madrid 2016-17 Third Long Sleeve Soccer Jersey Men's M RONALDO #7
    "/itm/128240554226",  # 2026-12-30 rejected eBay boca|home|2020 BOCA JUNIORS 2020  Home shirt Size -L-  AEROREADY. CARLITOS
    "/itm/860258044866",  # 2026-12-30 rejected eBay boca|away|2012/13 Boca Juniors Nike Season 12/13 Away Jersey - Official Printing 10 ROMA
    "/itm/287708719928",  # 2026-12-30 rejected eBay boca|away|2001/02 JERSEY Boca Juniors Away Retro Mens 01-02
    "/itm/860250238736",  # 2026-12-30 rejected eBay manutd|home|2007/09 Manchester United #7 Cristiano Ronaldo - Red Home Retro Jersey 2007-09
    "/itm/407054497454",  # 2026-12-30 rejected eBay manutd|home|1999/00 Manchester United 1999-00 Home Soccer Long Sleeve Jersey BECKHAM #7 Um
    "/itm/336897587326",  # 2026-12-30 rejected eBay manutd|home|2008 Manchester United Home 2008 Cristiano Ronaldo Champions League Jersey
    "/itm/377769491885",  # 2026-12-30 rejected eBay manutd|home|2007 Manchester United 2007–08 long-sleeve home jersey Cristiano Ronaldo #7
    "/itm/117455762360",  # 2026-12-30 rejected eBay manutd|away|2007/08 Manchester United 2007-08 Away Nike Jersey ROONEY #10 Men’s M
    "/itm/198803265642",  # 2026-12-30 rejected eBay manutd|third|2023 MANCHESTER UNITED 2023 THIRD ANTONY FOOTBALL SOCCER JERSEY adidas
    "/itm/366746575720",  # 2026-12-30 rejected eBay barcelona|home|2010/11 FC Barcelona 2010/11 Home Retro Jersey Messi #10 Men's Soccer Football
    "/itm/117355911128",  # 2026-12-30 rejected eBay barcelona|away|2011/12 FC Barcelona 2011-12 Away Men's XL Soccer Jersey MESSI #10
    "/itm/920255603239",  # 2026-12-30 rejected eBay barcelona|away|2024 Barcelona 2024 Away Jersey - PEDRI #8 - Men 2XL
    "/itm/336968800813",  # 2026-12-30 rejected eBay barcelona|third|2018/19 Barcelona 2018/19 Lionel Messi #10 Third Soccer Jersey La Liga (Medium
    "/itm/920252366133",  # 2026-12-30 rejected eBay barcelona|third|2000 Barcelona 98-2000 Orange Third shirt/kit - Xavi #26 SIZE LARGE - (SHIP
    "/itm/128012710104",  # 2026-12-30 rejected eBay liverpool|home|2007/08 Liverpool FC 2007-08 Home Men’s M Long Sleeve Soccer Jersey TORRES #9
    "/itm/297827868434",  # 2026-12-30 rejected eBay liverpool|home|2011/12 Liverpool 2011-12 Fernando Torres #9 Long Sleeve Home Premiere League 
    "/itm/206596477813",  # 2026-12-30 rejected eBay liverpool|away|2003 LIVERPOOL 2003 2005 AWAY FOOTBALL SHIRT #17 GERRARD REEBOK JERSEY BNWT
    "/itm/377456060376",  # 2026-12-30 rejected eBay liverpool|third|2018/19 Liverpool Third Jersey Shirt BNWT 2018-19 #11 Salah
    "/itm/820042455833",  # 2026-12-30 rejected eBay bayern|home|2021/22 Bayern Munich 21/22 Home Jersey Robert Lewandowski #9 Red Adidas
    "/itm/357966142732",  # 2026-12-30 rejected eBay bayern|home|2013 Bayern Munich 2013 Champions League Final Home Jersey Thomas Muller #2
    "/itm/820446109630",  # 2026-12-30 rejected eBay bayern|away|2021/22 BAYERN MUNICH 2021/2022 AWAY FOOTBALL SHIRT JERSEY ADIDAS SIZE MENS L
    "/itm/287770051851",  # 2026-12-30 rejected eBay bayern|third|2023/24 Adidas Bayern Munich Men's Jersey 23/24 Third Soccer Shirt KANE
    "/itm/960351856241",  # 2026-12-30 rejected eBay bayern|third|2016/17 adidas Bayern Munich 16-17 Robben #10 UCL third Jersey XL White/Maroon
    "/itm/801054681596",  # 2026-12-30 rejected eBay bayern|third|2019 Bayern Munich 2019 20 Third Thomas Muller 25 Jersey XL Adidas UCL Patc
    "/itm/407424235376",  # 2026-12-30 rejected eBay psg|home|2000/01 Paris Saint-Germain 2000/01 Home Ronaldinho #21 LS Soccer Jersey Slim 
    "/itm/128028011495",  # 2026-12-30 rejected eBay psg|away|2018/19 Paris Saint-Germain 2018-19 Away Long Sleeve Jersey NEYMAR JR #10 Men’
    "/itm/117545585052",  # 2026-12-30 rejected eBay psg|away|2002/03 PSG Paris Saint Germain 2002/03 Ronaldinho #10 Away Soccer Jersey 2XL 
    "/itm/860254056330",  # 2026-12-30 rejected eBay juventus|home|2004/05 Juventus #9 Zlatan Ibrahimovic - Black White Home Retro Jersey 2004-05
    "/itm/860269770322",  # 2026-12-30 rejected eBay juventus|home|1999 JUVENTUS 1999 home KAPPA RETRO soccer jersey ZINEDINE ZIDANE #21 size 
    "/itm/257922252372",  # 2026-12-30 rejected eBay juventus|away|2008/09 Vintage Nike Juventus 2008/09 Gold Away Soccer Jersey Trezeguet #17 L 
    "/itm/306666949085",  # 2026-12-30 rejected eBay juventus|third|2015/16 Pre Owned Excellent Condition 15/16 Juventus Third Jersey Size XL
    "/itm/376272001650",  # 2026-12-30 rejected eBay riverplate|away|2000/01 River Plate 2000-01 Away Retro Men Jersey
    "/itm/376270482176",  # 2026-12-30 rejected eBay riverplate|third|2000/01 River Plate 2000-01 Third Retro Men Jersey
    "/itm/407304325476",  # 2026-12-30 rejected eBay chelsea|home|2003/05 Didier Drogba #15 Chelsea 2003/2005 Home Jersey - Retro Shirt - Mens S
    "/itm/158364322068",  # 2026-12-30 rejected eBay chelsea|away|2007/08 2007/08 Chelsea Away Jersey #11 Drogba Large adidas Soccer Champions L
    "/itm/128271711490",  # 2026-12-30 rejected eBay chelsea|away|2003 Chelsea Drogba 15 Jersey 2003 2005 Size L Retro Football Away LS Umbro
    "/itm/801003681938",  # 2026-12-30 rejected eBay chelsea|third|2022 Joao Felix Chelsea 2022 23 Third AUTHENTIC Footbal Soccer Jersey Nike 
    "/itm/115892180202",  # 2026-12-30 rejected eBay chelsea|third|2021/22 2021/22 Nike Chelsea Mount Player Issue Third Jersey - Size M
    "/itm/407123355051",  # 2026-12-30 rejected eBay arsenal|home|2001/02 Thierry Henry #14 Arsenal 2001/2002 Home Jersey Retro - Men’s Sizes - 
    "/itm/127802786928",  # 2026-12-30 rejected eBay arsenal|home|2006/07 Arsenal FC 2006-07 Home Men’s M Soccer Jersey Henry #14
    "/itm/800348883117",  # 2026-12-30 rejected eBay arsenal|away|2001/02 Bergkamp #10 Arsenal 2001/02 Away Jersey Retro Soccer Kit – Men Size S
    "/itm/801042687347",  # 2026-12-30 rejected eBay arsenal|away|2002 Thierry Henry Arsenal 01/2002 Away Jersey Retro Soccer Kit – Mens' Siz
    "/itm/920256409796",  # 2026-12-30 rejected eBay arsenal|away|1999/00 Arsenal 99/00 Away jersey - Henry #14 SIZE X-LARGE
    "/itm/377707335089",  # 2026-12-30 rejected eBay astonvilla|home|2023/24 2023/24 EPL Aston Villa Home #11 Domicile Football Kit Soccer Jersey -
    "/itm/840140752705",  # 2026-12-30 rejected eBay astonvilla|home|2010/11 Nike Aston Villa 2010 2011 Home Football Jersey Size XL Vintage FxPro 
    "/itm/178310681760",  # 2026-12-30 rejected eBay astonvilla|away|2007 Gabriel Agbonlahor #11 Aston Villa 2007 nike away jersey Signed Size X
    "/itm/307117932873",  # 2026-12-30 rejected eBay IT tailandia|home 2025-26 Chonburi FC Thailand Football Soccer Jersey Shirt Home Blue
    "/itm/820245154886",  # 2026-12-30 rejected eBay IT caboverde|goalkeeper Cape Verde 2026/2027 World Cup Goalkeeper Shirt Vozinha #1 Jersey
    "/itm/900206019445",  # 2026-12-30 rejected eBay IT espana|third Real Madrid RMCF Adidas Third Soccer Football Jersey Shirt 25/26 Spain
    "/itm/147741676828",  # 2026-12-30 rejected eBay IT alemania|third Adidas Germany 2026 Third Long Sleeve Soccer Farewell Kit Jersey KS518
    "/itm/820487424125",  # 2026-12-30 rejected eBay IT inglaterra|prematch Palace x Nike England 2026 Dri-FIT Pre Match Soccer Jersey Grey Red Me
    "/itm/960349004353",  # 2026-12-30 rejected eBay IT portugal|home PUMA Portugal 2026 FIFA World Cup Home Soccer Jersey Men's 2XL Ronaldo
    "/itm/295464136201",  # 2026-12-30 rejected eBay IT italia|home Maglia PUMA Ragazzi Italia Home Replica Jr - 765645 01 Nuova con etich
    "/itm/227479639454",  # 2026-12-30 rejected eBay IT portugal|home New Kids Portugal Home Ronaldo Goat Soccer Jersey Kids youth sizes
    "/itm/256544727518",  # 2026-12-30 rejected eBay IT jordania|away|2022/23 Air Jordan Jersey Men XL Paris Saint-German Away Soccer Futbol 22/23 D
    "/itm/318675574001",  # 2026-12-30 rejected eBay IT india|home|2017/18 India National Team CHETRI #11 Nike 2017-18 Home Football Shirt Jersey
    "/itm/860178128831",  # 2026-12-30 rejected eBay IT mali|home|2022/23 Maglia calcio Djoliba AC MALI Macron 2022-23 Home COULIBALY #5
    "/itm/880058702086",  # 2026-12-30 rejected eBay IT argentina|home|2018/19 ⚽Maglia calcio home originale ARGENTINA 🇦🇷 2018-2019 🌟NUOVA CON ETICHE
    "/itm/227650921051",  # 2026-12-30 rejected eBay IT argentina|home|2024/25 Adidas Argentina Home Shirt 2024/25 Messi #10 maglia calcio nuova con 
    "/itm/168829600716",  # 2026-12-30 rejected eBay IT argentina|home|2019 ⚽Original ARGENTINA 🇦🇷 20l8-2019 Home Soccer Jersey 🌟BNWT🌟 ⚽Size M ⚽ME
    "/itm/227602995187",  # 2026-12-30 rejected eBay IT argentina|home|2018 Argentina 2018 WC Home Jersey Soccer Player Version Football Shirt Mes
    "/itm/900201342114",  # 2026-12-30 rejected eBay IT argentina|away|2022 Argentina AFA Away Adidas World Cup 2022 Soccer Jersey Shirt Messi #10
    "/itm/960330774622",  # 2026-12-30 rejected eBay IT argentina|away|2011/13 2011/13 Argentina Away Jersey #10 Messi XL adidas Soccer Copa America 
    "/itm/960241835326",  # 2026-12-30 rejected eBay IT argentina|away|2020/21 Maglia Away Argentina 2020/21 #10 Messi Large Adidas Calcio Copa Ameri
    "/itm/960027126091",  # 2026-12-30 rejected eBay IT argentina|away|1998 Simeone #8 Small Fit 1998 Argentina Away Jersey Soccer Football Retro 
    "/itm/267782688620",  # 2026-12-30 rejected eBay IT argentina|away|2024/25 ARGENTINA NATIONAL 2024 2025 AWAY FOOTBALL SHIRT #10 MESSI ADIDAS JERS
    "/itm/127926008947",  # 2026-12-30 rejected eBay IT brasil|home|2019 Nike Brazil Home Jersey 2019 Copa America CBF Yellow Polo Soccer Shirt
    "/itm/366470639448",  # 2026-12-30 rejected eBay IT brasil|home|2002 2002 World Cup Brazil  Home Retro Soccer Jersey
    "/itm/398405155832",  # 2026-12-30 rejected eBay IT brasil|home|1998 Ronaldo #9 Brazil 1998 World Cup Home Jersey Yellow Retro Soccer Shirt
    "/itm/127926154223",  # 2026-12-30 rejected eBay IT brasil|away|2018 Nike Brazil 2018 Away Jersey Blue CBF Dri-Fit Soccer Shirt Men
    "/itm/198885718539",  # 2026-12-30 rejected eBay IT brasil|away|2014/15 Nike 2014/15 Brazil Away Jersey #10 Neymar JR Soccer Jersey Size Large
    "/itm/128143295880",  # 2026-12-30 rejected eBay IT brasil|away|1994 Romario #11 Brazil 1994 Size large Soccer Away Blue jersey
    "/itm/127976204470",  # 2026-12-30 rejected eBay IT brasil|away|2020/21 Nike CBF Brazil Away Jersey 2020 2021 Men Soccer Blue Shirt | Camiseta
    "/itm/398302343418",  # 2026-12-30 rejected eBay IT brasil|away|2002 Brazil 2002 World Cup Edition Away kit - Ronaldo #9 Soccer Jersey ALL 
    "/itm/406136355920",  # 2026-12-30 rejected eBay IT brasil|third|2016 2016 Umbro Chapecoense Third Soccer Jersey Dener Men M Brazil Copa Sud
    "/itm/801053354150",  # 2026-12-30 rejected eBay IT espana|home|2012/13 Original Spain euro 2012-13 home soccer football jersey Small bundle 1
    "/itm/960312365073",  # 2026-12-30 rejected eBay IT espana|home|2024/25 2024/25 Spain Home Jersey #19 Lamine Yamal Medium adidas Soccer Euro W
    "/itm/158281858550",  # 2026-12-30 rejected eBay IT espana|home|2006 Alonso #14 Spain 2006 XL Soccer Jersey Retro Home Red X Large
    "/itm/960306009467",  # 2026-12-30 rejected eBay IT espana|away|2010 David Villa #7 Spain 2010 Final Jersey Large Soccer Football Retro Awa
    "/itm/136160001298",  # 2026-12-30 rejected eBay IT espana|away|2010/11 Maglia Adidas Rossa #88 Spain Away M 2010/11 Nuova senza etichette
    "/itm/960042970505",  # 2026-12-30 rejected eBay IT espana|away|2006 Xavi #8 Spain 2006 XL Jersey Soccer Retro Away X Large White Hernandez
    "/itm/960235233374",  # 2026-12-30 rejected eBay IT espana|away|2012/13 Maglia Spagna Away 2012/13 #5 Carles Puyol 2XL Adidas Calcio La Roja E
    "/itm/267877910901",  # 2026-12-30 rejected eBay IT espana|away|2024/25 BNWT SPAIN NATIONAL TEAM AWAY FOOTBALL JERSEY SHIRT 2024 2025 #19 LAMI
    "/itm/318490461749",  # 2026-12-30 rejected eBay IT francia|away|2000 FRANCIA Maglia AWAY Shirt Euro 2000 ZIDANE 10 Soccer Jersey Henry Thur
    "/itm/900096861671",  # 2026-12-30 rejected eBay IT alemania|home|1996 [IT7749] MAGLIA CALCIO HOME UOMO ADIDAS GERMANY 1996
    "/itm/336728153819",  # 2026-12-30 rejected eBay IT alemania|home|2024 Germany 2024 Adidas Home Soccer Jersey DFB Football Shirt Mens Small N
    "/itm/336929508923",  # 2026-12-30 rejected eBay IT alemania|home|2014 2014 Germany World Cup Thomas Muller #13 Adidas Home Soccer Jersey Whi
    "/itm/336900146149",  # 2026-12-30 rejected eBay IT alemania|home|2002/04 Authentic Adidas Germany 2002-04 Home Soccer Jersey Zeyer #10 Size 2XL
    "/itm/960320829379",  # 2026-12-30 rejected eBay IT alemania|away|2010 Klose #11 Large 2010 Germany Away Jersey Retro Black Soccer Football L
    "/itm/158299921939",  # 2026-12-30 rejected eBay IT alemania|away|2014 adidas Germany National Team Away Replica Jersey 2014 JZ6959 (2)
    "/itm/960321502363",  # 2026-12-30 rejected eBay IT italia|home|2006 Pirlo #21 2006 Italy Home Jersey Large Soccer Football Retro L
    "/itm/960115620782",  # 2026-12-30 rejected eBay IT italia|home|2000/01 Batistuta #18 Large 2000/2001 Italia Home Maglia Calcio Calcio Retro L
    "/itm/960027211934",  # 2026-12-30 rejected eBay IT italia|home|2012 Pirlo #21 Large 2012 Italy Home Jersey Soccer Football Retro L
    "/itm/960300955290",  # 2026-12-30 rejected eBay IT italia|home|2007/08 Pirlo #21 XL 2007/2008 Retro Jersey Italy Soccer X Large Home
    "/itm/960159846973",  # 2026-12-30 rejected eBay IT italia|home|2001/02 Totti #10 Medium 2001/2002 Italy Home Jersey Soccer Football Retro M R
    "/itm/318573375061",  # 2026-12-30 rejected eBay IT italia|away|2000 ITALIA Maglia AWAY Shirt Euro 2000 TOTTI 20 Soccer Jersey Del Piero Vi
    "/itm/166704711908",  # 2026-12-30 rejected eBay IT italia|away|1996 Italy National Soccer 1996 Away Retro Jersey
    "/itm/318660588055",  # 2026-12-30 rejected eBay IT italia|away|1994 ITALIA Maglia AWAY Shirt World Cup 1994 MASSARO 19 Soccer Jersey Bares
    "/itm/117168674600",  # 2026-12-30 rejected eBay IT italia|away|2000/01 ITALIA Maglia Away Shirt 2000/01 TOTTI 20 Soccer Jersey Italy
    "/itm/366428293982",  # 2026-12-30 rejected eBay IT italia|away|2024/25 Maglia calcio/calcio Adidas Italia 24/25 away #19 Udogie taglia 3XL nu
    "/itm/158370842709",  # 2026-12-30 rejected eBay IT italia|away|2002/03 Inzaghi #9 Medium 2002/2003 Final Away Retro Soccer Jersey Italy M Whi
    "/itm/960226370857",  # 2026-12-30 rejected eBay IT italia|away|1999/00 Del Piero #10 Medium 1999/2000 Maglia Away Retro Italia Calcio Manica 
    "/itm/960266813082",  # 2026-12-30 rejected eBay IT italia|away|2010/11 Del Piero #10 XL 2010/2011 Maglia Away Bianca Italia Retro Calcio X La
    "/itm/158202994975",  # 2026-12-30 rejected eBay IT italia|away|1995/96 Del Piero #10 Small 1995/1996 Away Retro Jersey Italy Soccer Longsleev
    "/itm/800830983154",  # 2026-12-30 rejected eBay IT italia|away|2014/15 Maglia calcio manica lunga uomo PUMA Italy 2014/15 away taglia XL bian
    "/itm/960356977899",  # 2026-12-30 rejected eBay IT italia|third|2006/07 Maldini #3 Medium 2006/2007 Third Black Longsleeve Retro Jersey Italy 
    "/itm/158295805295",  # 2026-12-30 rejected eBay IT italia|third|2007/08 Maldini #3 XL 2007/2008 Black Third Retro Jersey Italy Soccer L
    "/itm/960331276328",  # 2026-12-30 rejected eBay IT inglaterra|home|2011/12 Lampard #8 Medium 2011/2012 Home Retro Jersey England Soccer M Blue
    "/itm/117514291138",  # 2026-12-30 rejected eBay IT inglaterra|home|1998 England 1998 World Cup Home Soccer Jersey Umbro Men’s S
    "/itm/267769119132",  # 2026-12-30 rejected eBay IT inglaterra|away|1980/83 BWNT ENGLAND 1980/1983 AWAY FOOTBALL SHIRT JERSEY SCORE DRAW REPLICA S
    "/itm/960353979176",  # 2026-12-30 rejected eBay IT inglaterra|away|2011/12 Arteta #8 Large 2011/2012 Soccer Jersey Retro Away Blue L England
    "/itm/307346009869",  # 2026-12-30 rejected eBay IT inglaterra|away|2024 Jude Bellingham #10 England Nike 2024 Away Soccer Jersey Men’s XL
    "/itm/840251028538",  # 2026-12-30 rejected eBay IT inglaterra|third|1990/92 England 1990/92 Third Football Shirt Retro Score Draw Soccer Jersey Si
    "/itm/960316476751",  # 2026-12-30 rejected eBay IT portugal|home|2012/13 2012/13 Portugal Home Jersey #7 Ronaldo Medium Nike Soccer Euro CR7 re
    "/itm/860251719501",  # 2026-12-30 rejected eBay IT portugal|home|2024 Portugal 2024 Nike Home Football Shirt Soccer Jersey Size M Men C. Ron
    "/itm/820318002244",  # 2026-12-30 rejected eBay IT portugal|home|2004/06 Nike Portugal Home Soccer Jersey 2004/06-Men Size Extra Large-Brand Ne
    "/itm/267846482440",  # 2026-12-30 rejected eBay IT portugal|home|2004 Portugal 2004 Ronaldo #17 Home Soccer Jersey Men’s 2XL
    "/itm/307338692553",  # 2026-12-30 rejected eBay IT portugal|home|2006 2006 Cristiano Ronaldo Portugal Home World Cup Jersey Brand New Size M
    "/itm/117576384417",  # 2026-12-30 rejected eBay IT portugal|away|2014 Nike Portugal Ronaldo 7 Away white Jersey 2014 size 2XL
    "/itm/117447732353",  # 2026-12-30 rejected eBay IT portugal|away|2022/23 2022/23 Portugal Away Jersey #7 Ronaldo Medium Nike World Cup Soccer C
    "/itm/116684541485",  # 2026-12-30 rejected eBay IT portugal|away|2020/21 2020/21 Nike Portugal #7 Ronaldo Vapor Away Match Soccer Jersey CD0600
    "/itm/960188180862",  # 2026-12-30 rejected eBay IT portugal|away|2018/19 2018/19 Portugal Away Jersey #7 Ronaldo 2XL Nike Soccer World Cup CR7 
    "/itm/960197927916",  # 2026-12-30 rejected eBay IT portugal|away|2010 2010 Portugal Away Jersey #10 EUSEBIO Large Nike Soccer World Cup Lege
    "/itm/406900004407",  # 2026-12-30 rejected eBay IT uruguay|home|2022 2022 Umbro Club Nacional Football Home Soccer Jersey Luis Suarez Men M
    "/itm/960246318122",  # 2026-12-30 rejected eBay IT uruguay|away|2016 Maglia Away Uruguay 2016 #9 Luis Suarez Medium Puma Soccer Copa Americ
    "/itm/387215621363",  # 2026-12-30 rejected eBay IT uruguay|away|2022/23 Puma Uruguay Men's Away Jersey 22/23 D. NUNEZ #11 White-Blue
    "/itm/406904249576",  # 2026-12-30 rejected eBay IT uruguay|third|2022 2022 Umbro Club Nacional Football Third Soccer Jersey Luis Suarez Men 
    "/itm/327418766980",  # 2026-12-30 rejected eBay ES guatemala|third Camiseta de Fútbol ADIDAS Comunicaciones Guatemala Gris Talla XL Terce
    "/itm/267225685160",  # 2026-12-30 rejected eBay ES guatemala|training JERSEY Guatemala Soccer Training Blue Men 2025-26
    "/itm/317780149432",  # 2026-12-30 rejected eBay ES trinidadytobago|home|2021 Camiseta de fútbol de la selección nacional de Trinidad y Tobago HYLAN
    "/itm/156281722331",  # 2026-12-30 rejected eBay ES romania|home|2024/25 JERSEY Romania Soccer Home 2024-25
    "/itm/166858179249",  # 2026-12-30 rejected eBay ES romania|third|2024/25 JERSEY Romania Soccer Third 2024-25
    "/itm/385735116693",  # 2026-12-30 rejected eBay ES georgia|home|2023 GEORGIA Football Soccer macron Official T-Shirt Jersey GFF Home Away 2
    "/itm/168914481274",  # 2026-12-30 rejected eBay FR stokecity|away|2013/14 Maillot de football extérieur Adidas manches longues Stoke City FC 201
    "/itm/168914466974",  # 2026-12-30 rejected eBay FR stokecity|away|2015/16 MAILLOT DE FOOTBALL EXTÉRIEUR STOKE CITY 2015 2016 NEW BALANCE TAILLE 
    "/itm/407410099819",  # 2026-12-30 rejected eBay FR parmacalcio|home|2014/15 4800/625 ERREA 1' MAILLOT DE MATCH DOMICILE 2014-2015 PARMA CALCIO T-S
    "/itm/366878218622",  # 2026-12-30 rejected eBay FR parmacalcio|home|2016/17 Erreà A23 Maillot Domicile Parma Calcio Lega Pro 16/17 Lucarelli 6 Hom
    "/itm/366871863386",  # 2026-12-30 rejected eBay FR parmacalcio|home|2017/18 A135 ERREA 17/18 PARMA CALCIO CETILAR 1°MAILLOT MAILLE DOMICILE SHIRT 
    "/itm/940176969988",  # 2026-12-30 rejected eBay FR parmacalcio|away|2016/17 Erreà A30 Maglia Extérieur Coupe Away Parma Calcio Lega Pro 16/17 Luca
    "/itm/366888250305",  # 2026-12-30 rejected eBay FR parmacalcio|third|2022/23 7384 Erreà Parma Calcio Maillot De Match Third 2022-2023 Prometeon Uni
    "/itm/366891522790",  # 2026-12-30 rejected eBay FR parmacalcio|third|2017/18 A132 ERREA 17/18 PARMA CALCIO CETILAR 3E MAILLOT MAGLIETTA THIRD SHIRT
    "/itm/405043438191",  # 2026-12-30 rejected eBay DE belarus|home 6024/62 ERREA BELARUS FUSSBALLNATIONALMANNSCHAFT 1. TRIKOT SHIRT HOME 
    "/itm/407257553262",  # 2026-12-30 rejected eBay DE belarus|goalkeeper 11109 ERREA BELARUS FUSSBALLNATIONALMANNSCHAFT 3. TRIKOT TORWART RENNE
    "/itm/820405400296",  # 2026-12-30 rejected eBay DE pumasunam|home|2015/16 Herren Pumas Unam 2015/2016 Home Fußball Shirt Trikot Größe L #9 Sanch
    "/itm/801073129522",  # 2026-12-30 rejected eBay DE venezia|home|2022/23 Venezia FC 2022-23 Kappa Home Long Sleeve Jersey Gara Football Italy L
    "/itm/960322550011",  # 2026-12-30 rejected eBay GB nottinghamforest|away Nottingham Forest Away Shirt 26/27. 2XL
    "/itm/298658223897",  # 2026-12-30 rejected eBay GB astonvilla|home|2020/21 es la 2021/22 a 16 GBP
    "/itm/116483121815",  # 2026-12-30 eBay inglaterra-home-kids: es la de 2022 (DN0831)
    "/itm/377484240682",  # 2026-12-30 eBay ES inglaterra-home-kids: conjunto de 2024
    "/itm/158041493153",  # 2026-12-30 eBay estadosunidos-home-kids: la blanca de manga larga de 2024
    "/itm/397323283974",  # 2026-12-30 rejected eBay GB barcelona|third cromo, no camiseta
    "/itm/168878511611",  # 2026-12-31 rejected eBay newcastle|training JERSEY Newcastle United Training Black Mens 26
    "/itm/960341126384",  # 2026-12-31 rejected eBay nottinghamforest|home Adidas Nottingham Forest 26/27 Home Jersey Neco Williams #3 In Red Men
    "/itm/287568808931",  # 2026-12-31 rejected eBay sunderland|away Sunderland AFC 2025/26 Away Football Shirt Soccer Jersey Hummel
    "/itm/137910858367",  # 2026-12-31 rejected eBay sunderland|goalkeeper JERSEY Sunderland Mens Orange Goalkeeper 26-27
    "/itm/117454000845",  # 2026-12-31 rejected eBay mancity|away Puma Man City 2025-26 Away Shirt Kids Size 9-10Y Foden #47 Black Jerse
    "/itm/358243662896",  # 2026-12-31 rejected eBay mancity|third Manchester City Haaland #9 Third Jersey Youth 7-8
    "/itm/840263317450",  # 2026-12-31 rejected eBay realbetis|home Real Betis 25/26 Home Soccer Jersey - YOUTH M - Hummel - NEW
    "/itm/920073843414",  # 2026-12-31 rejected eBay valencia|away Valencia CF kids away jersey NWOT Size M 11-12Y 152
    "/itm/227428952538",  # 2026-12-31 rejected eBay crystalpalace|away|2024/25 2024-25 Premier League Crystal Palace Away Soccer Football Jersey Shir
    "/itm/128246292646",  # 2026-12-31 rejected eBay everton|home|1986/87 Everton Retro Home 1986-1987 Score Draw Football Soccer Jersey Men's S
    "/itm/366849962089",  # 2026-12-31 rejected eBay everton|away|1998 Vintage 1998 Everton FC Umbro Signed Away Soccer Jersey NWT 18.5x22
    "/itm/267812888807",  # 2026-12-31 rejected eBay fulham|home|2009/10 NWT FULHAM LONDON 2009 2010 HOME FOOTBALL SHIRT JERSEY SIGNED SQUAD #2
    "/itm/800490731704",  # 2026-12-31 rejected eBay leeds|home|2024 Leeds United FC 2024 25 Home Jersey Size XL(US L) NEW With Tag
    "/itm/406937096056",  # 2026-12-31 rejected eBay leeds|away|2023 Brand new with tags 2023 Adidas Leeds United Away jersey, adult size s
    "/itm/227567786431",  # 2026-12-31 rejected eBay leeds|away|2020/22 adidas Leeds United WHISTLE #11 2020/2022 Away Soccer Jersey GD1010 Me
    "/itm/820450437517",  # 2026-12-31 rejected eBay leeds|away|2012/13 Leeds United Rodolph Austin 2012/2013 2nd Away Football Soccer Jersey 
    "/itm/820227346466",  # 2026-12-31 rejected eBay leeds|third|2022/23 adidas Leeds United FC third jersey 22/23 size 3XL #7 Brenden AaronsoN
    "/itm/336919995375",  # 2026-12-31 rejected eBay leeds|third|2023/24 Adidas Leeds United 2023/24 Third Jersey Brendan Aaronson #7 NWT 2XL U
    "/itm/287816737577",  # 2026-12-31 rejected eBay mancity|home|2018/19 Manchester City Puma 18/19 Premier League Champions Home Jersey Mens S
    "/itm/168917216481",  # 2026-12-31 rejected eBay mancity|home|2016 Nike Manchester City Jersey Mens XL Kun Aguero 10 Home 2016 Blue Socce
    "/itm/800710020556",  # 2026-12-31 rejected eBay nottinghamforest|home|2024/25 Wood #11 Nottingham Forest 2024 2025 Home Football Shirt Soccer Adidas
    "/itm/128246105371",  # 2026-12-31 rejected eBay nottinghamforest|home|2015 Nottingham Forest 150th Anniv 2015 Home Replica Football Soccer Jersey
    "/itm/840219163813",  # 2026-12-31 rejected eBay sunderland|away|2022/23 2022-23 FC Sunderland Jersey Nike Dri Fit Away Blue Mens 2Xl Slim Fit
    "/itm/128246026556",  # 2026-12-31 rejected eBay tottenham|home|1999/01 Tottenham Hotspur Spurs 1999-2001 Home Replica Football Soccer Jersey 
    "/itm/307343422989",  # 2026-12-31 rejected eBay tottenham|away|2019 Tottenham Hotspur 2019 Nike Away Soccer Jersey Men's Sz L Son 7
    "/itm/128271351764",  # 2026-12-31 rejected eBay tottenham|away|1997/99 Pony Tottenham Hotspur 1997-99 Away Soccer Jersey Mens S Navy Retro Re
    "/itm/147655505855",  # 2026-12-31 rejected eBay tottenham|away|2023/24 Nike Tottenham Hotspur 2023/24 Away Football Jersey Van De Ven #37 Men
    "/itm/377186617308",  # 2026-12-31 rejected eBay westham|home|2020/21 West Ham United 2020/21 Home Jersey Umbro Club London #25 Size L
    "/itm/960179900073",  # 2026-12-31 rejected eBay atleticomadrid|home|2020/21 2020/21 Atletico Madrid Home Jersey #8 Saul Niguez Medium Nike Soccer 
    "/itm/960316560435",  # 2026-12-31 rejected eBay atleticomadrid|away|2020/21 2020/21 Atletico Madrid Away Jersey #1 Medium Nike Soccer Champions Se
    "/itm/860241907498",  # 2026-12-31 rejected eBay atleticomadrid|away|2004/05 Atlético Madrid 2004/05 Spider-Man 2 Away Jersey
    "/itm/820496025183",  # 2026-12-31 rejected eBay realbetis|home|1925 JERSEY Real Betis Home LS Retro 1925
    "/itm/800910709721",  # 2026-12-31 rejected eBay realbetis|home|2023/24 Real Betis 2023/24 Home Isco #22 Hummel Long Sleeve Soccer Jersey NWT 
    "/itm/318504078165",  # 2026-12-31 rejected eBay realbetis|home|2003/04 Real Betis 2003/04 Home Retro Jersey Vintage Green White Soccer Shirt 
    "/itm/900208897044",  # 2026-12-31 rejected eBay realbetis|third|2024/25 Real Betis Balompie 24/25 Hummel Third Soccer Jersey EU Large US Mediu
    "/itm/900203263098",  # 2026-12-31 rejected eBay realbetis|third|2022/23 Real Betis Hummel Third Soccer Jersey Shirt EU 2XL US XL NWOT 22/23 Jo
    "/itm/900053261940",  # 2026-12-31 rejected eBay girona|home|2023/24 GIRONA FC 23/24 Home Jersey #7 STUANI | M | BNWT | PUMA | 773523-01
    "/itm/900053264379",  # 2026-12-31 rejected eBay girona|away|2023/24 GIRONA FC 23/24 Away Jersey #9 DOVBYK | L | BNWT | PUMA | 773526-02
    "/itm/257414414862",  # 2026-12-31 rejected eBay IT paisesbajos|goalkeeper Nike Netherlands KNVB World Cup 2026 Goalkeeper Jersey Men’s Size M
    "/itm/900186505656",  # 2026-12-31 rejected eBay IT croacia|home Nike 2026 Croatia Home Mateo Kovačić #8 Jersey Size Small NWT
    "/itm/801097401779",  # 2026-12-31 rejected eBay IT realmadrid|away Real Madrid Soccer Jersey Away 26/27 No Name/Jude Bellingham #5 Player
    "/itm/178375626837",  # 2026-12-31 rejected eBay IT boca|training Boca Juniors Shirt Jersey Training  Entrenamiento 2026 Tiro 26 Adidas 
    "/itm/178375720975",  # 2026-12-31 rejected eBay IT boca|prematch Boca Juniors Pre-Match 2026 Remera Shirt Jersey Official CABJ Adidas
    "/itm/801100151597",  # 2026-12-31 rejected eBay IT manutd|third Manchester United Soccer Jersey Third 26/27 Player Version Size M
    "/itm/407434147285",  # 2026-12-31 rejected eBay IT barcelona|home FC Barcelona 26/27 Home Jersey – PEDRI #8
    "/itm/138004511035",  # 2026-12-31 rejected eBay IT barcelona|goalkeeper Nike FC Barcelona x Kobe Mamba 2026 Away Goalkeeper Jersey IO8332-013 
    "/itm/820019501610",  # 2026-12-31 rejected eBay IT barcelona|prematch NWT FC Barcelona Nike 2025/26 Pre-Match Soccer Jersey Size XL
    "/itm/298312180909",  # 2026-12-31 rejected eBay IT bayern|away Sz Medium - Adidas FC Bayern Munich 25/26 Authentic Away Soccer Jersey
    "/itm/178272876234",  # 2026-12-31 rejected eBay IT riverplate|training River Plate Shirt Jersey Entrenamiento Training Tiro 26 2026 Adidas Of
    "/itm/880007926780",  # 2026-12-31 rejected eBay IT riverplate|prematch River Plate Shirt Jersey Remera Pre Match 2026 Official Adidas
    "/itm/377606368471",  # 2026-12-31 rejected eBay IT chelsea|home ESTEVAO WILLIAN 2026/27 Chelsea Home Kit Maglia Calcio Uomo Large
    "/itm/267885350746",  # 2026-12-31 rejected eBay IT como|home NEW Como 1907 25/26 Home Jersey “Nico Paz 10” (Large)
    "/itm/267858075229",  # 2026-12-31 rejected eBay IT bournemouth|home Maglia Home Bournemouth 26/27 Nuova con etichette con toppe Europa Lea
    "/itm/267858016703",  # 2026-12-31 rejected eBay IT brentford|home Maglia Home Brentford 26/27 "Thiago 9" (media) nuova con etichetta 
    "/itm/267858049481",  # 2026-12-31 rejected eBay IT brighton|home Maglia Brighton 26/27 versione Home Player nuova con etichetta con top
    "/itm/267858043371",  # 2026-12-31 rejected eBay IT brighton|away Maglia Brighton 26/27 versione away player nuova con etichetta con top
    "/itm/168950212180",  # 2026-12-31 rejected eBay IT realmadrid|home Adidas Real Madrid 2026/27 Home Football Jersey New W/Tags Kids Youth 
    "/itm/365750238207",  # 2026-12-31 rejected eBay IT realmadrid|away Adidas KROOS Real Madrid Maglia Calcio Away, CG0570, Tech Onix, Youth 
    "/itm/168950212213",  # 2026-12-31 rejected eBay IT manutd|away Adidas Manchester United 2026/27 Away Football Jersey NWT Kids Youth 1
    "/itm/166844295243",  # 2026-12-31 rejected eBay IT barcelona|home Maglia Nike Barcelona FC Stadium Home Blu CV8222-428 Youth Taglia L
    "/itm/168950212163",  # 2026-12-31 rejected eBay IT liverpool|home Adidas Liverpool F.C. 2026/27 Home Soccer Football Jersey NWT Kids You
    "/itm/960266863640",  # 2026-12-31 rejected eBay IT colombia|away|1994 Maglia calcio media Valderrama #10 Colombia 1994 retro away M blu
    "/itm/267768434664",  # 2026-12-31 rejected eBay IT colombia|away|2024 Adidas Colombia 2024 Maglia Calcio Away Luis Diaz #7 Uomo Large Nuova 
    "/itm/960304402702",  # 2026-12-31 rejected eBay IT paisesbajos|home|2014 Van Persie #9 2014 XL Netherlands Home Jersey Soccer Football Retro X 
    "/itm/960246330033",  # 2026-12-31 rejected eBay IT paisesbajos|home|2012/13 Maglia Home Olanda 2012/13 #10 Sneijder Small Nike Holland Calcio Euro
    "/itm/198860283429",  # 2026-12-31 rejected eBay IT paisesbajos|home|1988 Netherlands 1988 Home Jersey Gullit #10 Retro Holland Adidas Size L Eu
    "/itm/406995794756",  # 2026-12-31 rejected eBay IT croacia|home|2020 2020 Nike Croatia Home Soccer Jersey Luka Modric Men S Euro Real Madri
    "/itm/900102163952",  # 2026-12-31 rejected eBay IT croacia|home|1998 Croatia 1998 Home Retro World Cup Soccer Jersey Size Large
    "/itm/900102148895",  # 2026-12-31 rejected eBay IT croacia|away|1998 Croatia 1998 Away Retro World Cup Soccer Jersey Size Large
    "/itm/960169140814",  # 2026-12-31 rejected eBay IT croacia|away|2010/11 2010/11 Croatia Away Jersey #10 Modric Medium Nike Soccer World Cup Bl
    "/itm/184450668882",  # 2026-12-31 rejected eBay IT croacia|away|2020/21 Maglia Nike Croazia 2020 2021 EM Away Away EURO Croatia Hrvatska Peris
    "/itm/174428782814",  # 2026-12-31 rejected eBay IT croacia|away|2020 Trikot Nike Kroatien EURO 2020 Away I Auswärts EM Croatia Hrvatska + S
    "/itm/336916544696",  # 2026-12-31 rejected eBay IT realmadrid|home|2015/16 Maglia Real Madrid 2015-16 Ronaldo #7 Home Finale Champions League
    "/itm/336887146180",  # 2026-12-31 rejected eBay IT realmadrid|home|2017/18 Maglia Real Madrid 2017-18 Home Ronaldo #7 Champions League Home Playe
    "/itm/128070595204",  # 2026-12-31 rejected eBay IT realmadrid|home|2009/10 Real Madrid 2009-10 Home Soccer Jersey PEPE #3 Men’s XL
    "/itm/117561016500",  # 2026-12-31 rejected eBay IT realmadrid|home|2002/03 Maglia calcio Real Madrid 2002-03 Home Adidas RAUL #7 uomo L
    "/itm/227679454170",  # 2026-12-31 rejected eBay IT realmadrid|home|1999/00 Adidas Real Madrid 99/00 Home Soccer Jersey JJ3801 Mens XL
    "/itm/880231617257",  # 2026-12-31 rejected eBay IT realmadrid|home|2013/14 Real Madrid #7 Cristiano Ronaldo White Home Retro Jersey 2013-14 Mediu
    "/itm/127706664709",  # 2026-12-31 rejected eBay IT realmadrid|home|2005/06 Maglia calcio Real Madrid 2005-06 Home uomo L ZIDANE #5
    "/itm/336901698547",  # 2026-12-31 rejected eBay IT realmadrid|away|2011/12 Real Madrid 2011-12 Away Black Ronaldo #7 Champions League Soccer Jers
    "/itm/206582687356",  # 2026-12-31 rejected eBay IT realmadrid|away|2013/14 Maglia calcio 2013 2014 Adidas Real Madrid Cristiano Ronaldo away blu 
    "/itm/287695577813",  # 2026-12-31 rejected eBay IT realmadrid|away|2022/23 NWT Authentic Adidas Real Madrid 2022-2023 Away Soccer Jersey XL H1848
    "/itm/168889409795",  # 2026-12-31 rejected eBay IT realmadrid|away|2023/24 Adidas Real Madrid 2023/24 Maglia Calcio Away Autentica IA5138 L Large
    "/itm/801002482416",  # 2026-12-31 rejected eBay IT realmadrid|away|1999/00 NWT Real Madrid 99/00 Away Reissue JW1992 Soccer Football Jersey Men M
    "/itm/127750038674",  # 2026-12-31 rejected eBay IT realmadrid|third|2017/18 Real Madrid 2017-18 Third Long Sleeve Soccer Jersey Ronaldo #7 Men’s M
    "/itm/940155394573",  # 2026-12-31 rejected eBay IT realmadrid|third|2014/15 Maglia manica lunga Real Madrid 2014/2015 Black Dragon Third con toppe
    "/itm/117356388559",  # 2026-12-31 rejected eBay IT realmadrid|third|2012/13 Real Madrid 2012-13 Third Long Sleeve Soccer Jersey MODRIC #19 Men’s S
    "/itm/960197970615",  # 2026-12-31 rejected eBay IT realmadrid|third|2016/17 2016/17 Real Madrid Third Jersey #7 Ronaldo 2XL adidas Soccer CR7 Blac
    "/itm/358018113106",  # 2026-12-31 rejected eBay IT realmadrid|third|2024 Adidas Real Madrid Men's 2024 Third Purple/Black Soccer Jersey SZ Larg
    "/itm/960316484260",  # 2026-12-31 rejected eBay IT realmadrid|third|2015/16 2015/16 Real Madrid Third Jersey #7 Ronaldo XL adidas Soccer CR7 3rd K
    "/itm/137996866813",  # 2026-12-31 rejected eBay IT boca|home|2006/07 Boca Juniors soccer jersey Home 2006/2007 Juan Román Riquelme blu/gial
    "/itm/198898552259",  # 2026-12-31 rejected eBay IT boca|home|2003/04 2003-2004 Boca Juniors Cagna HOME Kit Soccer Jersey Football Shirt Nik
    "/itm/137148736490",  # 2026-12-31 rejected eBay IT boca|home|2011 Boca Juniors 2011-202 Home Jersey
    "/itm/128225583244",  # 2026-12-31 rejected eBay IT boca|home|2022/23 Maglia Home BOCA JUNIORS 2022/23 Taglia -M- AEROREADY
    "/itm/407435495430",  # 2026-12-31 rejected eBay IT boca|away|2018/19 Maglia unica BOCA JUNIORS 2018/19 #10 CARLITOS Tevez 2a Away (XL)
    "/itm/405729517648",  # 2026-12-31 rejected eBay IT boca|away|2023 2023 Adidas Boca Juniors Away Soccer Jersey Edinson Cavani Men S Urugu
    "/itm/405521688671",  # 2026-12-31 rejected eBay IT boca|third|2024 2024 Adidas Boca Juniors Third Soccer Jersey Edinson Cavani Men M Urug
    "/itm/405465563759",  # 2026-12-31 rejected eBay IT boca|third|2023 2023 Adidas Boca Juniors Third Soccer Jersey Luis Advincula M Peru Arg
    "/itm/377511435941",  # 2026-12-31 rejected eBay IT boca|third|2021/22 Boca Juniors Third Jersey Shirt BNWT 2021-22 HEAT.RDY
    "/itm/377477142169",  # 2026-12-31 rejected eBay IT boca|third|2020/21 Boca Juniors Third Jersey Shirt BNWT 2020-21 La Bombonera Anniversary
    "/itm/257900881327",  # 2026-12-31 rejected eBay IT manutd|home|2013/14 Nike Manchester United 2013/14 Home Soccer Jersey Men's XL AON Red NWT
    "/itm/407463103690",  # 2026-12-31 rejected eBay IT manutd|home|2007/09 Manchester United #7 Cristiano Ronaldo - Red Home Retro Jersey 2007-09
    "/itm/960277442293",  # 2026-12-31 rejected eBay IT manutd|home|1993/94 Maglia calcio Manchester United 1993/94 Cantona #7 Umbro Sharp Home re
    "/itm/820146808419",  # 2026-12-31 rejected eBay IT manutd|home|1998/99 Maglia Manchester United 1998/1999 retro home - Beckham #7 
    "/itm/117058839888",  # 2026-12-31 rejected eBay IT manutd|away|2007/08 Maglia calcio Manchester United 2007-08 away uomo M manica lunga Ronal
    "/itm/800999458591",  # 2026-12-31 rejected eBay IT manutd|away|2010 Maglia calcio uomo Nike Manchester United 2010 2012 away taglia XL bia
    "/itm/168691541050",  # 2026-12-31 rejected eBay IT manutd|away|1990 Adidas Manchester United Jersey 1990 Away Reissue Soccer Size M Men’s 
    "/itm/117471785328",  # 2026-12-31 rejected eBay IT manutd|third|2008/09 MANCHESTER UNITED Maglia Third Shirt 2008 - 09 Champions RONALDO 7 Soc
    "/itm/117477016804",  # 2026-12-31 rejected eBay IT manutd|third|2007/08 Maglia MANCHESTER UNITED ROONEY 10 Third 2007-2008 Premier Soccer Jers
    "/itm/237233581287",  # 2026-12-31 rejected eBay IT manutd|third|2015/16 Manchester United Rooney #10 2015/16 Retro Third Soccer Jersey Men's S
    "/itm/388565057216",  # 2026-12-31 rejected eBay IT manutd|third|2014 Manchester United Nike Jersey 2014 third Alternate Away  football socc
    "/itm/820158654874",  # 2026-12-31 rejected eBay IT barcelona|home|2012/13 Maglia calcio manica lunga FC Barcelona 2012/2013 Home - MESSI #10
    "/itm/227610203436",  # 2026-12-31 rejected eBay IT barcelona|home|2023/24 2023-24 FC Barcelona Home Player Edition Soccer Jersey Football Shirt 
    "/itm/168182675586",  # 2026-12-31 rejected eBay IT barcelona|home|2020/21 Maglia calcio Nike FC Barcelona 2020/21 Home Stadium De Jong #21 tagli
    "/itm/206572355733",  # 2026-12-31 rejected eBay IT barcelona|home|2024/25 Maglia Barcelona Raphina #11 24/25 Home versione giocatore europea 2XL
    "/itm/960187868676",  # 2026-12-31 rejected eBay IT barcelona|home|2010/11 Fc Barcelona 2010/2011 Champions League Home jersey Messi #10
    "/itm/407082292439",  # 2026-12-31 rejected eBay IT barcelona|away|2020/21 Maglia calcio FC Barcelona 2020/2021 maglia calcio away nera - Messi #
    "/itm/318753282991",  # 2026-12-31 rejected eBay IT barcelona|away|2024/25 RARE FC Barcelona 2024/25 Away Soccer Jersey LAMINE YAMAL Kit mens Siz
    "/itm/376987688032",  # 2026-12-31 rejected eBay IT barcelona|away|2019/20 Maglia calcio Nike FC Barcelona away Senyera 2019 2020 Lionel Messi XL
    "/itm/860113318244",  # 2026-12-31 rejected eBay IT barcelona|away|2011/12 Nike Lionel Messi FC Barcelona 2011-2012 Away Soccer Jersey Black Size
    "/itm/117047063768",  # 2026-12-31 rejected eBay IT barcelona|away|2023/24 2023/24 NIKE FC BARCELONA UCL #8 PEDRI STADIUM AWAY SOCCER JERSEY DX26
    "/itm/267825793498",  # 2026-12-31 rejected eBay IT barcelona|away|2008/09 Maglia calcio away 2008 2009 vintage Nike FC Barcelona Rafa Marquez #4
    "/itm/128265682487",  # 2026-12-31 rejected eBay IT barcelona|third|2014/15 Messi FC Barcelona UCL 2014/15 third jersey. Size M. New with tags
    "/itm/900208223559",  # 2026-12-31 rejected eBay IT barcelona|third|2019/20 FC Barcelona 19/20 Third Nike Vaporknit Soccer Jersey Size M NWT AR934
    "/itm/960316998868",  # 2026-12-31 rejected eBay IT barcelona|third|2013/14 2013/14 Barcelona Third Jersey #10 Messi Small Soccer La Liga Black 3r
    "/itm/406823345844",  # 2026-12-31 rejected eBay IT barcelona|third|2023 2023 Nike Barcelona Third Soccer Jersey Robert Lewandowski Men M Polan
    "/itm/156574835300",  # 2026-12-31 rejected eBay IT barcelona|third|2017/18 2017/18 Barcelona Third Jersey #10 Messi XL Nike Soccer Football 3rd K
    "/itm/800867706776",  # 2026-12-31 rejected eBay IT liverpool|home|1995/96 LIVERPOOL 1995/1996 HOME RETRO SOCCER JERSEY FOOTBALL SHIRT Sz. M ( NE
    "/itm/407162188994",  # 2026-12-31 rejected eBay IT liverpool|home|2022 Maglia calcio Puma Senegal Home 2022 Sadio Mane Uomo S Africa Bayern L
    "/itm/398262201138",  # 2026-12-31 rejected eBay IT liverpool|home|2016/17 New Balance Liverpool LFC Soccer Jersey Mens Small #11 Firmino 2016/17
    "/itm/147750707153",  # 2026-12-31 rejected eBay IT liverpool|away|1995/96 NWT adidas Originals Liverpool FC 1995-96 Away Retro Jersey Mens Mediu
    "/itm/116736339045",  # 2026-12-31 rejected eBay IT liverpool|away|2019/20 2019/20 NEW BALANCE LIVERPOOL #66 ALEXANDER ARNOLD AWAY SOCCER JERSEY 
    "/itm/117363614787",  # 2026-12-31 rejected eBay IT liverpool|away|2017/18 2017/18 NEW BALANCE LIVERPOOL #11 M.SALAH AWAY SOCCER JERSEY MT730015 
    "/itm/116592357617",  # 2026-12-31 rejected eBay IT liverpool|away|2015/16 2015/16 Liverpool New Balance #8 GERRARD Away Football Soccer Shirt Je
    "/itm/206770307577",  # 2026-12-31 rejected eBay IT liverpool|third|2008/09 Liverpool Third football shirt 2008 2009 Jersey Carragher Soccer Adida
    "/itm/257900869102",  # 2026-12-31 rejected eBay IT liverpool|third|2007/08 Adidas Liverpool FC 2007-2008 Third Soccer Jersey Men's L Carlsberg 69
    "/itm/960154923392",  # 2026-12-31 rejected eBay IT liverpool|third|2024/25 Liverpool FC Jersey Mens Small Sea Green Adidas Third Authentic Kit 24
    "/itm/198397783645",  # 2026-12-31 rejected eBay IT liverpool|third|2022/23 NWT NIKE Liverpool FC 2022/2023 Third Jersey DM1835-377 Men’s Large
    "/itm/257898181794",  # 2026-12-31 rejected eBay IT bayern|home|2012/13 Bayern Munich 2012/2013 Home Adidas Football Shirt Soccer Jersey 7 Rib
    "/itm/117377634431",  # 2026-12-31 rejected eBay IT bayern|away|2015/16 Maglia calcio away 2015/16 Adidas Bayern Monaco #25 MULLER UCL AH4790
    "/itm/127176637206",  # 2026-12-31 rejected eBay IT bayern|away|2021/22 Bayern Munich 2021-2022 Away Player Issue Soccer Jersey Football Kit S
    "/itm/297994470932",  # 2026-12-31 rejected eBay IT bayern|away|2013/14 Adidas Football Shirt Bayern Munich Away Soccer jersey 2013 2014, Boy`
    "/itm/960063989820",  # 2026-12-31 rejected eBay IT psg|third|2024/25 2024/25 PSG Third Jersey #10 O. Dembele Large Jordan Paris Saint-Germa
    "/itm/406823552105",  # 2026-12-31 rejected eBay IT psg|third|2023 2023 Nike Paris Saint Germain Third Soccer Jersey Kylian Mbappe Men L 
    "/itm/960300319574",  # 2026-12-31 rejected eBay IT juventus|home|2018/19 2018/19 Juventus Home Jersey #7 Ronaldo 2XL adidas Soccer Cygames CR7 
    "/itm/306799217080",  # 2026-12-31 rejected eBay IT juventus|home|2024 LEHMANN JUVENTUS JERSEY HOME FOOTBALL SOCCER SHIRT 2024 ADIDAS MEN sz 
    "/itm/405110165541",  # 2026-12-31 rejected eBay IT juventus|home|2023 2023 Adidas Juventus Home Soccer Jersey Leonardo Bonucci Men L Italy S
    "/itm/117548089284",  # 2026-12-31 rejected eBay IT juventus|away|2015/16 Maglia JUVENTUS 2015-16 Away Shirt BONUCCI 19 Pink Soccer Jersey Buffo
    "/itm/336967233048",  # 2026-12-31 rejected eBay IT juventus|away|2009/10 Nike Juventus 2009 2010 Away Soccer Jersey Futbol Shirt 354297-070 Men
    "/itm/405688824990",  # 2026-12-31 rejected eBay IT juventus|away|2024 Maglia Calcio 2024 Adidas Juventus Away Dusan Vlahovic Uomo S Serbia S
    "/itm/800878765405",  # 2026-12-31 rejected eBay IT juventus|away|1995/96 New Retro Juventus 1995 1996 Away Official Replica Football Shirt Socc
    "/itm/227616041749",  # 2026-12-31 rejected eBay IT juventus|third|2022/23 Angel Di Maria Juventus 2022/23 Adidas Third Soccer Jersey NEW HR5639 
    "/itm/326280500483",  # 2026-12-31 rejected eBay IT juventus|third|1995/96 Juventus 1995-96 third jersey vintage soccer Sony kappa
    "/itm/405524178731",  # 2026-12-31 rejected eBay IT juventus|third|2022 2022 Adidas Juventus Third Soccer Jersey Cristiano Ronaldo Men L Portu
    "/itm/316131086162",  # 2026-12-31 rejected eBay IT juventus|third|2024 Juventus Jersey Third 2024 Football Soccer Shirt Adidas Maglia Men Siz
    "/itm/124491651745",  # 2026-12-31 rejected eBay IT juventus|third|2017/18 Adidas D Costa Juventus Jersey 2017 2018 Third Small AZ8711 Soccer Foo
    "/itm/177143141431",  # 2026-12-31 rejected eBay IT juventus|third|2015/16 Juventus 2015/16 Third Jersey – Adidas S12849 – Size XL – BNWT – Black
    "/itm/860219497375",  # 2026-12-31 rejected eBay IT riverplate|home|2020/21 MAGLIA RIVER PLATE 20-21 Home AeroReady Shirt versione tifoso NUOVA CO
    "/itm/405526753498",  # 2026-12-31 rejected eBay IT riverplate|home|2023 2023 Adidas River Plate Home Soccer Jersey  Miguel Borja Men M Colombi
    "/itm/404693753421",  # 2026-12-31 rejected eBay IT riverplate|home|2022 2022 Adidas River Plate Home Soccer Jersey Ignacio Fernandez Men S Arg
    "/itm/820219787540",  # 2026-12-31 rejected eBay IT riverplate|home|2006/07 Multi Autographed Authentic Adidas River Plate Home Jersey 06/07. Men’
    "/itm/128242474208",  # 2026-12-31 rejected eBay IT riverplate|home|2024 MAGLIA HOME RIVER PLATE 2024 Taglia -L- AEROREADY EDIZIONE SPECIALE.
    "/itm/860219505830",  # 2026-12-31 rejected eBay IT riverplate|away|2020/21 MAGLIA RIVER PLATE 2020-21 versione tifoso AeroReady maglia away NUOVA
    "/itm/236676386439",  # 2026-12-31 rejected eBay IT riverplate|away|1994 River Plate 1994 Away Mens Jersey LS
    "/itm/405656826639",  # 2026-12-31 rejected eBay IT riverplate|third|2024 2024 Adidas River Plate Third Soccer Jersey  Miguel Borja Men XL Colom
    "/itm/188849536399",  # 2026-12-31 rejected eBay IT chelsea|home|2011 Kit Maniche Lunghe Chelsea FC 2011 Home Blu - Maglia Didier Drogba #11
    "/itm/960230423316",  # 2026-12-31 rejected eBay IT chelsea|home|2001/03 2001-03 Vinatge Chelsea UMBRO Home Football Soccer Jersey Size L/XL MI
    "/itm/197267343993",  # 2026-12-31 rejected eBay IT chelsea|home|2023/24 Nuova maglia calcio Nike 23/24 Chelsea Home Adv Kit numero giocatore #
    "/itm/168370075115",  # 2026-12-31 rejected eBay IT chelsea|home|2006/08 Original Vintage CHELSEA FC 2006-2008 Home Soccer Jersey🌟BNWT🌟⚽Size L⚽
    "/itm/117570640410",  # 2026-12-31 rejected eBay IT chelsea|home|2017 Chelsea Soccer Jersey (Retro) - 2017 Home Kante 7 - Men's XL (NWT)
    "/itm/860090702964",  # 2026-12-31 rejected eBay IT chelsea|away|1995/97 Maglia calcio retro Chelsea FC Away 1995-97 giallo blu Umbro Coors jer
    "/itm/860090268613",  # 2026-12-31 rejected eBay IT chelsea|away|2003/05 Maglia calcio Chelsea FC Away 2003-2005 bianca manica lunga Umbro retr
    "/itm/800994957151",  # 2026-12-31 rejected eBay IT chelsea|away|2016/17 Maglia calcio manica lunga uomo Adidas Chelsea 2016/17 away 
    "/itm/406999224059",  # 2026-12-31 rejected eBay IT chelsea|away|2024 2024 Nike Chelsea Away Soccer Jersey Cole Palmer Men M London England 
    "/itm/880193632981",  # 2026-12-31 rejected eBay IT chelsea|third|2023/24 Nike Chelsea FC 23/24 Third Kit Men Soccer Jersey Green/Black Size L 7
    "/itm/960169118365",  # 2026-12-31 rejected eBay IT chelsea|third|2011/12 2011/12 Chelsea Third Jersey #11 Drogba Medium adidas Champions League
    "/itm/960133888396",  # 2026-12-31 rejected eBay IT chelsea|third|2010/11 2010/11 Chelsea Third Jersey #11 Drogba Large adidas Premier League 3r
    "/itm/920251915709",  # 2026-12-31 rejected eBay IT arsenal|home|1992/94 ARSENAL HOME 1992 - 1994 REISSUE FOOTBALL SHIRT SOCCER JERSEY ADIDAS S
    "/itm/318458192698",  # 2026-12-31 rejected eBay IT arsenal|home|2020/21 ARSENAL LONDON SAKA 2020/2021 FOOTBALL SHIRT JERSEY HOME ADIDAS ORIGIN
    "/itm/404573410070",  # 2026-12-31 rejected eBay IT arsenal|home|2023 Maglia calcio Adidas Arsenal Home 2023 uomo S Gabriel Jesus EPL Londra
    "/itm/117495352418",  # 2026-12-31 rejected eBay IT arsenal|away|2000/01 Maglia ARSENAL BERGKAMP 10 AWAY 2000-2001 Premier League Soccer Jersey
    "/itm/940014538660",  # 2026-12-31 rejected eBay IT arsenal|away|2001/02 Arsenal Retro 01/02 Away Soccer Jersey Size L Dennis Bergkamp
    "/itm/128192868222",  # 2026-12-31 rejected eBay IT arsenal|away|2005/06 Arsenal 2005/06 Thierry Henry #14 Highbury Retro Soccer Jersey Away Sh
    "/itm/158216316045",  # 2026-12-31 rejected eBay IT arsenal|away|2021/22 Maglia Arsenal Away 2021/22 #14 Aubameyang Medium adidas calcio kit ma
    "/itm/880249789751",  # 2026-12-31 rejected eBay IT astonvilla|away|2007 Gabriel Agbonlahor #11 Aston Villa 2007 nike away jersey Signed Size X
    "/itm/820384271156",  # 2026-12-31 rejected eBay IT bournemouth|away|2023/24 Maglia calcio away AFC Bournemouth 2023-24 Soto #24 taglia S blu umbro
    "/itm/155809007092",  # 2026-12-31 rejected eBay IT brentford|home|2024/25 Brentford FC Home Football Soccer Shirt Jersey 24/25, BNWT
    "/itm/298532803457",  # 2026-12-31 rejected eBay ES caboverde|home Camiseta de fútbol camiseta local y visitante de Cabo Verde 2026/2027
    "/itm/267759817185",  # 2026-12-31 rejected eBay ES caboverde|goalkeeper NWT Cape Verde 2026 Yellow Goalkeeper Jersey “Vozinha 1” (Large)
    "/itm/377601644030",  # 2026-12-31 rejected eBay ES brasil|third Camiseta de Fútbol Flamengo Brasil Adidas Originales 2026/27 Tercera A
    "/itm/117560922860",  # 2026-12-31 rejected eBay ES espana|away Camiseta de Fútbol España 2026-27 Visitante 2 Estrellas FIFA Mundial C
    "/itm/327326608473",  # 2026-12-31 rejected eBay ES espana|home Camiseta deportiva y corta de fútbol local de España Lamine Yamal #19 
    "/itm/114736256136",  # 2026-12-31 rejected eBay ES inglaterra|away Camiseta de fútbol visitante Nike juvenil unisex de la selección nacio
    "/itm/407466384923",  # 2026-12-31 rejected eBay ES portugal|home Youth PUMA Portugal 2026 Home Jersey - Cristiano Ronaldo #7 (Youth Siz
    "/itm/146641074044",  # 2026-12-31 rejected eBay ES jordania|away|2022/23 Camiseta de fútbol visitante Nike Air Jordan Paris Saint G 2022/23 DJ7
    "/itm/237287733959",  # 2026-12-31 rejected eBay ES indonesia|away|2021 Reds Naga Emas Asri 2021 Away Soccer Jersey Mens XXL Indonesia Liga 3 
    "/itm/196852626165",  # 2026-12-31 rejected eBay ES tailandia|home|1984 Tailandia 1984 local retro camiseta de fútbol local M/L/XL
    "/itm/158086715650",  # 2026-12-31 rejected eBay ES argentina|home|2010 2010 Argentina Home Jersey #10 Messi XL adidas World Cup Soccer Vintag
    "/itm/900201342035",  # 2026-12-31 rejected eBay ES argentina|away|2022 Argentina Away Adidas World Cup 2022 Soccer Jersey Shirt 2XL - Messi #
    "/itm/840144155323",  # 2026-12-31 rejected eBay ES argentina|away|2006/07 Argentina 2006/2007 Away Authentic Adidas Messi #10 Debut Soccer Jerse
    "/itm/167710982632",  # 2026-12-31 rejected eBay ES argentina|away|2024/25 Camiseta de fútbol para hombre azul 2024-2025 Argentina auténtica visi
    "/itm/377676513262",  # 2026-12-31 rejected eBay ES brasil|home|2004/06 Camiseta de fútbol local de la Selección de Brasil 2004-2006 de RONALD
    "/itm/860254055418",  # 2026-12-31 rejected eBay ES brasil|home|2002 Brazil #9 Ronaldo - Yellow Home Retro Jersey 2002 World Cup
    "/itm/206373323196",  # 2026-12-31 rejected eBay ES brasil|home|1998 Camiseta de fútbol retro de manga corta amarilla y verde local de Rona
    "/itm/318487503429",  # 2026-12-31 rejected eBay ES brasil|home|2000/01 Camiseta local Brasil 2000/01 #7 Ronaldinho mediana NIKE fútbol vintag
    "/itm/860265818983",  # 2026-12-31 rejected eBay ES brasil|home|2004 Ronaldinho - #10 Brazil National Team - Home Jersey 2004 - Canarinha
    "/itm/158216298154",  # 2026-12-31 rejected eBay ES brasil|away|2000/01 Camiseta Brasil Visitante 2000/01 #7 Ronaldinho Mediana Nike Fútbol Ol
    "/itm/206770450823",  # 2026-12-31 rejected eBay ES brasil|away|2004 Nike 2004 2006 Brazil Ronaldinho Authentic Soccer Jersey Kit Away BNWT
    "/itm/168563414215",  # 2026-12-31 rejected eBay ES brasil|away|2002 Camiseta de fútbol visitante MyJersey Brasil Ronaldinho #11 2002 azul 
    "/itm/377606793144",  # 2026-12-31 rejected eBay ES brasil|third|2021/22 Camiseta de fútbol Red Bull Bragantino Brasil - Nike 2021/2022 tercera
    "/itm/176444673080",  # 2026-12-31 rejected eBay ES espana|home|1996 Camiseta de fútbol Adidas España 1996 local para hombre roja audaz aju
    "/itm/158210647855",  # 2026-12-31 rejected eBay ES espana|home|2006 Camiseta de fútbol Alonso #14 España 2006 mediana retro local roja M X
    "/itm/960304365240",  # 2026-12-31 rejected eBay ES espana|home|2002 Camiseta de fútbol Raúl #10 XL España 2002 retro local X grande roja
    "/itm/128051683217",  # 2026-12-31 rejected eBay ES espana|home|1994 adidas Spain 1994 Home Jersey Retro Soccer Football Red Men’s Medium J
    "/itm/158365731335",  # 2026-12-31 rejected eBay ES espana|away|2011 Camiseta Iniesta #6 España 2011 Fútbol Grande Retro Visitante Blanca L
    "/itm/801070582061",  # 2026-12-31 rejected eBay ES espana|away|2018 Adidas Spain National Team 2018 Iniesta (6) White Away Jersey - (BR269
    "/itm/860250679536",  # 2026-12-31 rejected eBay ES francia|away|1998 France #10 Zinedine Zidane - White Away Retro Jersey 1998
    "/itm/820315330535",  # 2026-12-31 rejected eBay ES francia|away|2007/08 Adidas France Away Soccer Jersey 2007-08-Brand New with Tags-Men Size-
    "/itm/960183940237",  # 2026-12-31 rejected eBay ES francia|away|2010 Ribéry 7 Francia Camiseta Exterior Mundial 2010 Blanco/Azul M
    "/itm/960331268074",  # 2026-12-31 rejected eBay ES alemania|home|2006 Klose #11 XL 2006 Germany Home Jersey Retro White Soccer Football X La
    "/itm/960119530295",  # 2026-12-31 rejected eBay ES alemania|home|1990 Camiseta de fútbol Klinsmann #18 mediana Alemania 1990 local blanca M 
    "/itm/377433737922",  # 2026-12-31 rejected eBay ES alemania|home|1998 Brand new retro adidas Germany National Team Soccer Jersey 1998 home k
    "/itm/960368160238",  # 2026-12-31 rejected eBay ES alemania|away|2014 Muller #13 Large Retro 2014 Germany Away Jersey Black Soccer Football 
    "/itm/227545161582",  # 2026-12-31 rejected eBay ES alemania|away|2010 Camiseta de fútbol visitante Techfit Alemania 2010 camiseta de fútbol 
    "/itm/167741543376",  # 2026-12-31 rejected eBay ES alemania|away|1984 Camiseta de fútbol retro Alemania 1984 visitante para hombre
    "/itm/960066606431",  # 2026-12-31 rejected eBay ES italia|home|2000/01 Batistuta #18 Medium 2000/2001 Italy Home Jersey Soccer Football Retro
    "/itm/168280596163",  # 2026-12-31 rejected eBay ES italia|home|1990 Italy Soccer 1990 Home Retro Mens Jersey
    "/itm/960119817179",  # 2026-12-31 rejected eBay ES italia|home|2012 Camiseta de fútbol retro de fútbol retro Pirlo #21 XL 2012 Italia loca
    "/itm/266530100019",  # 2026-12-31 rejected eBay ES italia|away|2022/23 CAMISETA DE FUTBOL VISITANTE SELECCIÓN ITALIA 2022 2023 NUEVA CON ETIQ
    "/itm/960115656692",  # 2026-12-31 rejected eBay ES italia|away|1994 Camiseta deportiva de fútbol retro blanca Baggio #10 mediana 1994 Ital
    "/itm/960183473731",  # 2026-12-31 rejected eBay ES italia|away|1996/97 Del Piero #10 Medium 1996/1997 Away Retro Jersey Italy Soccer Longslee
    "/itm/960105604775",  # 2026-12-31 rejected eBay ES italia|away|1997/98 Camiseta Retro Del Piero #10 Ajuste Grande 1997/1998 Italia Fútbol Ros
    "/itm/860177793287",  # 2026-12-31 rejected eBay ES italia|away|2004/06 Camiseta de fútbol retro visitante PUMA Italia 2004/06 Francesco Totti
    "/itm/267074630779",  # 2026-12-31 rejected eBay ES italia|away|2024/25 CAMISETA DE FUTBOL VISITANTE DE LA SELECCIÓN NACIONAL DE ITALIA 2024 2
    "/itm/960248072606",  # 2026-12-31 rejected eBay ES italia|third|2006/07 Camiseta Pirlo #21 Mediana 2006/2007 Tercera Negra Retro Italia Fútbol
    "/itm/960280891031",  # 2026-12-31 rejected eBay ES inglaterra|home|2006 Camiseta de fútbol Beckham #7 grande 2006 Inglaterra retro local L
    "/itm/128089368398",  # 2026-12-31 rejected eBay ES inglaterra|home|1987/89 Camiseta de fútbol local Inglaterra pequeña 1987/1989 camiseta de fútb
    "/itm/820119311293",  # 2026-12-31 rejected eBay ES inglaterra|home|2004/05 UMBRO England Home Soccer Jersey 2004-05-Official Licensed -Brand New-
    "/itm/960289574909",  # 2026-12-31 rejected eBay ES inglaterra|home|2011/12 Camiseta retro local Lampard #8 XL 2011/2012 fútbol Inglaterra X grand
    "/itm/960270654269",  # 2026-12-31 rejected eBay ES inglaterra|home|2012/13 Camiseta retro local Lamapard #8 2012/2013 fútbol Inglaterra L azul
    "/itm/960223478112",  # 2026-12-31 rejected eBay ES inglaterra|away|1998 Camiseta de fútbol Beckham #7 ajuste grande 1998 Inglaterra roja retro
    "/itm/960274570190",  # 2026-12-31 rejected eBay ES inglaterra|away|2004/05 Camiseta retro visitante Lamapard #8 ajuste medio 2004/2005 Inglaterra
    "/itm/820148280226",  # 2026-12-31 rejected eBay ES inglaterra|away|1982 Vintage England 1982 Away Football Jersey Admiral size L
    "/itm/820243063251",  # 2026-12-31 rejected eBay ES inglaterra|away|2024 NWT England Kane #9 2024 Away Stadium Soccer Jersey Men's 2XL Red
    "/itm/820332190510",  # 2026-12-31 rejected eBay ES inglaterra|away|2004/06 2004-06 England Beckham #7 Umbro Red Away Soccer Jersey XXXL NWT Vinta
    "/itm/820150220050",  # 2026-12-31 rejected eBay ES portugal|home|2004/05 Camiseta retro Portugal 2004/2005 Ronaldo #17 Euro Final Home 
    "/itm/960320178587",  # 2026-12-31 rejected eBay ES portugal|home|2024 2024 Portugal Home Jersey #7 Ronaldo XL Nike Soccer Euro CR7 Red kit
    "/itm/128216506754",  # 2026-12-31 rejected eBay ES portugal|home|2012 Camiseta deportiva Ronaldo #7 Portugal local roja abanico/réplica Euro
    "/itm/407363139340",  # 2026-12-31 rejected eBay ES portugal|home|2016 Portugal 2016 Ronaldo #7 Red Home Long Sleeve Final Soccer Jersey
    "/itm/257156239910",  # 2026-12-31 rejected eBay ES portugal|away|2024/25 Portugal 2024/2025 Deco Away Soccer Jersey Size M
    "/itm/960246335090",  # 2026-12-31 rejected eBay ES portugal|away|2018/19 Camiseta visitante Portugal 2018/19 #7 Ronaldo grande Nike Copa Mundia
    "/itm/860116801450",  # 2026-12-31 rejected eBay ES portugal|away|2004 CRISTIANO RONALDO 2004 NO.17 PORTUGAL AWAY JERSEY - BECKETT COA
    "/itm/398048287130",  # 2026-12-31 rejected eBay FR bosnia|home 26-27 Adulte Bosnia and Herzegovina Sport Shirt Maillots domicile et e
    "/itm/236616484136",  # 2026-12-31 rejected eBay FR schalke04|third|2018/19 Maillot de football PERFECT FC Schalke 04 Third 2018-2019 (XL) Umbro
    "/itm/397503215946",  # 2026-12-31 rejected eBay DE ipswichtown|home|1997/98 BRAND NEW Authentic PUNCH Ipswich Town 1997/1998 Home Shirt Mens Mediu
    "/itm/277796889476",  # 2026-12-31 rejected eBay DE stokecity|home|2024/25 10926 MACRON STOKE CITY TRIKOT HOME RACE 24/25 KURZARM 40000179 SM26
    "/itm/940202234905",  # 2026-12-31 rejected eBay DE auxerre|away|2023/24 MACRON AJ Auxerre Auswärts-3. Trikot 23/24 Kurzarm Größe S 40003616 SM
    "/itm/365526782735",  # 2026-12-31 rejected eBay DE parmacalcio|home|1913 A 112 ERREA AC PARMA CENTENARIO 1913 2013 TRIKOT SHIRT JERSEY HOME NAV
    "/itm/366864718529",  # 2026-12-31 rejected eBay DE parmacalcio|home|2017/18 A115 ERREA 17/18 PARMA CALCIO CETILAR 1°TRIKOT HEIMTRIKOT SERIE B AON
    "/itm/276056576429",  # 2026-12-31 rejected eBay DE parmacalcio|home|2014/15 4800/625 ERREA 1' HEIMTRIKOT 2014-2015 PARMA FUSSBALL T-Shirt
    "/itm/405016777932",  # 2026-12-31 rejected eBay DE parmacalcio|home|2012/13 6024/2 ERREA TRIKOT HEIMTRIKOT 2012-2013 PARMA FUSSBALL SIGNATUR ABONN
    "/itm/405771945509",  # 2026-12-31 rejected eBay DE parmacalcio|home|2020/21 A128 ERREA AC PARMA 1^ TRIKOT RACE SHIRT HOME CETILAR OLD WILD WEST 20
    "/itm/404523518756",  # 2026-12-31 rejected eBay DE parmacalcio|home|2016/17 A24 ERREA TRIKOT RACE HOME SHIRT PARMA FUSSBALL LEGA PRO 16/17 NÜSSE 9
    "/itm/365541028021",  # 2026-12-31 rejected eBay DE parmacalcio|away|2018/19 A121 ERREA AC PARMA 2^ TRIKOT RACE SHIRT AWAY CETILAR AON 2018/2019
    "/itm/366862183685",  # 2026-12-31 rejected eBay DE parmacalcio|away|2016/17 A30 Errea Trikot Auswärts Trikot Parma Calcio Lega Pro 16/17 Lucarelli
    "/itm/405771702150",  # 2026-12-31 rejected eBay DE parmacalcio|away|2019/20 A124 ERREA AC PARMA 2^ AUSWÄRTSTRIKOT CETILAR TRIKOT 2019/20 SERIE A
    "/itm/277025984609",  # 2026-12-31 rejected eBay DE parmacalcio|away|1913 A 113 ERREA AC PARMA CENTENARIO 1913 2013 TRIKOT SHIRT JERSEY AWAY NAV
    "/itm/277040076085",  # 2026-12-31 rejected eBay DE parmacalcio|away|2021/22 A125 ERREA AC PARMA 2^ TRIKOT RACE SHIRT AWAY CETILAR SHIRT 2021/22 SE
    "/itm/940175693941",  # 2026-12-31 rejected eBay DE parmacalcio|away|2017/18 Erreà A133 17/18 Parma Calcio 3. Auswärts Trikot Kurzarm Herren M
    "/itm/168654819175",  # 2026-12-31 rejected eBay DE parmacalcio|away|1998/99 Parma AC,FC Parma Puma Auswärts Muster Trikot 1998/99 "parmalat" Gr.L 
    "/itm/317280356097",  # 2026-12-31 rejected eBay DE parmacalcio|third|2019/20 A 103 ERREA PARMA 19/20 CALCIO CETILAR 3' MAGLIA MAGLIETTA SHIRT TRIKO
    "/itm/188987080206",  # 2026-12-31 rejected eBay GB newcastle|home|1997/99 Score Draw (reedicion)
    "/itm/188453272653",  # 2027-01-01 rejected eBay intermilan|goalkeeper NWT Nike Inter Milan 2026 Stadium Goalkeeper Jersey MEDIUM
    "/itm/820282538613",  # 2027-01-01 rejected eBay acmilan|training JERSEY AC Milan Mens 26 Training Black
    "/itm/198693533003",  # 2027-01-01 rejected eBay acmilan|home NWT New AC Milan PUMA Red & Black Home Jersey Youth L 8827
    "/itm/256834664868",  # 2027-01-01 rejected eBay acmilan|third Puma AC Milan Third Soccer Jersey Gray 775037-03 Youth Size L
    "/itm/920049101944",  # 2027-01-01 rejected eBay osasuna|home|2011/12 JAVAD NEKOUNAM JERSEY 2XL 2011/12 Osasuna Home #6 Retro Vintage Kit
    "/itm/920075097535",  # 2027-01-01 rejected eBay osasuna|away|2011/12 MASOUD SHOJAEI JERSEY LARGE with Defects 2011/12 Osasuna Away #6 Retro
    "/itm/820212240622",  # 2027-01-01 rejected eBay intermilan|home|2014/15 Inter Milan 2014-15 Home Jersey Icardi #9 Kit - M *BWNT*
    "/itm/168898525197",  # 2027-01-01 rejected eBay intermilan|away|2007/08 NEW Nike Zlatan Ibrahimovic #8 Inter Milan 2007-08 Away Soccer Jersey 
    "/itm/900046218148",  # 2027-01-01 rejected eBay intermilan|away|1995/96 Inter Milan 1995 1996 Away Retro Classic Soccer Jersey Size Large
    "/itm/168839826312",  # 2027-01-01 rejected eBay acmilan|home|2007 Maldini #3 AC Milan 06/2007 Home Jersey Retro Shirt Collection - Mens 
    "/itm/840227164984",  # 2027-01-01 rejected eBay acmilan|home|2010/11 2010-11 AC Milan Home Alexandre Pato Soccer Jersey Size XL
    "/itm/307361311140",  # 2027-01-01 rejected eBay acmilan|home|2009 AC Milan Ronaldinho #80 2009–10 Vintage Home Jersey, Replica Adidas Cl
    "/itm/920287772066",  # 2027-01-01 rejected eBay acmilan|away|2013/14 Kaka #22 Large L 2013/2014 Away Retro Jersey Italy Soccer Gold Kaká Ac
    "/itm/960367648464",  # 2027-01-01 rejected eBay acmilan|away|2014/15 adidas AC Milan Abate #20 Soccer Jersey XL White/Red Serie A 14-15 awa
    "/itm/158158578845",  # 2027-01-01 rejected eBay acmilan|away|2019/20 2019/20 AC Milan Away Jersey #17 R. LEAO Medium Puma ROSSONERI Soccer 
    "/itm/117326801150",  # 2027-01-01 rejected eBay acmilan|away|1996/97 MILAN Away Shirt 1996/97 MALDINI 3 Football Soccer Jersey Weah Savicev
    "/itm/128024942670",  # 2027-01-01 rejected eBay acmilan|away|2007 Vintage AC Milan Kaka 22 Jersey 2007 Champions League Final Away Shirt
    "/itm/960197924962",  # 2027-01-01 rejected eBay acmilan|third|2019/20 2019/20 AC Milan Third Jersey #21 Ibrahimovic Small Puma Soccer 3rd Bl
    "/itm/168701996127",  # 2027-01-01 rejected eBay napoli|home|1990/91 Men Napoli Home Jersey 90-91 Retro LS
    "/itm/920301607728",  # 2027-01-01 rejected eBay napoli|home|2021/22 EA7 Emporio Armani SSC Napoli 21/22 Home Soccer Jersey Men's Medium NW
    "/itm/287016899715",  # 2027-01-01 rejected eBay napoli|home|1998/99 Men's Napoli Home Jersey 1998- 99 Retro LS
    "/itm/801054619708",  # 2027-01-01 rejected eBay napoli|home|2015/16 Napoli 2015-16 Home Higuain #9 Jersey Mens XL Kappa Kombat NWT Vintage
    "/itm/860066953966",  # 2027-01-01 rejected eBay napoli|home|2016/17 SSC Napoli Home Jersey Player Version Champions League 2016 2017 UCL X
    "/itm/900201342070",  # 2027-01-01 rejected eBay napoli|home|2024/25 Italy Adidas Home Soccer Jersey Shirt 24/25 #4 Alessandro Buongiorno X
    "/itm/206052557027",  # 2027-01-01 rejected eBay napoli|away|1998/99 Men's Napoli Away Jersey 1998- 99 Retro LS
    "/itm/278211016136",  # 2027-01-01 rejected eBay napoli|away|1991 NAPOLI - OFFICIAL NR AWAY JERSEY 1991 - Made in 2026 - ASK FOR AVAILAB
    "/itm/227214974148",  # 2027-01-01 rejected eBay napoli|third|2021/22 SSC Napoli 2021/22 3rd Shirt Insigne #24 EA7 Third Soccer Jersey BNWT 
    "/itm/407459890116",  # 2027-01-01 rejected eBay napoli|third|2024/25 SSC Napoli 2024/25 Third Shirt Japan Samurai EA7 New With Tags
    "/itm/377772002080",  # 2027-01-01 rejected eBay roma|home|1998/99 Retro AS ROMA Home Soccer Jersey 1998/1999 TOTTI #10
    "/itm/860166307544",  # 2027-01-01 rejected eBay roma|home|2001/02 AS Roma 2001-02 Home Kappa Retro Soccer Jersey FRANCESCO TOTTI #10 XXL
    "/itm/960331461242",  # 2027-01-01 rejected eBay roma|home|1983/84 Unofficial Remake AS Roma 1983-84 Home Kit Jersey Maglia Size M Patric
    "/itm/960331445317",  # 2027-01-01 rejected eBay roma|away|1990/91 BNWT Unofficial Remake Retro AS Roma 1990-1991 Away Kit Jersey Maglia 
    "/itm/960316978299",  # 2027-01-01 rejected eBay roma|third|2021/22 2021/22 AS Roma Third Jersey #9 Abraham Large New Balance Soccer 3rd K
    "/itm/366858316403",  # 2027-01-01 rejected eBay roma|third|2005/06 AS ROMA 2005/2006 ORANGE THIRD SHIRT #10 TOTTI
    "/itm/158158991144",  # 2027-01-01 rejected eBay roma|third|2010/11 2010-11 AS Roma Third Name Set Soccer Jersey Heat Transfer Choose Play
    "/itm/167741543427",  # 2027-01-01 rejected eBay lazio|away|1992 Jersey Lazio Away 1992 Retro Soccer Mens
    "/itm/237175877207",  # 2027-01-01 rejected eBay lazio|away|2001/02 2001-02 Puma S.S. Lazio Away Jersey Hernan Crespo #10 Size M
    "/itm/920096740640",  # 2027-01-01 rejected eBay fiorentina|home|1992/93 1992-1993 Fiorentina Player Issue Home Shirt #16 Long Sleeve Purple Si
    "/itm/396106622886",  # 2027-01-01 rejected eBay fiorentina|home|2024/25 Fiorentina Kombat Pro Home Jersey 24/25 
    "/itm/860210964366",  # 2027-01-01 rejected eBay fiorentina|home|1998 Fiorentina 1998 Home Retro Soccer Jersey
    "/itm/920096676866",  # 2027-01-01 rejected eBay fiorentina|away|1992/93 1992-1993  Fiorentina Jersey Away Lotto White Size L
    "/itm/117168517078",  # 2027-01-01 rejected eBay fiorentina|third|1995/96 Fiorentina Third Shirt 1995/96 Batistuta 9 Soccer Jersey
    "/itm/900183209243",  # 2027-01-01 rejected eBay fiorentina|third|2015/16 ACF Fiorentina 15/16 Third LS Pro Soccer Jersey Shirt Le Coq Sportif 2
    "/itm/138038752609",  # 2027-01-01 rejected eBay udinese|home|2010/11 Vintage UDINESE Legea CHRISTMAS 2010 2011 home football shirt Jersey X
    "/itm/801100621672",  # 2027-01-01 rejected eBay dortmund|home|1996 Borussia Dortmund 1996 Nike Home Soccer Jersey Men's Sz S
    "/itm/366887463727",  # 2027-01-01 rejected eBay dortmund|home|2011/12 2011-12 Borussia Dortmund Home Shirt M. Gotze #11 S - XL
    "/itm/128249578413",  # 2027-01-01 rejected eBay IT everton|third Everton Men's Pro Third Shirt 2025/26 Grealish #18 Castore Soccer Jers
    "/itm/267858014820",  # 2027-01-01 rejected eBay IT nottinghamforest|home Maglia Home Nottingham Forest 26/27 Nuova con etichette "Gibbs-White 1
    "/itm/880236830175",  # 2027-01-01 rejected eBay IT tottenham|away Nike Tottenham Hotspur 2026/27 Maddison Away Multi Color jersey Large
    "/itm/257888313732",  # 2027-01-01 rejected eBay IT westham|away Maglia calcio West Ham 25/26 away donna taglia 20 maglia calcio ecrù M
    "/itm/900196342522",  # 2027-01-01 rejected eBay IT realbetis|away Real Betis RBB 25/26 Hummel Away Soccer Football Jersey Shirt NWT EU X
    "/itm/366782920907",  # 2027-01-01 rejected eBay IT everton|home|2024 Charly Everton de Vina del Mar 2024 Home Jersey Navy Pink Chile New
    "/itm/158264613828",  # 2027-01-01 rejected eBay IT everton|third|2019/20 2019/20 Everton Third Jersey #7 Richarlison Small Umbro Long Sleeve 3r
    "/itm/198798638866",  # 2027-01-01 rejected eBay IT leeds|away|2021/22 NWT Leeds United Adidas Jersey Mens XL Blue Aeroready 2021-22 Away Soc
    "/itm/146321499356",  # 2027-01-01 rejected eBay IT leeds|away|2022/23 Rare Leeds United 2022-2023 Away Football Jersey Size 3XL Mens Adidas
    "/itm/801023801845",  # 2027-01-01 rejected eBay IT mancity|third|2019/20 Manchester City 2019-20 Third De Bruyne 17 Jersey XL NWT Puma EPL Full
    "/itm/406832930071",  # 2027-01-01 rejected eBay IT mancity|third|2023 2023 Puma Manchester City Third Soccer Jersey Erling Haaland Men S Nor
    "/itm/187303339851",  # 2027-01-01 rejected eBay IT newcastle|home|2021/22 Castore Newcastle United 21/22 Home Jersey - 3XL
    "/itm/128179579376",  # 2027-01-01 rejected eBay IT newcastle|away|2023/24 Newcastle United 2023/24 Away Castore Soccer Jersey Ladies UK 12 New
    "/itm/406830311595",  # 2027-01-01 rejected eBay IT newcastle|third|2023/24 Newcastle United FC Castore Third Soccer Jersey Shirt Kit NWT NUFC 23/
    "/itm/197149299992",  # 2027-01-01 rejected eBay IT sunderland|home|2004/05 MAGLIA SUNDERLAND HOME DIADORA MANICA LUNGA 2004/05 NUOVA CON ETICHETT
    "/itm/960283961975",  # 2027-01-01 rejected eBay IT tottenham|home|2019/20 Maglia Tottenham Hotspur 2019/20 Home Uomo XL Maglia Calcio Bianca Per
    "/itm/116731168930",  # 2027-01-01 rejected eBay IT tottenham|away|2020/21 2020/21 NIKE TOTTENHAM HOTSPUR UCL # SON AWAY SOCCER JERSEY CK7831-720
    "/itm/116737777225",  # 2027-01-01 rejected eBay IT tottenham|away|2023/24 2023/24 Nike Tottenham Hotspur  #7 H M SON  Stadium Away Soccer Jersey
    "/itm/295036540957",  # 2027-01-01 rejected eBay IT tottenham|third|2021/22 Tottenham Third Jersey Jersey Shirt 2021/2022 Nike Son #7 S-2XL New wi
    "/itm/177136254464",  # 2027-01-01 rejected eBay IT westham|home|2024/25 Maglia calcio WEST HAM UTD Umbro Home LS 2024-2025 nuova uomo jersey n
    "/itm/172014141905",  # 2027-01-01 rejected eBay IT westham|away|2014/15 MAGLIA MAGLIA CALCIO ADIDAS MANICA LUNGA E CORTA WEST HAM 2014/15 AWAY
    "/itm/388486659269",  # 2027-01-01 rejected eBay IT wolves|home|2023/24 Wolverhampton Wanderers Castore LS maglia home 23-24 nuova uomo LSWolv
    "/itm/407452520473",  # 2027-01-01 rejected eBay IT atleticomadrid|away|2005/06 Maglia ATLETICO MADRID 2005/06 #11 MAXI La Liga Exterior (M)
    "/itm/178059200307",  # 2027-01-01 rejected eBay IT athleticbilbao|home|2024/25 Maglia calcio ATHLETIC Bilbao Castore Home 2024-25 nuova uomo M XXL
    "/itm/900201344567",  # 2027-01-01 rejected eBay IT realbetis|third|2024/25 Real Betis Balompie 24/25 Hummel Third Soccer Jersey EU 2XL US XL NWT 
    "/itm/168366569021",  # 2027-01-01 rejected eBay IT valencia|away|2005/06 ⚽Original Vintage VALENCIA 2005-2006 Away Soccer Jersey🌟BNWT🌟 ⚽Size S 
    "/itm/900196336065",  # 2027-01-01 rejected eBay IT sevilla|away|2022/23 Sevilla FC Castore Away Jersey Shirt Kit XXL 2XL NWT 22/23 Navas #16 S
    "/itm/178518141027",  # 2027-01-01 rejected eBay ES boca|home JERSEY Boca Juniors Hombre 26 Edición Réplica Home
    "/itm/920305001502",  # 2027-01-01 rejected eBay ES barcelona|training Barcelona 2026 Away Training Jersey - Men XL
    "/itm/267885350204",  # 2027-01-01 rejected eBay ES como|home NEW Como 1907 25/26 Home Jersey “Nico Paz 10” (Medium)
    "/itm/267858017890",  # 2027-01-01 rejected eBay ES brentford|home Camiseta local Brentford 26/27 “Thiago 9” (XL) NUEVA CON ETIQUETAS
    "/itm/267858020862",  # 2027-01-01 rejected eBay ES brentford|away Camiseta visitante Brentford 26/27 “Thiago 9” (XL) NUEVA CON ETIQUETAS
    "/itm/267858046081",  # 2027-01-01 rejected eBay ES brighton|home Camiseta deportiva Brighton 26/27 versión jugador local nueva con etiq
    "/itm/267858042436",  # 2027-01-01 rejected eBay ES brighton|away Camiseta deportiva Brighton 26/27 versión visitante nueva con etiqueta
    "/itm/800558177478",  # 2027-01-01 rejected eBay ES realmadrid|away Camiseta Adidas Real Madrid 2026/27 Juvenil Visitante
    "/itm/114767415720",  # 2027-01-01 rejected eBay ES manutd|home Camiseta de fútbol local Adidas unisex del Manchester United. Talla ju
    "/itm/128235671497",  # 2027-01-01 rejected eBay ES barcelona|home Camiseta deportiva juvenil Nike FC Barcelona David Villa #7 local M UN
    "/itm/358522332172",  # 2027-01-01 rejected eBay ES colombia|home|1994 Colombia Escobar 1994 home soccer jersey, futbol soccer jersey, men to
    "/itm/377780406495",  # 2027-01-01 rejected eBay ES paisesbajos|home|1988 Holanda Retro Camiseta local Campeón de Europa 1988 GULLIT #10
    "/itm/960285504302",  # 2027-01-01 rejected eBay ES paisesbajos|home|2014 Camiseta deportiva de fútbol retro Van Persie #9 2014 Holanda grande l
    "/itm/960098201534",  # 2027-01-01 rejected eBay ES paisesbajos|away|2002 Camiseta de fútbol retro V. Nistelrooy #8 2002 ajuste pequeño Países B
    "/itm/147699443679",  # 2027-01-01 rejected eBay ES croacia|home|2024 Camiseta Croacia local 2024 nueva con etiquetas “Modric10 Nation Leagu
    "/itm/940208356075",  # 2027-01-01 rejected eBay ES croacia|home|2018 Croatia Hrvatska 2018 World Cup Home Jersey Ivan Rakitić #7 – Large – 
    "/itm/900102151455",  # 2027-01-01 rejected eBay ES croacia|away|1998 Croatia 1998 Away Retro World Cup Soccer Jersey Size XL
    "/itm/184450669503",  # 2027-01-01 rejected eBay ES croacia|away|2020/21 Camiseta Nike Croacia 2020 2021 Eurocopa visitante EURO Croacia Hrvats
    "/itm/206358900312",  # 2027-01-01 rejected eBay ES realmadrid|home|2002/03 Camiseta de fútbol Ronaldo 11 Real Madrid 2002/2003 Centenario UCL loc
    "/itm/336941559908",  # 2027-01-01 rejected eBay ES boca|home|2007 Nike Boca Junirs 2007 Authenic Home Jersey
    "/itm/137160683810",  # 2027-01-01 rejected eBay ES boca|away|2012/13 Camiseta visitante Boca Juniors 2012-2013 Juan Román Riquelme
    "/itm/287787424400",  # 2027-01-01 rejected eBay ES manutd|away|2007/08 Camiseta Manchester United 2007/2008 negra manga larga visitante - Cri
    "/itm/800917282135",  # 2027-01-01 rejected eBay ES manutd|away|1991 Manchester United 2025 Reissue Away 1991 Adidas Soccer Jersey Men's Sz
    "/itm/158253553827",  # 2027-01-01 rejected eBay ES barcelona|home|2010/11 【 MESSI #10 】FC Barcelona 2010/2011 Home Jersey Soccer Football Men’s 
    "/itm/188849536401",  # 2027-01-01 rejected eBay ES barcelona|home|2014/15 Camiseta retro local Neymar #11 Barcelona 2014-2015 edición Champions 
    "/itm/287604135189",  # 2027-01-01 rejected eBay ES barcelona|away|2011/12 Camiseta negra visitante FC Barcelona 2011/2012 UEFA Champions League 
    "/itm/960328590354",  # 2027-01-01 rejected eBay ES barcelona|away|2015/16 2015/16 Barcelona Away Jersey #10 Messi Medium Nike Soccer Senyera Cat
    "/itm/960097681287",  # 2027-01-01 rejected eBay ES barcelona|away|2006/07 2006/07 Barcelona Away Jersey #10 Ronaldinho Large Nike Soccer UNICEF 
    "/itm/226970441868",  # 2027-01-01 rejected eBay ES liverpool|home|2008/09 *SIGNED* Adidas LIVERPOOL 2008/09 Home Soccer Football Jersey Kit BNWT
    "/itm/920113433068",  # 2027-01-01 rejected eBay ES liverpool|away|1995/96 Liverpool FC Adidas 1995/96 Away Blackout Soccer Jersey Retro NWT Mens
    "/itm/336769991239",  # 2027-01-01 rejected eBay ES liverpool|away|2019/20 NEW! 2019/20 LIVERPOOL FC #11 M.SALAH AWAY SOCCER JERSEY FOOTBALL SHIR
    "/itm/801040123108",  # 2027-01-01 rejected eBay ES liverpool|away|2022 New Salah Liverpool 2022 23 Away Men 3XL Football Soccer Jersey Nike D
    "/itm/168920136461",  # 2027-01-01 rejected eBay ES bayern|home|2017/18 Camiseta de fútbol Adidas Bayern Munich Home 17/18 retro - Lewandowski
    "/itm/920062494409",  # 2027-01-01 rejected eBay ES bayern|home|2005/06 Ali Karimi Jersey XL Bayern Munich 2005/06 Home #8 adidas Soccer Vinta
    "/itm/137768739046",  # 2027-01-01 rejected eBay ES juventus|home|2023/24 Camiseta local Juventus 2023-24 Adidas talla S - delgada nueva con eti
    "/itm/366864041667",  # 2027-01-01 rejected eBay ES juventus|away|2015/16 Camiseta deportiva Juventus 2015 2016 Away Paulo Dybala 21
    "/itm/366824088491",  # 2027-01-01 rejected eBay ES juventus|third|2016 Camiseta deportiva Paulo Dybala 21 2016 Juventus tercera 2015
    "/itm/820190653811",  # 2027-01-01 rejected eBay ES juventus|third|2015/16 Shirt JUVENTUS Third 2015 2016 DYBALA CHIELLINI POGBA KHEDIRA MORATA B
    "/itm/960370596652",  # 2027-01-01 rejected eBay ES riverplate|home|2001/02 01/02 River Plate Home CAVENAGHI 30 Nameset Style Heat Transfer Soccer
    "/itm/388566735600",  # 2027-01-01 rejected eBay ES chelsea|home|2019/20 Nike Chelsea FC 2019/20 Home Men's Soccer Jersey Blue
    "/itm/158240089853",  # 2027-01-01 rejected eBay ES chelsea|home|2013/14 2013/14 Chelsea Home Jersey #9 Fernando Torres 2XL adidas Soccer Premi
    "/itm/117554967797",  # 2027-01-01 rejected eBay ES arsenal|away|2001/02 Camiseta Thierry Henry Arsenal Sega 2001/2002 Visitante Retro Nueva Ta
    "/itm/158264694185",  # 2027-01-01 rejected eBay ES arsenal|away|2005/06 2005/06 Arsenal Away Jersey #14 Henry 2XL Nike Soccer Premier League h
    "/itm/358821964265",  # 2027-01-01 rejected eBay ES arsenal|third|2005/06 XL ARSENAL 2005 2006 2007 AWAY THIRD 3RD FOOTBALL SHIRT SOCCER JERSEY 
    "/itm/960040280163",  # 2027-01-01 rejected eBay FR jordania|away Jordan Maillot Brésil extérieur 2026 taille L
    "/itm/206570173411",  # 2027-01-01 rejected eBay FR jordania|third Maillot Jordan PSG Back 2 Back 2026 Champions d’Europe Third Official 
    "/itm/206773930830",  # 2027-01-01 rejected eBay FR argentina|home Adidas Argentina 2026 Messi 10 Maillot Domicile Foot Bleu Blanc Ajusté
    "/itm/940162072938",  # 2027-01-01 rejected eBay FR argentina|away MAILLOT EXTÉRIEUR ORIGINAL PERSONNALISABLE ARGENTINA 2026 - ADIDAS JM5
    "/itm/940162072878",  # 2027-01-01 rejected eBay FR argentina|goalkeeper Maillot ARGENTINA 2026 GARDIEN DE BUT ORIGINAL ADIDAS JM8323 DEMANDEZ 
    "/itm/198499876651",  # 2027-01-01 rejected eBay FR brasil|home Maillot Brazil domicile CDM 2026
    "/itm/287703854713",  # 2027-01-01 rejected eBay FR francia|home Maillot Équipe de France Domicile Nike Coupe Du Monde 2026 - S/M
    "/itm/287820790585",  # 2027-01-01 rejected eBay FR francia|away Nike Maillot Équipe de France Extérieur Dri-FIT - Coupe du monde 2026 
    "/itm/307309750883",  # 2027-01-01 rejected eBay FR francia|goalkeeper Maillot Nike France FFF Gardien MAIGNAN #16 Noir Taille L Uefa Euro 20
    "/itm/336950763406",  # 2027-01-01 rejected eBay FR francia|prematch Nike x Jacquemus - France Pre-Match Jersey Blue CDM 2026 - XL NEUF ÉTI
    "/itm/298442084485",  # 2027-01-01 rejected eBay FR inglaterra|goalkeeper Maillot de gardien de but Nike England 2026 Stadium Green IB5343-324 U
    "/itm/840164487432",  # 2027-01-01 rejected eBay FR francia|home Maillot enfant Équipe de France Nike 2026 Domicile – T. S 4-5 ans / 10
    "/itm/407298770057",  # 2027-01-01 rejected eBay FR francia|away Nike Maillot France Extérieur Dri-FIT ADV Mbappé 10 taille enfant L 14
    "/itm/366885807403",  # 2027-01-01 rejected eBay FR italia|home PUMA Italie FIGC Maillot Domicile Enfant 2880/111 744294 01
    "/itm/800757604613",  # 2027-01-01 rejected eBay FR italia|away Adidas Italie Figc Extérieur T-Shirt Officiel Football Aeroready Enfan
    "/itm/147620240592",  # 2027-01-01 rejected eBay FR jordania|away|2024/25 Jordan Maillot football Brésil extérieur 2024-2025 noir bleu jaune L h
    "/itm/227522909663",  # 2027-01-01 rejected eBay FR jordania|away|2022/23 Jordan Brésil Extérieur 2022-2023 Maillot Homme Neymar Jr 10 M manches
    "/itm/820409823701",  # 2027-01-01 rejected eBay FR mali|away|2000/01 WA Team Sport Maillot Mali Extérieur 2000-2001 L manches courtes N°1 s
    "/itm/860157042960",  # 2027-01-01 rejected eBay FR argentina|home|2006 Maillot domicile adidas Argentina 2006 Messi blanc taille Japon
    "/itm/880247956309",  # 2027-01-01 rejected eBay FR francia|home|1998/99 adidas Maillot France domicile 1998-99 Coupe du monde Zidane 10 L
    "/itm/188913914455",  # 2027-01-01 rejected eBay FR francia|home|2002/03 adidas Maillot France domicile Zidane 10 2002-2003 L manches courtes
    "/itm/860239073804",  # 2027-01-01 rejected eBay FR francia|home|2002 Maillot France 2002 Domicile Coupe du monde – Adidas – Zidane #10 – Ta
    "/itm/255462769673",  # 2027-01-01 rejected eBay FR francia|home|2018 Maillot Supporter Équipe De France Domicile Bleu 2018 Taille S / Neuf 
    "/itm/318655410422",  # 2027-01-01 rejected eBay FR francia|home|1998  🇫🇷 Maillot France 1998 Domicile – Thierry Henry #12 – Taille S
    "/itm/287587671624",  # 2027-01-01 rejected eBay FR francia|home|2024 France Maillot  Domicile 2024 Neuf avec étiquettes Taille XL.
    "/itm/407216331142",  # 2027-01-01 rejected eBay FR francia|home|2006 adidas Maillot rétro France Domicile 2006 Ribéry 22 Bleu Manches court
    "/itm/307348535106",  # 2027-01-01 rejected eBay FR francia|home|2004 Maillot ZIDANE #10 Taille XL France FFF Adidas EURO 2004 bleu Domicile
    "/itm/860239071584",  # 2027-01-01 rejected eBay FR francia|home|2008 Maillot France 2008 Domicile Euro 2008 – Adidas – Henry #12 – Taille X
    "/itm/800764539037",  # 2027-01-01 rejected eBay FR francia|home|2022/23 Nike Maillot Domicile France 2022-2023 Bleu Homme Manches courtes Tail
    "/itm/860268816393",  # 2027-01-01 rejected eBay FR francia|home|2016 Maillot France Euro 2016 Domicile Finale – Nike – Griezmann #7 – Taill
    "/itm/188913909967",  # 2027-01-01 rejected eBay FR francia|home|2000 adidas Maillot France domicile Zidane 10 avant 2000 L manches courtes 
    "/itm/860268816428",  # 2027-01-01 rejected eBay FR francia|home|2010 Maillot France 2010 Domicile Coupe du monde – Adidas – Henry #12 – Tai
    "/itm/800909446848",  # 2027-01-01 rejected eBay FR francia|away|2020/21 Nike France FFF Maillot Extérieur 2020-2021 Blanc Manches longues L N°
    "/itm/128270537213",  # 2027-01-01 rejected eBay FR francia|away|2024/25 Nike Maillot France Extérieur 2024-2025 Homme L bleu Manches courtes
    "/itm/860033956699",  # 2027-01-01 rejected eBay FR francia|away|2023/24 Nike Maillot France Extérieur 2023-2024 vert menthe Dri-FIT n°11 Olise
    "/itm/860076060234",  # 2027-01-01 rejected eBay FR francia|away|1998 adidas Maillot France Extérieur 1998 Zidane 10 manches longues taille 
    "/itm/206544170368",  # 2027-01-01 rejected eBay FR alemania|home|2012 ⚽ MAILLOT PRO ALLEMAGNE GERMANY HOME 2012 FORMOTION LARGE PODOLSKI 🇩🇪
    "/itm/206619582656",  # 2027-01-01 rejected eBay FR alemania|home|2020 ⚽ MAILLOT ALLEMAGNE GERMANY HOME 2020 2022 LARGE KLOSTERMANN 🇩🇪
    "/itm/358837982662",  # 2027-01-01 rejected eBay FR alemania|home|1994 🇩🇪 Adidas Allemagne Germany Jersey Réédition 1994 Home Retro Bringback
    "/itm/168944732196",  # 2027-01-01 rejected eBay FR italia|home|2020/21 adidas Maillot Italie Domicile 2020-2021 Homme Bleu manches courtes M 
    "/itm/366884525716",  # 2027-01-01 rejected eBay FR italia|home|2010 PUMA Italie 2010 Maillot Domicile Authentic Rouge XL XXL Match
    "/itm/960289395410",  # 2027-01-01 rejected eBay FR italia|home|1992/93 Maillot de football domicile équipe nationale d'Italie 1992/1993 #5 Di
    "/itm/168914485231",  # 2027-01-01 rejected eBay FR italia|home|2008/09 MAILLOT DE FOOTBALL DOMICILE MANTOVA ITALY 2008 2009 JOMA TAILLE XL AD
    "/itm/198687993089",  # 2027-01-01 rejected eBay FR italia|away|2024/25 adidas Maillot Italie Extérieur 2024-2025 Homme S manches courtes
    "/itm/940172093603",  # 2027-01-01 rejected eBay FR italia|away|2014 PUMA ITALIA Maillot Extérieur Coupe Du Monde 2014 Manches Courtes Blan
    "/itm/168914457143",  # 2027-01-01 rejected eBay FR inglaterra|home|2010 *NEUF AVEC ÉTIQUETTE* MAILLOT DE FOOTBALL DOMICILE HULLBRIDGE ENGLAND 
    "/itm/960289369790",  # 2027-01-01 rejected eBay FR inglaterra|home|2014/15 MAILLOT DE FOOTBALL À DOMICILE ENGLAND PLAYER ISSUE 2014/2015 SIGSWORT
    "/itm/960289366255",  # 2027-01-01 rejected eBay FR inglaterra|away|2020/21 MAILLOT DE FOOTBALL EXTÉRIEUR BARNSLEY ENGLAND 2020 2021 PUMA TAILLE L
    "/itm/168914476272",  # 2027-01-01 rejected eBay FR inglaterra|away|2017/18 Maillot de football extérieur Middlesbrough England 2017/2018 Adidas t
    "/itm/336953226146",  # 2027-01-01 rejected eBay FR inglaterra|third|1990 Score Draw - Maillot third 1990 England FA - Homme (GT96796)
    "/itm/117537201576",  # 2027-01-01 rejected eBay DE iraq|away Irak 2026/2027 Replica Away Soccer Jersey Size L  (fits like M)
    "/itm/336913085319",  # 2027-01-01 rejected eBay DE jordania|goalkeeper PSG 2026/27 3rd Goalkeeper Jersey Unique Jordan Player Issue Kit
    "/itm/960035191643",  # 2027-01-01 rejected eBay DE romania|home|1994 Romania 1994 Home and Away Jersey Men Kit Retro Shirt Hagi #10
    "/itm/168516059940",  # 2027-01-01 rejected eBay DE jordania|home|2024 Jordan Herren Frankreich Basketball Limitiert Heim Trikot 2024 Olympis
    "/itm/284796253060",  # 2027-01-01 rejected eBay DE jordania|home|1994/95 Mitchell & Ness 94-95 Chicago Bulls Michael Jordan Authentic NBA Home 
    "/itm/205991860709",  # 2027-01-01 rejected eBay DE jordania|home|1995/96 NEU | Chicago Bulls Mitchell & Ness Authentic Trikot Home Michael Jord
    "/itm/407413394068",  # 2027-01-01 rejected eBay GB arsenal|training Adidas Arsenal 2025/26 Training Top/ Jersey Long Sleeve Size M Multi C
    "/itm/227520901895",  # 2027-01-01 rejected eBay GB arsenal|prematch Arsenal Adidas 25/26 Pre Match Long Sleeve Football Shirt Jersey XL BN
    "/itm/206211040949",  # 2027-01-01 rejected eBay GB mancity|home|2018/19 usada (6/10)
    "/itm/147570903317",  # 2027-01-01 rejected eBay GB intermilan|home|2008/09 reproduccion
    "/itm/267826984303",  # 2027-01-02 rejected eBay rbleipzig|training JERSEY RB Leipzig Mens 26 Training Blue
    "/itm/237184762892",  # 2027-01-02 rejected eBay frankfurt|training JERSEY Eintracht Frankfurt Training Black Mens 26
    "/itm/860257743135",  # 2027-01-02 rejected eBay stuttgart|away VFB STUTTGART Champions League Away Jersey 2026/2027 CL 26/27
    "/itm/227680170798",  # 2027-01-02 rejected eBay rennes|third JERSEY Rennes Third Mens 26-27
    "/itm/920284298367",  # 2027-01-02 rejected eBay freiburg|home Derry Scherhant SC Freiburg Jersey 2026/2027 Home Jersey 7 Home 26/27 
    "/itm/168821544650",  # 2027-01-02 rejected eBay freiburg|third JERSEY Freiburg Third Mens 26-27
    "/itm/237176597309",  # 2027-01-02 rejected eBay rbleipzig|away|2020 NEW NIKE RED BULL RB LEIPZIG 2020 FOOTBALL SOCCER AWAY JERSEY #11 WERN
    "/itm/376919839905",  # 2027-01-02 rejected eBay leverkusen|home|2012/13 Bayer Leverkusen 2012/2013 Home Schürrle #9 Authentic Adidas Jersey 2X
    "/itm/298526899401",  # 2027-01-02 rejected eBay frankfurt|home|1995/96 1995-96 Eintracht Frankfurt Home Jersey Retro Soccer Mens
    "/itm/358383013063",  # 2027-01-02 rejected eBay frankfurt|home|1991/92 Eintracht Frankfurt Home Jersey Retro Soccer Mens 91-92
    "/itm/960181148124",  # 2027-01-02 rejected eBay gladbach|home|1987/89 Borussia Monchengladbach 1987/1989 Home Football Shirt Puma Size S Adu
    "/itm/227660481964",  # 2027-01-02 rejected eBay monaco|home|2015 Monaco 2015 Nike Home Jersey Shirt M. Martial 9. Mbappe Rookie Shirt
    "/itm/960063940510",  # 2027-01-02 rejected eBay monaco|home|2010/11 2010/11 Monaco Home Jersey #11 Aubameyang Medium Macron Soccer Gabones
    "/itm/154363657632",  # 2027-01-02 rejected eBay monaco|home|2023/24 As Monaco FC Home Jersey 23/24, BNWT, 100% Original
    "/itm/137998912306",  # 2027-01-02 rejected eBay nice|home|2024/25 OGC Nice Men's 2024-25 Home Soccer Jersey Player Version Rosario #8 Si
    "/itm/406899872801",  # 2027-01-02 rejected eBay werderbremen|home|2019 2019 Umbro Werder Bremen Home Soccer Jersey Claudio Pizarro Men M Peru
    "/itm/168603952350",  # 2027-01-02 rejected eBay werderbremen|away|2013/14 WERDER BREMEN 2013 2014 AWAY FOOTBALL SHIRT NIKE SIZE XL ADULT #5
    "/itm/376498059738",  # 2027-01-02 rejected eBay koln|home|1982/83 JERSEY FC Köln Home Mens Retro 1982-83
    "/itm/820280097035",  # 2027-01-02 rejected eBay koln|home|1985/86 PUMA 1 FC KÖLN JERSEY [ SIZE L ] MEN'S HOME JERSEY WHITE DAIMON 1985 /
    "/itm/117540575446",  # 2027-01-02 rejected eBay IT acmilan|away MILAN Maglia AWAY Shirt 2026-27 Serie A RABIOT 12 Soccer Jersey Modric
    "/itm/267858002461",  # 2027-01-02 rejected eBay IT napoli|home Maglia Napoli 26/27 versione home player nuova con etichetta con toppe
    "/itm/900207959058",  # 2027-01-02 rejected eBay IT roma|home AS Roma Adidas 26/27 Authentic Home Soccer Football Jersey Shirt Kit J
    "/itm/306691146007",  # 2027-01-02 rejected eBay IT acmilan|third Puma AC Milan third soccer jersey gray green youth size large 775037 0
    "/itm/398418401436",  # 2027-01-02 rejected eBay IT osasuna|home|2011/12 JAVAD NEKOUNAM JERSEY XL 2011/12 Osasuna Home #6 La Liga Retro Vintage
    "/itm/128192910360",  # 2027-01-02 rejected eBay IT intermilan|home|1998/99 Inter Milan 1998/99 Ronaldo Nazario #9 Home Retro Soccer Jersey Footba
    "/itm/405845423627",  # 2027-01-02 rejected eBay IT intermilan|home|2001 2001 Umbro Chile Home Soccer Jersey Ivan Zamorano Men S Real Madrid In
    "/itm/237292498958",  # 2027-01-02 rejected eBay IT intermilan|away|2013/14 Inter Milan 2013/14 Diego Milito #22 Away Jersey Nike Serie A TIM Size
    "/itm/206735244719",  # 2027-01-02 rejected eBay IT intermilan|away|2018/19 Maglia Inter Milan 2018-19 squadra firmata away Nike Large nuova senza
    "/itm/117517497203",  # 2027-01-02 rejected eBay IT acmilan|home|2010/11 Maglia MILAN Home Shirt Serie A 2010/11 IBRAHIMOVIC 11 Soccer Jersey P
    "/itm/117400944706",  # 2027-01-02 rejected eBay IT acmilan|home|2005/06 Maglia MILAN Home Shirt 2005/06 MALDINI 3 Soccer Jersey Nesta Inzaghi
    "/itm/117555787686",  # 2027-01-02 rejected eBay IT acmilan|home|1991/92 Maglia MILAN Home Shirt 1991/92 VAN BASTEN 9 Soccer Jersey Baresi Mald
    "/itm/117461112465",  # 2027-01-02 rejected eBay IT acmilan|home|2009/10 MILAN Maglia Home Champions  2009/10 RONALDINHO 80 Soccer Jersey Inzag
    "/itm/117311388345",  # 2027-01-02 rejected eBay IT acmilan|home|1996/97 Maglia MILAN HOME Shirt 1996-97 BARESI 6 Soccer Jersey Maldini Baggio
    "/itm/128214498969",  # 2027-01-02 rejected eBay IT acmilan|home|2006/07 Maglia calcio manica lunga AC Milan 2006-07 Home KAKA #22 uomo S
    "/itm/405688735275",  # 2027-01-02 rejected eBay IT acmilan|home|2017 Maglia Calcio Adidas AC Milan Home 2017 Uomo S Gianluca Lapadula Itali
    "/itm/117551040911",  # 2027-01-02 rejected eBay IT acmilan|away|1998/99 Maglia MILAN 1998-99 BIERHOFF 20 AWAY Shirt SERIE A Soccer Jersey Weah
    "/itm/117230181802",  # 2027-01-02 rejected eBay IT acmilan|away|1996/97 *Maglia MILAN Away Shirt 1996/97 BAGGIO 18 Calcio Soccer Jersey Weah M
    "/itm/158293294420",  # 2027-01-02 rejected eBay IT acmilan|away|2019/20 2019/20 AC Milan Away Jersey #17 R. LEAO XL Puma Seria A Soccer White 
    "/itm/960367654685",  # 2027-01-02 rejected eBay IT acmilan|away|2018/19 PUMA AC Milan Rodriguez #68 Soccer Jersey Men's XXL White Serie A 2018
    "/itm/117514576953",  # 2027-01-02 rejected eBay IT acmilan|third|2013/14 Maglia MILAN Third Shirt 2013/14 KAKA 22 Soccer Jersey Nesta Maldini S
    "/itm/117551123573",  # 2027-01-02 rejected eBay IT acmilan|third|1997/98 Maglia MILAN 1997-98 MALDINI 3 Third  Shirt Soccer Jersey Weah Belo Ho
    "/itm/117536384675",  # 2027-01-02 rejected eBay IT acmilan|third|2011/12 MILAN IBRAHIMOVIC 11 MAGLIA THIRD 2011-2012 CHAMPIONS SOCCER JERSEY Ne
    "/itm/287802953162",  # 2027-01-02 rejected eBay IT acmilan|third|2006/07 AC MILAN  2006/2007 KAKA 22 THIRD JERSEY BLACK BNWT 2XL
    "/itm/880038385848",  # 2027-01-02 rejected eBay IT napoli|home|2024/25 OFFICIAL EA7 SSC NAPOLI REPLICA HOME JERSEY 2024-2025 FOR MEN BROUGHT 
    "/itm/198795510063",  # 2027-01-02 rejected eBay IT napoli|third|2023/24 NAPOLI 2023 2024 THIRD FOOTBALL SHIRT SOCCER JERSEY EA7 SPECIAL EDITIO
    "/itm/226962935523",  # 2027-01-02 rejected eBay IT napoli|third|2021/22 SSC Napoli 2021/22 3rd Shirt Insigne #24 EA7 Third Soccer Jersey BNWT 
    "/itm/860242757987",  # 2027-01-02 rejected eBay IT roma|home|1998/99 As Roma 1998/99 Home Diadora Retro jersey FRANCESCO TOTTI #10 Sizes XL
    "/itm/128255537340",  # 2027-01-02 rejected eBay IT roma|home|2000/01 NEW Batistuta AS Roma 2000/01 Home Jersey and Authentic Team Flag
    "/itm/377002980413",  # 2027-01-02 rejected eBay IT roma|home|2024 Pellegrini Roma Jersey Home football Soccer shirt 2024 Adidas Men Size
    "/itm/167555722880",  # 2027-01-02 rejected eBay IT roma|home|2018 2018 AS Roma Totti Italy Official Home Soccer Jersey Maglia Camiseta M
    "/itm/128192898839",  # 2027-01-02 rejected eBay IT roma|away|2001/02 AS Roma 2001/02 Francesco Totti #10 Away Retro Soccer Jersey Football 
    "/itm/158264649433",  # 2027-01-02 rejected eBay IT roma|third|2021/22 2021/22 AS Roma Third Jersey #9 Tammy Abraham Medium New Balance Socce
    "/itm/134735669267",  # 2027-01-02 rejected eBay IT roma|third|2022/23 New Balance AS Roma Elite Third Jersey 2022/23 Medium
    "/itm/117343355408",  # 2027-01-02 rejected eBay IT lazio|away|1998/99 Salas #9 Lazio 98/99 Yellow Away Retro Jersey Size Large
    "/itm/900215388998",  # 2027-01-02 rejected eBay IT lazio|third|2021/22 SS Lazio Macron EU 3XL US 2XL Third Black Soccer Jersey Shirt NWT  21/
    "/itm/117168571478",  # 2027-01-02 rejected eBay IT fiorentina|home|1999/00 Maglia FIORENTINA Home Shirt 1999/00 BATISTUTA 9 Soccer Jersey Rui Cos
    "/itm/900215388928",  # 2027-01-02 rejected eBay IT fiorentina|third|2015/16 ACF Fiorentina 15/16 Third LS Pro Soccer Jersey Shirt Le Coq Sportif 2
    "/itm/117542087619",  # 2027-01-02 rejected eBay IT fiorentina|third|1995/96 Maglia FIORENTINA 1995/96 Third Shirt BATISTUTA 9 Soccer Jersey Rui Ka
    "/itm/327521601702",  # 2027-01-02 rejected eBay IT dortmund|home|2012/13 BNWT Size XXL 2012-13 BVB 09 Borussia Dortmund Winter/Xmas Home Shirt 
    "/itm/267858073399",  # 2027-01-02 rejected eBay ES everton|home Camiseta deportiva Everton 26/27 versión jugador local nueva con etiqu
    "/itm/920153645002",  # 2027-01-02 rejected eBay ES mancity|away NWT IN HAND Puma Manchester City 25/26 Away Jersey Men’s Large L
    "/itm/267858015077",  # 2027-01-02 rejected eBay ES nottinghamforest|home Nueva con etiquetas Camiseta local Nottingham Forest 26/27 “Gibbs-Whit
    "/itm/387766932619",  # 2027-01-02 rejected eBay ES crystalpalace|away|2024/25 Camiseta deportiva Macron Crystal Palace 2024 - 25 auténtica visitante
    "/itm/127729586900",  # 2027-01-02 rejected eBay ES mancity|home|2011/12 Manchester City 2011-12 Home Soccer Jersey DAVID SILVA #21 Umbro Men’s
    "/itm/168791161973",  # 2027-01-02 rejected eBay ES mancity|home|2012/13 New Nike Manchester City 2012/13 Home Soccer Jersey Shirt Yaya Toure #
    "/itm/940211036103",  # 2027-01-02 rejected eBay ES tottenham|away|1994/95 MEN'S FC TOTTENHAM HOTSPUR 1994/1995 AWAY SOCCER FOOTBALL SHIRT JERSEY
    "/itm/900206019430",  # 2027-01-02 rejected eBay ES wolves|away|2024/25 Wolverhampton Wanderers Wolves Sudu LS 24/25 Away Soccer Jersey Shirt 
    "/itm/860274859498",  # 2027-01-02 rejected eBay ES atleticomadrid|away|2024/25 Nike Atletico Madrid 24/25 Away J. Alvarez 19 Jersey - MEDIUM - NEW WI
    "/itm/800960703132",  # 2027-01-02 rejected eBay ES villarreal|away|2011/12 Camiseta original Away Villarreal temporada 2011/12 #22 G.Rossi
    "/itm/287480067121",  # 2027-01-02 rejected eBay ES valencia|away|2022 Camiseta visitante #13 Enner Valencia Mundial Ecuador 2022 (calce ajus
    "/itm/880236210536",  # 2027-01-02 rejected eBay FR portugal|home Maillot Portugal CR7 Ronaldo Domicile Coupe du Monde 2026 Version Joue
    "/itm/127972689822",  # 2027-01-02 rejected eBay FR portugal|away maillot Foot Portugal extérieur CDM 2026
    "/itm/147231529340",  # 2027-01-02 rejected eBay FR portugal|third Mondiale 2026 : Ensemble Maillot + Mug équipe Du Portugal third noir
    "/itm/147494044231",  # 2027-01-02 rejected eBay FR portugal|training PUMA Maillot entrainement Portugal 2026 blanc/vert homme manches court
    "/itm/960300007952",  # 2027-01-02 rejected eBay FR realmadrid|away adidas Real Madrid Maillot Extérieur Bordeaux  Kilian 10 XL 2026
    "/itm/920228536420",  # 2027-01-02 rejected eBay FR manutd|home Maillot domicile Manchester United 2026-27 2XL homme
    "/itm/147737401493",  # 2027-01-02 rejected eBay FR manutd|third Maillot Manchester United Third 2026-2027
    "/itm/377714981964",  # 2027-01-02 rejected eBay FR barcelona|away Nike Maillot FC Barcelona Extérieur 2026 Lamine Yamal #10 Homme S Viol
    "/itm/820501860851",  # 2027-01-02 rejected eBay FR bayern|home Flocage Officiel Bayern Munich, Upamecano, 2025/26 Domicile, Maillot F
    "/itm/147737431958",  # 2027-01-02 rejected eBay FR bayern|away Maillot Bayern Munich Extérieur 2026-2027
    "/itm/820500265745",  # 2027-01-02 rejected eBay FR bayern|third Flocage Officiel Olise , Bayern Munich , 2025/26 Third , Maillot Footb
    "/itm/398234723997",  # 2027-01-02 rejected eBay FR juventus|home Authentique maillot juventus domicile player 25/26
    "/itm/147752496152",  # 2027-01-02 rejected eBay FR riverplate|home Maillot River Plate Domicile 2026-2027
    "/itm/147752498735",  # 2027-01-02 rejected eBay FR riverplate|away Maillot River Plate Extérieur 2026-2027
    "/itm/366851497298",  # 2027-01-02 rejected eBay FR chelsea|home Nike Maillot Chelsea Domicile Dri-FIT Homme XL Manches courtes Bleu 20
    "/itm/147737384330",  # 2027-01-02 rejected eBay FR chelsea|third Maillot Chelsea Third 2026-2027
    "/itm/198883182273",  # 2027-01-02 rejected eBay FR chelsea|training Maillot d’entraînement Chelsea FC 2026/2027 – Jaune – Taille L
    "/itm/820532091788",  # 2027-01-02 rejected eBay FR arsenal|home adidas Arsenal Maillot domicile rouge blanc manches courtes 2026-27
    "/itm/820532077719",  # 2027-01-02 rejected eBay FR arsenal|away adidas Arsenal Maillot extérieur bleu marine jaune rouge manches court
    "/itm/820285362514",  # 2027-01-02 rejected eBay FR astonvilla|home Maillot Aston Villa 2026-2027 Domicile
    "/itm/147737483456",  # 2027-01-02 rejected eBay FR astonvilla|away Maillot Aston Villa Extérieur 2026-2027
    "/itm/147737483855",  # 2027-01-02 rejected eBay FR astonvilla|third Maillot Aston Villa Third 2026-2027
    "/itm/840088817222",  # 2027-01-02 rejected eBay FR realmadrid|home Adidas Enfant Real Madrid Maillot Domicile Blanc Taille 164 176
    "/itm/407328948402",  # 2027-01-02 rejected eBay FR barcelona|home Nike FC Barcelona Maillot Domicile 13/15 Ans  XL Messi 10
    "/itm/327019645879",  # 2027-01-02 rejected eBay FR juventus|third Maillot officiel Kelly Juventus Juve 2025 2024 Third Sportbaer adulte 
    "/itm/880079030530",  # 2027-01-02 rejected eBay FR chelsea|away Nike FC Chelsea Londres Enfants Air Max Extérieur Maillot Blanc Rouge 
    "/itm/860262498905",  # 2027-01-02 rejected eBay FR portugal|home|2004 Maillot Portugal Euro 2004 Domicile – Nike – C. Ronaldo #17 – Taille L
    "/itm/860268816638",  # 2027-01-02 rejected eBay FR portugal|home|2020 Maillot Portugal 2020 Domicile Vaporknit – Nike – Ronaldo #7 – Taille 
    "/itm/820099070037",  # 2027-01-02 rejected eBay FR portugal|home|2006 Nike Official Portugal Home Jersey 2006 Homme M
    "/itm/287723970848",  # 2027-01-02 rejected eBay FR portugal|home|2024/25 Nike Maillot Portugal Domicile 2024-2025 Taille S N°7 manches courtes 
    "/itm/407431692119",  # 2027-01-02 rejected eBay FR portugal|home|2012 NIKE Portugal Maillot Domicile Ronaldo 7 Officiel 2012 Manches Courtes
    "/itm/236616324697",  # 2027-01-02 rejected eBay FR portugal|home|2021/22 Maillot de foot Paços Ferreira Domicile 2021-2022 (M) Joma Jersey Port
    "/itm/860268816333",  # 2027-01-02 rejected eBay FR portugal|away|2006 Maillot Portugal 2006 Extérieur Coupe du monde Nike C. Ronaldo #17 Tai
    "/itm/397163403820",  # 2027-01-02 rejected eBay FR portugal|away|2014 Nike Maillot Portugal Extérieur 2014 Floque Ronaldo 7 BNWT
    "/itm/206585860983",  # 2027-01-02 rejected eBay FR portugal|away|2004/05 Nike Maillot Portugal Extérieur Noir Ronaldo 7 Homme 2XL 2004-2005
    "/itm/800551418972",  # 2027-01-02 rejected eBay FR portugal|away|2024/25 PUMA Maillot Portugal Extérieur 2024-2025 Homme XL Ronaldo n°7 manches
    "/itm/960289388576",  # 2027-01-02 rejected eBay FR paisesbajos|away|2000/02 Maillot de football extérieur Holland Netherlands 2000/2002 #8 Davids.
    "/itm/366877493602",  # 2027-01-02 rejected eBay FR realmadrid|home|2024/25 adidas Maillot Real Madrid Domicile Mbappé 9 2024-2025 Homme M blanc/n
    "/itm/206698191758",  # 2027-01-02 rejected eBay FR realmadrid|home|2024 Maillot Adidas Authentic Player Real Madrid UCL 2024 Domicile Carvajal
    "/itm/960134182142",  # 2027-01-02 rejected eBay FR realmadrid|home|2023/24 adidas Maillot Real Madrid Domicile 2023-2024 Bellingham 5 L blanc bor
    "/itm/860262498759",  # 2027-01-02 rejected eBay FR realmadrid|home|2012/13 Maillot Real Madrid 2012/13 Domicile Adidas bwin Cristiano Ronaldo #7 
    "/itm/820537280156",  # 2027-01-02 rejected eBay FR realmadrid|away|2009/10 Maillot extérieur Real Madrid 2009/2010 — Taille M — Noir rétro
    "/itm/407216342400",  # 2027-01-02 rejected eBay FR realmadrid|away|2016/17 Maillot Football Vintage Real Madrid Extérieur Ronaldo #7 (Saison 2016
    "/itm/206695161426",  # 2027-01-02 rejected eBay FR realmadrid|away|2023/24 Maillot Adidas Authentic Real Madrid 2023/2024 Extérieur Carvajal XL
    "/itm/407258110383",  # 2027-01-02 rejected eBay FR realmadrid|away|2017/18 Maillot Real Madrid extérieur 2017/2018 Adidas M noir turquoise très b
    "/itm/920264844244",  # 2027-01-02 rejected eBay FR realmadrid|away|2019/20 Maillot - Real Madrid, extérieur, 2019/2020 - (?/10) - Taille S
    "/itm/206541982554",  # 2027-01-02 rejected eBay FR realmadrid|away|2014/15 ⚽ MAILLOT REAL MADRID AWAY 2014 2015 LARGE CARVAJAL 🇪🇸
    "/itm/800214692742",  # 2027-01-02 rejected eBay FR realmadrid|third|2009/10 REAL MADRID 2009/10 THIRD SHIRT CRISTIANO RONALDO #9 – UCL EDITION – A
    "/itm/920239481580",  # 2027-01-02 rejected eBay FR realmadrid|third|2022/23 Maillot - Real Madrid, third, 2022/2023 - (10/10) - Taille S
    "/itm/820285379063",  # 2027-01-02 rejected eBay FR manutd|home|2024/25 adidas Manchester United Maillot Domicile 2024-2025 Homme M Manches co
    "/itm/860268816648",  # 2027-01-02 rejected eBay FR manutd|home|2003/04 Maillot Manchester United 2003/04 Domicile Nike Vodafone Ronaldo #7 Ta
    "/itm/860239071609",  # 2027-01-02 rejected eBay FR manutd|home|2011/12 Maillot Manchester United 2011/12 Domicile – Nike Aon – Park #13 – Tai
    "/itm/920239496659",  # 2027-01-02 rejected eBay FR manutd|home|2023/24 Maillot - Manchester United, domicile, 2023/2024- (10/10) - Taille S
    "/itm/366912825242",  # 2027-01-02 rejected eBay FR manutd|home|2021/22 adidas Manchester United Maillot domicile 2021-2022 AEROREADY L rouge
    "/itm/397310846307",  # 2027-01-02 rejected eBay FR manutd|home|2014 Maillot Domicile Manchester United 2014/2015Floquer Wayne Rooney /Tail
    "/itm/198872288476",  # 2027-01-02 rejected eBay FR manutd|home|2006/07 Nike Maillot Manchester United domicile 2006-2007 rouge/blanc homme M 
    "/itm/840079677088",  # 2027-01-02 rejected eBay FR manutd|away|2006/07 Nike Manchester United Maillot Extérieur 2006/2007 Bleu AIG manches co
    "/itm/158370497512",  # 2027-01-02 rejected eBay FR manutd|away|2024/25 adidas Maillot Manchester United Extérieur 24-25 Homme M TeamViewer
    "/itm/336838319023",  # 2027-01-02 rejected eBay FR manutd|away|2008/09 Nike Manchester United Maillot Extérieur 2008-2009 Ronaldo 7 AIG Noir 
    "/itm/940166821678",  # 2027-01-02 rejected eBay FR manutd|away|2021/22 adidas Maillot Manchester United Extérieur Blanc/Rouge L manches court
    "/itm/407448111660",  # 2027-01-02 rejected eBay FR barcelona|home|2018/19 Nike FC Barcelona Maillot Domicile 2018-2019 Messi 10 Signé 
    "/itm/158367539018",  # 2027-01-02 rejected eBay FR barcelona|home|2023/24 Nike FC Barcelona Maillot Domicile Lamine Yamal 10 XL 2023-2024 Spotif
    "/itm/147683522697",  # 2027-01-02 rejected eBay FR barcelona|home|2008/09 Nike FC Barcelona Maillot Domicile 2008-2009 Messi 19 Taille L Manches
    "/itm/840240216521",  # 2027-01-02 rejected eBay FR barcelona|home|2006/07 Nike Maillot FC Barcelona domicile Ronaldinho 10 2006-2007 homme L
    "/itm/206521518009",  # 2027-01-02 rejected eBay FR barcelona|home|2014/15 Nike FC Barcelona Maillot Domicile 2014-2015 Neymar Jr 11 Signé M
    "/itm/287810109752",  # 2027-01-02 rejected eBay FR barcelona|away|2024/25 Nike Maillot Extérieur FC Barcelona 2024-2025 Gerard 35 S manches cour
    "/itm/398292704242",  # 2027-01-02 rejected eBay FR barcelona|away|2007/08 Nike  FC Barcelona Messi #10 Maillot Extérieur 2007-2008 Jaune XL Homm
    "/itm/900129882518",  # 2027-01-02 rejected eBay FR barcelona|away|2016/17 Nike Maillot FC Barcelona Extérieur 2016-2017 Messi 10 Homme M Rose/Bo
    "/itm/800592283914",  # 2027-01-02 rejected eBay FR barcelona|away|2023/24 Nike Maillot FC Barcelona Extérieur 2023-2024 M manches courtes rose b
    "/itm/407322991838",  # 2027-01-02 rejected eBay FR liverpool|home|2024/25 adidas Liverpool Maillot Domicile 2024-2025 rouge manches courtes L n°
    "/itm/267875380862",  # 2027-01-02 rejected eBay FR liverpool|home|2006/07 Maillot Liverpool jersey shirt 2006 2007 2008 Crouch 15 home domicile 
    "/itm/296739852538",  # 2027-01-02 rejected eBay FR liverpool|home|2023/24 Maillot de foot Liverpool FC domicile saison 23/24 (2023/2024) - homme
    "/itm/204452834585",  # 2027-01-02 rejected eBay FR liverpool|home|1981 Liverpool 1981 Domicile Maillot Rétro - Lot De 2 Couvre-Têtes De Siège
    "/itm/168914456171",  # 2027-01-02 rejected eBay FR liverpool|home|1989/91 Maillot de football domicile saison 1989/1991 Liverpool Adidas Candy t
    "/itm/820535055173",  # 2027-01-02 rejected eBay FR liverpool|away|2024/25 adidas Maillot Liverpool Extérieur 2024-2025 manches longues M blanc/r
    "/itm/168914474917",  # 2027-01-02 rejected eBay FR liverpool|away|2009/10 Maillot de football extérieur Liverpool FC Angleterre 2009/2010 #2 Joh
    "/itm/960289384858",  # 2027-01-02 rejected eBay FR liverpool|away|2010/11 LIVERPOOL ENGLAND 2010 2011 MAILLOT DE FOOTBALL EXTÉRIEUR GERRARD #8 T
    "/itm/147752610937",  # 2027-01-02 rejected eBay FR liverpool|third|2021/22 Maillot Liverpool FC 2021-2022 Third Pro • Salah 11 • Nike S
    "/itm/407279030643",  # 2027-01-02 rejected eBay FR bayern|home|2012/13 adidas Bayern Munich maillot domicile 2012-2013 Robben 10 L Final Wemb
    "/itm/178527840365",  # 2027-01-02 rejected eBay FR bayern|home|2020/21 Maillot Bayern Munich domicile 2020-2021 PLAYER ISSUE
    "/itm/920255960709",  # 2027-01-02 rejected eBay FR bayern|home|2014/15 Maillot - Bayern Munich, domicile, 2014/2015 - (9/10) Taille M
    "/itm/960289387718",  # 2027-01-02 rejected eBay FR bayern|home|1995 MAILLOT DE FOOTBALL BAYERN MUNCHEN 1995 1997 DOMICILE ADIDAS #5 CASQUE
    "/itm/168914480775",  # 2027-01-02 rejected eBay FR bayern|home|2018/19 Maillot de football officiel adulte Bayern Munich 2018/2019 à domicile
    "/itm/820537252518",  # 2027-01-02 rejected eBay FR bayern|away|2000/01 Maillot football Bayern 2000/2001 extérieur rayé rouge blanc Taille M
    "/itm/168925191628",  # 2027-01-02 rejected eBay FR bayern|away|2022/23 adidas Maillot Bayern Munich Extérieur 2022-2023 Homme M manches court
    "/itm/147744342955",  # 2027-01-02 rejected eBay FR bayern|away|2023/24 Maillot Bayern Munich Away 2023/24 Authentic heat.rdy Adidas xl - neuf
    "/itm/168914477341",  # 2027-01-02 rejected eBay FR bayern|third|2014/15 Maillot de football Bayern Munich 2014/2015 Third #19 Gotze taille XL 
    "/itm/920233449939",  # 2027-01-02 rejected eBay FR juventus|home|2020/21 adidas Maillot Juventus Domicile 2020-2021 Ronaldo 7 Manches courtes t
    "/itm/960322706326",  # 2027-01-02 rejected eBay FR juventus|home|2003/04 Juventus 2003-2004 Maillot De Football Domicile (Excellent) XL
    "/itm/860079390277",  # 2027-01-02 rejected eBay FR juventus|home|1998/99 Maillot Juventus 1998-1999 Home Kappa L Manches longues BNWT
    "/itm/960289742095",  # 2027-01-02 rejected eBay FR juventus|home|2011/12 JUVENTUS ITALY 2011 2012 MAILLOT DOMICILE NIKE TAILLE S ADULTE #10 DEL
    "/itm/168914453892",  # 2027-01-02 rejected eBay FR juventus|home|1992 MAILLOT DE FOOTBALL DOMICILE JUVENTUS ITALY 1992 1994 KAPPA #10 TAILLE
    "/itm/920264836055",  # 2027-01-02 rejected eBay FR juventus|away|2013/14 Maillot - Juventus, extérieur, 2013/2014 - (8/10) - Taille S
    "/itm/206544152695",  # 2027-01-02 rejected eBay FR juventus|away|2019/20 ⚽ MAILLOT JUVENTUS FC AWAY 2019 2020 LARGE RABIOT 🇮🇹
    "/itm/336453297382",  # 2027-01-02 rejected eBay FR juventus|third|2024 Maillot Cambiaso Juventus Juve 2025 2024 officiel Third Sportbaer Troi
    "/itm/317844194700",  # 2027-01-02 rejected eBay FR riverplate|home|2004/05 Maillot original domicile Salas River Plate 2004/05 #11 BNWT 2004/05 t
    "/itm/920269682391",  # 2027-01-02 rejected eBay FR chelsea|home|2021/22 Nike Chelsea Maillot domicile Homme M manches courtes bleu saison 2021
    "/itm/366626432910",  # 2027-01-02 rejected eBay FR chelsea|home|2009/10 adidas Maillot Chelsea domicile 2009-2010 Homme S manches longues Torr
    "/itm/820544139610",  # 2027-01-02 rejected eBay FR chelsea|away|2023/24 Nike Chelsea Maillot Extérieur 2023-2024 Signé  Autograph Cucurella 3 
    "/itm/407199010594",  # 2027-01-02 rejected eBay FR chelsea|away|2012/13 Adidas Maillot Chelsea Extérieur 2012/13 Torres #9 XL manches longues 
    "/itm/206746210694",  # 2027-01-02 rejected eBay FR chelsea|away|2009/10 ⚽ MAILLOT CHELSEA FC AWAY 2009 2010 LARGE LAMPARD 🏴󠁧󠁢󠁥󠁮󠁧󠁿
    "/itm/860244719251",  # 2027-01-02 rejected eBay FR chelsea|third|2014/15 Maillot Chelsea FC 2014/15 Third – Adidas Samsung – Hazard #10 – Taill
    "/itm/860220744800",  # 2027-01-02 rejected eBay FR chelsea|third|2010/11 Maillot Chelsea 2010/11 Third – Adidas Samsung – Torres #9 – Taille M
    "/itm/860247566031",  # 2027-01-02 rejected eBay FR arsenal|home|2022/23 adidas Maillot Arsenal Domicile 2022-2023 Homme S manches courtes N°9 
    "/itm/860262480685",  # 2027-01-02 rejected eBay FR arsenal|home|2005/06 Maillot Arsenal 2005/06 Domicile Highbury – Nike O2 – Bergkamp #10 – T
    "/itm/377634832188",  # 2027-01-02 rejected eBay FR arsenal|home|2024/25 adidas Arsenal Maillot Domicile 2024-2025 Homme M rouge/blanc manches 
    "/itm/147550451787",  # 2027-01-02 rejected eBay FR arsenal|away|2024/25 adidas Maillot Arsenal Extérieur 2024-2025 Homme S manches courtes dor
    "/itm/307204379835",  # 2027-01-02 rejected eBay FR arsenal|away|2022/23 adidas Maillot football Arsenal Extérieur 2022-2023 Homme M vert/blanc
    "/itm/960289393177",  # 2027-01-02 rejected eBay FR arsenal|away|2011/12 Maillot de football extérieur Arsenal London 2011/2012 19 Wilshere tai
    "/itm/920264805144",  # 2027-01-02 rejected eBay FR arsenal|third|2024/25 Maillot - Arsenal, third, 2024/2025 - (10/10) - Taille S
    "/itm/900117187191",  # 2027-01-02 rejected eBay FR astonvilla|home|2024/25 adidas Aston Villa Maillot Domicile 2024-2025 Homme S manches courtes 
    "/itm/206542161309",  # 2027-01-02 rejected eBay FR bournemouth|home|2015/16 ⚽ MAILLOT AFC BOURNEMOUTH HOME 2015 2016 LARGE COOK 🏴󠁧󠁢󠁥󠁮󠁧󠁿
    "/itm/177857050589",  # 2027-01-02 rejected eBay FR brentford|home|2023/24 BRENTFORD FC 2023/24 HOME SHIRT - SIGNED BY FULL SQUAD - AUTHENTIC UMB
    "/itm/960249386375",  # 2027-01-02 rejected eBay DE inglaterra|home Coventry City FC Trikot 2025/26 Heim Hummel XXL 2XL Neu mit Etikett En
    "/itm/178254156958",  # 2027-01-02 rejected eBay DE inglaterra|away Trikot Nike England 2026 Away - Kane 9 I Auswärts World Cup WM 2026 Th
    "/itm/187892976825",  # 2027-01-02 rejected eBay DE portugal|home Trikot PUMA Portugal 2026 Home - Ronaldo 7 I Heim World Cup WM 2026 CR
    "/itm/860278500469",  # 2027-01-02 rejected eBay DE portugal|away Replica Portugal 2026 Ronaldo 7 away shirt Size: xxl (may fit for xl)
    "/itm/800993658512",  # 2027-01-02 rejected eBay DE uruguay|home PAYSANDU FC (Uruguay) 2026 Kelme Heimtrikot Herren NEU BNIB BNWT Jerse
    "/itm/128263381507",  # 2027-01-02 rejected eBay DE paisesbajos|away Netherlands 2026 XAVI 7 Away Football Shirt Jersey Nike Size M BNWT
    "/itm/284560838880",  # 2027-01-02 rejected eBay DE espana|home adidas Spain Home Shirt Youth - Football Jersey - Kids / Boys - All Si
    "/itm/185510379827",  # 2027-01-02 rejected eBay DE inglaterra|home Nike Fußball Kinder Kids England Heim Home Trikot Weiß Blau Größe S 12
    "/itm/267762520199",  # 2027-01-02 rejected eBay DE inglaterra|away Original England FA Umbro Away Junior-Kinder-Trikot NEU OVP Shirt Jers
    "/itm/900212450528",  # 2027-01-02 rejected eBay DE portugal|home Nike Portugal Kinder Trikot Gr. 116-128 Heim Portugal Fußball National
    "/itm/377639978084",  # 2027-01-02 rejected eBay DE portugal|away PUMA Portugal Fußballsocken Kinder 5-14 Jahre Zuhause Auswärts 3. Trik
    "/itm/117549355865",  # 2027-01-02 rejected eBay DE tailandia|away|1997/98 Thailand Fußball Trikot Grand Sport XL Away Reissue Jersey Seux 1997 1
    "/itm/387607163732",  # 2027-01-02 rejected eBay DE brasil|home|1994/97 1994/97 ROMARIO #11 BRAZIL UMBRO WORLD CUP 94 HOME FOOTBALL SHIRT JERS
    "/itm/800288503880",  # 2027-01-02 rejected eBay DE brasil|home|1994 Rare Brazil 1994 Home football shirt | jersey, Mens Large, size G
    "/itm/358778802322",  # 2027-01-02 rejected eBay DE brasil|home|2004 Brazil 2004 Home Medium Retro Football Shirt Vintage Jersey
    "/itm/318882352667",  # 2027-01-02 rejected eBay DE brasil|home|2006 Nike Brazil Ronaldinho #11 2006 Home Football Shirt Jersey Yellow Size
    "/itm/820077372149",  # 2027-01-02 rejected eBay DE brasil|away|1998/99 Brazil 1998/99 Away Large Retro Football Shirt Vintage Jersey
    "/itm/358810586152",  # 2027-01-02 rejected eBay DE brasil|away|2002 Brazil 2002 Away XL Retro Football Shirt Vintage Jersey
    "/itm/940210777333",  # 2027-01-02 rejected eBay DE espana|home|2020/22 Spain Espana home shirt 2020-2022 adidas size M *BNWT*
    "/itm/820216353933",  # 2027-01-02 rejected eBay DE francia|home|1998 France retro shirt 1998 home jersey S-2XL ZIDANE #10, HENRY #12 kit
    "/itm/174136761088",  # 2027-01-02 rejected eBay DE francia|home|2016/17 Trikot Adidas DFB 2016 2017 Home Deutschland I Heim Fußball France EM 
    "/itm/158013217093",  # 2027-01-02 rejected eBay DE francia|home|2020 FRANCE 2020 Home Shirt #6 POGBA - Medium (M) Authentic Nike Jersey Vap
    "/itm/287377972515",  # 2027-01-02 rejected eBay DE francia|home|2022 Nike France 2022 Home Jersey - RAPHAEL VARANE SIGNED
    "/itm/174136755975",  # 2027-01-02 rejected eBay DE francia|away|2008/09 Trikot Adidas Frankreich 2008 2009 Away Auswärts | EM WM I France Benz
    "/itm/237240693188",  # 2027-01-02 rejected eBay DE alemania|home|2024 Adidas VW Deutschland DFB Heim Trikot Kurzarm weiß/schwarz Größe XL 20
    "/itm/184098555278",  # 2027-01-02 rejected eBay DE alemania|home|2012/14 Trikot Adidas DFB 2012-2014 Home I Heim Deutschland Germany Fußball EM
    "/itm/174136760674",  # 2027-01-02 rejected eBay DE alemania|away|2018 Trikot Adidas DFB WM 2018 Away I Auswärts Deutschland Germany + Spiele
    "/itm/174428725382",  # 2027-01-02 rejected eBay DE italia|home|2020/21 Trikot PUMA Italien 2020 2021 EM Home I Heim EURO Italy ITALIA Azzuri
    "/itm/117577146086",  # 2027-01-02 rejected eBay DE italia|away|2016/17 Italy Player Issue Football Shirt Puma XL  Away Kit Maglia Jersey 2016
    "/itm/960126586529",  # 2027-01-02 rejected eBay DE inglaterra|home|2016/17 Extrem Seltenes England Heim Trikot 2016-17 Rot Kurzarm Nike (BNWT) M
    "/itm/184911898444",  # 2027-01-02 rejected eBay DE inglaterra|home|2020/21 Trikot Nike England 2020 2021 EM Home I Heim EURO Three Lions I Foden 
    "/itm/185666199478",  # 2027-01-02 rejected eBay DE inglaterra|home|2022 Trikot Nike England WM 2022 Home I World Cup Three Lions + Spielernumm
    "/itm/407204854192",  # 2027-01-02 rejected eBay DE inglaterra|away|2003/04 Away  Auswärts Trikot Jersey  Sheffield Wednesday England 2003/04 - YX
    "/itm/174428761174",  # 2027-01-02 rejected eBay DE inglaterra|away|2020/21 Trikot Nike England 2020 2021 EM Away I Auswärts EURO Three Lions
    "/itm/184098545965",  # 2027-01-02 rejected eBay DE inglaterra|away|2018 Trikot Nike England WM 2018 Away I Auswärts World Cup Russia 2018
    "/itm/960249632450",  # 2027-01-02 rejected eBay DE portugal|home|2018/19 GD Chaves Trikot 2018/19 Heim Lacatoni XXL 2XL Portugal Neu mit Etiket
    "/itm/184440131479",  # 2027-01-02 rejected eBay DE portugal|home|2020/21 Trikot Nike Portugal 2020 2021 EM Home I Heim EURO
    "/itm/174428794080",  # 2027-01-02 rejected eBay DE portugal|away|2020/21 Trikot Nike Portugal 2020 2021 EM Away I Auswärts EURO
    "/itm/389546214826",  # 2027-01-02 rejected eBay DE uruguay|home|2024 Club Nacional Uruguay Umbro Heimtrikot 2024 Neu Herren Größen Camiseta
    "/itm/174136761548",  # 2027-01-02 rejected eBay DE uruguay|home|2018 Trikot Puma Uruguay WM 2018 Home - E. Cavani 21 I Heim World Cup Russi
    "/itm/184127921426",  # 2027-01-02 rejected eBay DE uruguay|away|2018 Trikot Puma Uruguay WM 2018 Away - L. Suarez 9 [M.L] 
    "/itm/174136763049",  # 2027-01-02 rejected eBay DE colombia|home|2018 Trikot Adidas Kolumbien WM 2018 Home - James 10 I Heim Colombia Rodrig
    "/itm/174428786510",  # 2027-01-02 rejected eBay DE paisesbajos|home|2020/21 Trikot Nike Niederlande 2020 2021 EM Home I Heim EURO Netherlands KNVB
    "/itm/820216353835",  # 2027-01-02 rejected eBay DE paisesbajos|home|1988 Holland Netherlands 1988 kit Retro VAN BASTEN #12 Shirt Home GULLIT #1
    "/itm/820216353697",  # 2027-01-02 rejected eBay DE paisesbajos|home|1998/00 1998 - 2000 Holland Home Shirt Netherlands Retro BERGKAMP #8 Jersey
    "/itm/184440107860",  # 2027-01-02 rejected eBay DE paisesbajos|away|2020/21 Trikot Nike Niederlande 2020 2021 EM Away Auswärts EURO Netherlands KN
    "/itm/336872014508",  # 2027-01-02 rejected eBay GB wolves|home Wolverhampton Wanderers Wolves 2025-26 Pro Home Shirt Adult Size Large
    "/itm/920302318929",  # 2027-01-02 rejected eBay GB brasil|home|1998 reproduccion
    "/itm/257625978611",  # 2027-01-02 rejected eBay GB portugal|home|2010 manga larga personalizable
]

def is_manually_excluded(*links):
    """True if ANY of the given URLs contains a blocklisted substring.

    Takes several URLs because Awin's `pclick.php?p=<id>` deep links are
    NOT stable between feed pulls -- the same physical product comes back
    with a new `p=` id days later, sailing straight past a blocklist
    entry that matched the old one (confirmed 2026-09-11: three items
    blocklisted on 2026-09-10 all reappeared). The image URL and the
    merchant deep link carry a stable product slug or manufacturer style
    code instead, so pass those alongside the deep link and blocklist the
    stable part. Case-insensitive, since style codes appear both ways.
    """
    return any(
        sub.lower() in link.lower()
        for link in links
        if link
        for sub in MANUAL_EXCLUDE_LINK_SUBSTRINGS
    )
