"""
Historical knowledge base for HS-Code classification
"""

HISTORICAL_KNOWLEDGE_BASE = [
    {
        "description": "Arabica coffee, not roasted, not decaffeinated",
        "hs_code": "0901.11.10",
        "category": "Coffee",
        "details": "Green arabica coffee beans in their natural state, suitable for roasting"
    },
    {
        "description": "Green tea (fermented), in immediate packings of <= 3kg",
        "hs_code": "0902.10.10",
        "category": "Tea",
        "details": "Fermented green tea leaves packaged in small quantities"
    },
    {
        "description": "Integrated circuits: Processors and controllers",
        "hs_code": "8542.31.00",
        "category": "Electronics",
        "details": "Electronic processor chips and control circuits"
    },
    {
        "description": "Solar cells assembled in modules or made up into panels",
        "hs_code": "8541.43.00",
        "category": "Renewables",
        "details": "Photovoltaic solar modules and complete panel assemblies"
    },
    {
        "description": "Electric motors, output not exceeding 37.5 W",
        "hs_code": "8501.10.12",
        "category": "Machinery",
        "details": "Small electric motors with low power output"
    },
    {
        "description": "Polymers of ethylene, in primary forms: Polyethylene",
        "hs_code": "3901.10.12",
        "category": "Chemicals/Plastics",
        "details": "Raw polyethylene material for plastic manufacturing"
    },
    {
        "description": "Woven fabrics of cotton, containing >= 85% cotton",
        "hs_code": "5208.11.00",
        "category": "Textiles",
        "details": "Cotton fabric materials with high cotton content"
    },
    {
        "description": "Automatic data processing machines, portable (Laptops)",
        "hs_code": "8471.30.20",
        "category": "Computing",
        "details": "Portable computers and laptop devices"
    },
    {
        "description": "Medical, surgical or laboratory sterilizers",
        "hs_code": "8419.20.00",
        "category": "Medical",
        "details": "Equipment for sterilizing medical and laboratory instruments"
    },
    {
        "description": "Lithium-ion accumulators (Rechargeable Batteries)",
        "hs_code": "8507.60.90",
        "category": "Electronics/Power",
        "details": "Rechargeable lithium-ion battery cells and packs"
    },
    # === Singapore Trade Classification 2022 entries (50 entries from PDF) ===
    {
        "description": "- - Carp (Cyprinus spp., Carassius spp., Ctenopharyngodon idellus, TNE Hypophthalmichthys spp., Cirrhinus spp., Mylopharyngodon piceus, Catla catla, Labeo spp., Osteochilus hasselti, Leptobarbus hoeve",
        "hs_code": "0302.73.00",
        "category": "Animal Products",
        "details": "Singapore Trade Classification 2022 (Page 31)"
    },
    {
        "description": "- - Carp (Cyprinus spp., Carassius spp., Ctenopharyngodon idellus, TNE Hypophthalmichthys spp., Cirrhinus spp., Mylopharyngodon piceus, Catla catla, Labeo spp., Osteochilus hasselti, Leptobarbus hoeve",
        "hs_code": "0303.25.00",
        "category": "Animal Products",
        "details": "Singapore Trade Classification 2022 (Page 32)"
    },
    {
        "description": "- - Pacific salmon (Oncorhynchus nerka, Oncorhynchus gorbuscha, Oncorhynchus TNE keta, Oncorhynchus tschawytscha, Oncorhynchus kisutch, Oncorhynchus masou and Oncorhynchus rhodurus), Atlantic salmon (",
        "hs_code": "0304.41.00",
        "category": "Animal Products",
        "details": "Singapore Trade Classification 2022 (Page 34)"
    },
    {
        "description": "- - Tilapias (Oreochromis spp.), catfish (Pangasius spp., Silurus spp., Clarias spp., TNE Ictalurus spp.), carp (Cyprinus spp., Carassius spp., Ctenopharyngodon idellus, Hypophthalmichthys spp., Cirrh",
        "hs_code": "0304.51.00",
        "category": "Animal Products",
        "details": "Singapore Trade Classification 2022 (Page 35)"
    },
    {
        "description": "- - Other TNE - Frozen fillets of tilapias (Oreochromis spp.), catfish (Pangasius spp., Silurus spp., Clarias spp., Ictalurus spp.), carp (Cyprinus spp., Carassius spp., Ctenopharyngodon idellus, Hypo",
        "hs_code": "0304.59.00",
        "category": "Animal Products",
        "details": "Singapore Trade Classification 2022 (Page 35)"
    },
    {
        "description": "- - Pacific salmon (Oncorhynchus nerka, Oncorhynchus gorbuscha, Oncorhynchus TNE keta, Oncorhynchus tschawytscha, Oncorhynchus kisutch, Oncorhynchus masou and Oncorhynchus rhodurus), Atlantic salmon (",
        "hs_code": "0304.81.00",
        "category": "Animal Products",
        "details": "Singapore Trade Classification 2022 (Page 35)"
    },
    {
        "description": "- - Tilapias (Oreochromis spp.), catfish (Pangasius spp., Silurus spp., Clarias spp., TNE Ictalurus spp.), carp (Cyprinus spp., Carassius spp., Ctenopharyngodon idellus, Hypophthalmichthys spp., Cirrh",
        "hs_code": "0304.93.00",
        "category": "Animal Products",
        "details": "Singapore Trade Classification 2022 (Page 36)"
    },
    {
        "description": "- - Tilapias (Oreochromis spp.), catfish (Pangasius spp., Silurus spp., Clarias spp., TNE Ictalurus spp.), carp (Cyprinus spp., Carassius spp., Ctenopharyngodon idellus, Hypophthalmichthys spp., Cirrh",
        "hs_code": "0305.31.00",
        "category": "Animal Products",
        "details": "Singapore Trade Classification 2022 (Page 36)"
    },
    {
        "description": "- - - Pomegranate (Punica spp.), soursop or sweetsops (Annona spp.), bell fruit TNE (Syzygium spp., Eugenia spp.), marian plum (Bouea spp.), passion fruit (Passiflora spp.), cottonfruit (Sandoricum sp",
        "hs_code": "0810.90.94",
        "category": "Vegetable Products",
        "details": "Singapore Trade Classification 2022 (Page 64)"
    },
    {
        "description": "- Inedible mixtures or preparations of animal fats or oils or of fractions of different TNE animal fats or oils - Inedible mixtures or preparations of vegetable fats or oils or of fractions of differe",
        "hs_code": "1518.00.20",
        "category": "Vegetable Products",
        "details": "Singapore Trade Classification 2022 (Page 91)"
    },
    {
        "description": "- - - Other KGM - - Other, alcoholic preparations of a kind used for the making or for the manufacture of beverages : - - - Preparations of a kind used as raw material for the manufacture of composite",
        "hs_code": "2106.90.59",
        "category": "Foodstuffs",
        "details": "Singapore Trade Classification 2022 (Page 111)"
    },
    {
        "description": "- Cyclanic, cyclenic or cycloterpenic monocarboxylic acids, their anhydrides, halides, KGM peroxides, peroxyacids and their derivatives - Aromatic monocarboxylic acids, their anhydrides, halides, pero",
        "hs_code": "2916.20.00",
        "category": "Chemicals & Plastics",
        "details": "Singapore Trade Classification 2022 (Page 164)"
    },
    {
        "description": "- Cyclanic, cyclenic or cycloterpenic polycarboxylic acids, their anhydrides, halides, KGM peroxides, peroxyacids and their derivatives - Aromatic polycarboxylic acids, their anhydrides, halides, pero",
        "hs_code": "2917.20.00",
        "category": "Chemicals & Plastics",
        "details": "Singapore Trade Classification 2022 (Page 165)"
    },
    {
        "description": "- - Alfentanil (INN), anileridine (INN), bezitramide (INN), bromazepam (INN), KGM carfentanil (INN), difenoxin (INN), diphenoxylate (INN), dipipanone (INN), fentanyl (INN), ketobemidone (INN), methylp",
        "hs_code": "2933.33.00",
        "category": "Chemicals & Plastics",
        "details": "Singapore Trade Classification 2022 (Page 172)"
    },
    {
        "description": "- - Allobarbital (INN), amobarbital (INN), barbital (INN), butalbital (INN), KGM butobarbital, cyclobarbital (INN), methylphenobarbital (INN), pentobarbital (INN), phenobarbital (INN), secbutabarbital",
        "hs_code": "2933.53.00",
        "category": "Chemicals & Plastics",
        "details": "Singapore Trade Classification 2022 (Page 172)"
    },
    {
        "description": "- - Alprazolam (INN), camazepam (INN), chlordiazepoxide (INN), clonazepam (INN), KGM clorazepate, delorazepam (INN), diazepam (INN), estazolam (INN), ethyl loflazepate (INN), fludiazepam (INN), flunit",
        "hs_code": "2933.91.00",
        "category": "Chemicals & Plastics",
        "details": "Singapore Trade Classification 2022 (Page 173)"
    },
    {
        "description": "- - Aminorex (INN), brotizolam (INN), clotiazepam (INN), cloxazolam (INN), KGM dextromoramide (INN), haloxazolam (INN), ketazolam (INN), mesocarb (INN), oxazolam (INN), pemoline (INN), phendimetrazine",
        "hs_code": "2934.91.00",
        "category": "Chemicals & Plastics",
        "details": "Singapore Trade Classification 2022 (Page 173)"
    },
    {
        "description": "- Gel preparations designed to be used in human or veterinary medicine as a lubricant KGM for parts of the body for surgical operations or physical examinations or as a coupling agent between the body",
        "hs_code": "3006.70.00",
        "category": "Chemicals & Plastics",
        "details": "Singapore Trade Classification 2022 (Page 183)"
    },
    {
        "description": "- Ammonium dihydrogenorthophosphate (monoammonium phosphate) and mixtures TNE thereof with diammonium hydrogenorthophosphate (diammonium phosphate) - Other mineral or chemical fertilisers containing t",
        "hs_code": "3105.40.00",
        "category": "Chemicals & Plastics",
        "details": "Singapore Trade Classification 2022 (Page 186)"
    },
    {
        "description": "- - - Of other addition polymerisation products; of condensation or rearrangement TNE polymerisation products; of cellulose nitrate, cellulose acetate or other chemical derivatives of cellulose, plast",
        "hs_code": "3918.90.15",
        "category": "Plastics & Rubber",
        "details": "Singapore Trade Classification 2022 (Page 230)"
    },
    {
        "description": "- - - Of other addition polymerisation products; of condensation or rearrangement TNE polymerisation products; of cellulose nitrate, cellulose acetate or other chemical derivatives of cellulose, plast",
        "hs_code": "3918.90.93",
        "category": "Plastics & Rubber",
        "details": "Singapore Trade Classification 2022 (Page 230)"
    },
    {
        "description": "- - - Of addition polymerisation products; of condensation or rearrangement TNE polymerisation products; of cellulose nitrate, cellulose acetates and other chemical derivatives of cellulose, plasticis",
        "hs_code": "3919.10.92",
        "category": "Plastics & Rubber",
        "details": "Singapore Trade Classification 2022 (Page 230)"
    },
    {
        "description": "- - - Of addition polymerisation products; of condensation or rearrangement TNE polymerisation products; of cellulose nitrate, cellulose acetates and other chemical derivatives of cellulose, plasticis",
        "hs_code": "3919.90.92",
        "category": "Plastics & Rubber",
        "details": "Singapore Trade Classification 2022 (Page 231)"
    },
    {
        "description": "- - Other, with at least one outer ply of non-coniferous wood of the species alder (Alnus MTQ spp.), ash (Fraxinus spp.), beech (Fagus spp.), birch (Betula spp.), cherry (Prunus spp.), chestnut (Casta",
        "hs_code": "4412.33.00",
        "category": "Wood & Paper",
        "details": "Singapore Trade Classification 2022 (Page 265)"
    },
    {
        "description": "- - - Printed matter which grants the right to access, install, reproduce or otherwise use NMB software (including games), data, internet content (including in-game or in-application content) or servi",
        "hs_code": "4911.99.40",
        "category": "Wood & Paper",
        "details": "Singapore Trade Classification 2022 (Page 292)"
    },
    {
        "description": "- Textile fabrics, felt and felt-lined woven fabrics, coated, covered or laminated with KGM rubber, leather or other material, of a kind used for card clothing, and similar fabrics of a kind used for ",
        "hs_code": "5911.10.00",
        "category": "Textiles",
        "details": "Singapore Trade Classification 2022 (Page 336)"
    },
    {
        "description": "- Bolting cloth, whether or not made up KGM - Textile fabrics and felts, endless or fitted with linking devices, of a kind used in paper- making or similar machines (for example, for pulp or asbestos-",
        "hs_code": "5911.20.00",
        "category": "Textiles",
        "details": "Singapore Trade Classification 2022 (Page 336)"
    },
    {
        "description": "- - Clothing accessories, footwear and headgear; fabricated crocidolite fibres; mixtures KGM with a basis of crocidolite or with a basis of crocidolite and magnesium carbonate; yarn and thread; cords ",
        "hs_code": "6812.80.50",
        "category": "Stone, Glass, Ceramics",
        "details": "Singapore Trade Classification 2022 (Page 376)"
    },
    {
        "description": "- - - Compressed asbestos fibre jointing, in sheets or rolls KGM - - - Other, fabricated asbestos fibres (other than of crocidolite); mixtures with a basis of asbestos (other than of crocidolite) or w",
        "hs_code": "6812.99.40",
        "category": "Stone, Glass, Ceramics",
        "details": "Singapore Trade Classification 2022 (Page 376)"
    },
    {
        "description": "- - - Wholly of plastics, glass, wood, worked tortoise shell, ivory, bone, horn, coral, KGM mother-of-pearl, other animal carving material, worked vegetable carving material, worked mineral carving ma",
        "hs_code": "7117.90.94",
        "category": "Stone, Glass, Ceramics",
        "details": "Singapore Trade Classification 2022 (Page 395)"
    },
    {
        "description": "- - - Machinery for the treatment of materials by a process involving heating, for the NMB manufacture of printed circuit boards, printed wiring boards or printed circuit assemblies, electrically oper",
        "hs_code": "8419.39.30",
        "category": "Machinery & Electrical",
        "details": "Singapore Trade Classification 2022 (Page 482)"
    },
    {
        "description": "- Machinery for filling, closing, sealing or labelling bottles, cans, boxes, bags or other NMB containers; machinery for capsuling bottles, jars, tubes and similar containers; machinery for aerating b",
        "hs_code": "8422.30.00",
        "category": "Machinery & Electrical",
        "details": "Singapore Trade Classification 2022 (Page 485)"
    },
    {
        "description": "- - - Machines for deburring the surfaces of printed circuit boards or printed wiring NMB boards during manufacturing; machines for scoring printed circuit boards or printed wiring boards or printed c",
        "hs_code": "8465.99.50",
        "category": "Machinery & Electrical",
        "details": "Singapore Trade Classification 2022 (Page 507)"
    },
    {
        "description": "- Electronic calculators capable of operation without an external source of electric NMB power and pocket-size data recording, reproducing and displaying machines with calculating functions - Other el",
        "hs_code": "8470.10.00",
        "category": "Machinery & Electrical",
        "details": "Singapore Trade Classification 2022 (Page 509)"
    },
    {
        "description": "- - Of non-electrically operated machines for working rubber or for the manufacture of KGM products from rubber - - Of electrically operated machines for working plastics or for the manufacture of pro",
        "hs_code": "8477.90.20",
        "category": "Machinery & Electrical",
        "details": "Singapore Trade Classification 2022 (Page 513)"
    },
    {
        "description": "- - - Machinery for assembling central processing unit (CPU) daughter boards in plastic NMB cases or housings; apparatus for the regeneration of chemical solutions used in the manufacture of printed c",
        "hs_code": "8479.89.50",
        "category": "Machinery & Electrical",
        "details": "Singapore Trade Classification 2022 (Page 514)"
    },
    {
        "description": "- - - Deflash machines for cleaning and removing contaminants from the metal leads of NMB semiconductor packages prior to the electroplating process; spraying appliances for etching, stripping or clea",
        "hs_code": "8486.20.31",
        "category": "Machinery & Electrical",
        "details": "Singapore Trade Classification 2022 (Page 520)"
    },
    {
        "description": "- - Chemical vapour deposition apparatus for flat panel display production; spinners for NMB coating photosensitive emulsions on flat panel display substrates; apparatus for physical deposition on fla",
        "hs_code": "8486.30.30",
        "category": "Machinery & Electrical",
        "details": "Singapore Trade Classification 2022 (Page 521)"
    },
    {
        "description": "- - - Other NMB - Apparatus based on the use of alpha, beta, gamma or other ionising radiations, whether or not for medical, surgical, dental or veterinary uses, including radiography or radiotherapy ",
        "hs_code": "9022.19.90",
        "category": "Precision & Miscellaneous",
        "details": "Singapore Trade Classification 2022 (Page 622)"
    },
    {
        "description": "- Oscilloscopes and oscillographs NMB - Other instruments and apparatus, for measuring or checking voltage, current, resistance or power (other than those for measuring or checking semiconductor wafer",
        "hs_code": "9030.20.00",
        "category": "Precision & Miscellaneous",
        "details": "Singapore Trade Classification 2022 (Page 625)"
    },
    {
        "description": "- - - Impedance-measuring instruments and apparatus designed to provide visual and/or NMB audible warning of electrostatic discharge conditions that can damage electronic circuits; apparatus for testi",
        "hs_code": "9030.33.20",
        "category": "Precision & Miscellaneous",
        "details": "Singapore Trade Classification 2022 (Page 625)"
    },
    {
        "description": "- - Parts and accessories including printed circuit assemblies of optical instruments and KGM appliances for inspecting semiconductor wafers or devices or for inspecting masks, photomasks or reticles ",
        "hs_code": "9031.90.30",
        "category": "Precision & Miscellaneous",
        "details": "Singapore Trade Classification 2022 (Page 626)"
    },
    {
        "description": "- - - Instruments and apparatus incorporating or working in conjunction with an NMB automatic data processing machine, for automatically regulating or controlling the propulsion, ballast or cargo hand",
        "hs_code": "9032.89.10",
        "category": "Precision & Miscellaneous",
        "details": "Singapore Trade Classification 2022 (Page 627)"
    },
    {
        "description": "- - - Automatic instruments and apparatus for regulating or controlling chemical or NMB electrochemical solutions in the manufacture of printed circuit boards/printed wiring boards or printed circuit ",
        "hs_code": "9032.89.20",
        "category": "Precision & Miscellaneous",
        "details": "Singapore Trade Classification 2022 (Page 627)"
    },
    {
        "description": "- Collections and collectors' pieces of archaeological, ethnographic or historical KGM interest - Collections and collectors' pieces of zoological, botanical, mineralogical, anatomical or paleontologi",
        "hs_code": "9705.10.00",
        "category": "Precision & Miscellaneous",
        "details": "Singapore Trade Classification 2022 (Page 655)"
    },
    {
        "description": "- - Brooms TEN - Tooth brushes, shaving brushes, hair brushes, nail brushes, eyelash brushes and other toilet brushes for use on the person, including such brushes constituting parts of appliances :",
        "hs_code": "9603.10.20",
        "category": "Precision & Miscellaneous",
        "details": "Singapore Trade Classification 2022 (Page 649)"
    },
    {
        "description": "- - - - - Of other condensation or rearrangement polymerisation products; of vulcanised TNE fibre; of cellulose nitrate, cellulose acetates and other chemical derivatives of cellulose, plasticised",
        "hs_code": "3917.32.95",
        "category": "Plastics & Rubber",
        "details": "Singapore Trade Classification 2022 (Page 229)"
    },
    {
        "description": "- Pebbles, gravel, broken or crushed stone, of a kind commonly used for concrete TNE aggregates, for road metalling or for railway or other ballast, shingle and flint, whether or not heat-treated",
        "hs_code": "2517.10.00",
        "category": "Mineral Products",
        "details": "Singapore Trade Classification 2022 (Page 128)"
    },
    {
        "description": "- - Other solid mixtures or preparations of vegetable fats or oils or of their fractions TNE - - Other liquid mixtures or preparations of vegetable fats or oils or of their fractions :",
        "hs_code": "1517.90.50",
        "category": "Vegetable Products",
        "details": "Singapore Trade Classification 2022 (Page 90)"
    },
    {
        "description": "- Containing arsenic, mercury, thallium or their mixtures, of a kind used for the TNE extraction of arsenic or those metals or for the manufacture of their chemical compounds - Other :",
        "hs_code": "2620.60.00",
        "category": "Mineral Products",
        "details": "Singapore Trade Classification 2022 (Page 133)"
    }
]

TEST_CASES = [
    {
        "case_id": 1,
        "description": "Premium roasted Robusta coffee beans, vacuum sealed, 25kg.",
        "expected_code": "0901.21.10",  # Robusta coffee, roasted
        "category": "Coffee"
    },
    {
        "case_id": 2,
        "description": "High-performance graphics processing units (GPUs) for AI data centers.",
        "expected_code": "8542.31.00",  # Processors and controllers
        "category": "Electronics"
    },
    {
        "case_id": 3,
        "description": "Industrial 3D printer for plastic prototyping using ethylene polymers.",
        "expected_code": "3901.10.12",  # Polyethylene polymers
        "category": "Chemicals/Plastics"
    },
    {
        "case_id": 4,
        "description": "100% Organic cotton t-shirts, bulk packed for retail.",
        "expected_code": "6204.62.00",  # Women's cotton clothing (or 6209 for generic)
        "category": "Textiles"
    },
    {
        "case_id": 5,
        "description": "Portable power bank, 10,000mAh with dual USB-C ports.",
        "expected_code": "8507.80.00",  # Other accumulators
        "category": "Electronics/Power"
    },
    {
        "case_id": 6,
        "description": "Wireless Bluetooth headphones with integrated solar charging panels.",
        "expected_code": "AMBIGUOUS",  # Could be 8517 (telecom) or 8541 (solar)
        "category": "AMBIGUOUS - Requires Manual Review",
        "note": "Anomaly test: overlapping classifications"
    }
]
