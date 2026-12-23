"""Optimates (⚖) — 50 unique cards (IDs 001–050) for JRUCS Rome."""

OPTIMATES_CARDS = [
    # =========================================================================
    # PROVINCES (14 cards, IDs 001–014) — Object / Province (no cost)
    # =========================================================================
    {
        "id": "001", "name": "Palatine Hill", "base_type": "Object", "type": "Province", "subtype": "District",
        "text": [
            "Tap to create ⚖. Tap and pay 1 life to create ⚖⚖.",
            "\"Upon the Palatine stood the houses of the great, looking down upon the Forum.\" — Cicero"
        ],
        "source": "Cicero, De Domo Sua",
        "scene": "Sunlit patrician villas with terracotta roofs and colonnaded peristyles crowning the Palatine Hill above the Roman Forum."
    },
    {
        "id": "002", "name": "Capitoline Citadel", "base_type": "Object", "type": "Province", "subtype": "Citadel",
        "text": [
            "Tap to create ⚖. Tap: Target Senator gets +0/+1 until end of turn.",
            "\"So long as the Capitol stands, the Senate of Rome shall not yield.\" — Livy"
        ],
        "source": "Livy, Ab Urbe Condita, Book V",
        "scene": "The great marble Temple of Jupiter Optimus Maximus rising atop the rocky Capitoline cliff beneath clear Roman skies."
    },
    {
        "id": "003", "name": "Curia Hostilia", "base_type": "Object", "type": "Province", "subtype": "Senate House",
        "text": [
            "Tap to create ⚖. Tap: Remove 1 Influence counter from target Senator you control.",
            "\"Within these walls the fathers of Rome have weighed the fate of kings.\" — Sallust"
        ],
        "source": "Sallust, Conspiracy of Catiline",
        "scene": "The stone Senate House of the Republic with bronze doors open to robed senators ascending its broad steps."
    },
    {
        "id": "004", "name": "Latium Estates", "base_type": "Object", "type": "Province", "subtype": "Estate",
        "text": [
            "Tap to create ⚖.",
            "\"From the old soil of Latium sprang the men who built the Republic.\" — Livy"
        ],
        "source": "Livy, Ab Urbe Condita, Book II",
        "scene": "Rolling olive groves, cypress-lined stone villas, and sunlit wheat fields across the Latin plains south of Rome."
    },
    {
        "id": "005", "name": "Tusculum Villa", "base_type": "Object", "type": "Province", "subtype": "Estate",
        "text": [
            "Tap to create ⚖.",
            "\"In the cool hills of Tusculum, Cicero debated duty and the laws of a free state.\" — Plutarch"
        ],
        "source": "Cicero, Tusculan Disputations",
        "scene": "A quiet marble portico and cypress garden on the Alban Hills where philosophers converse beside carved busts."
    },
    {
        "id": "006", "name": "Campania Vineyards", "base_type": "Object", "type": "Province", "subtype": "Province",
        "text": [
            "Tap to create ⚖.",
            "\"Campania is the fairest and richest jewel of all Italy.\" — Polybius"
        ],
        "source": "Polybius, Histories, Book III",
        "scene": "Terraced vineyards and patrician country estates overlooking the blue Bay of Naples with Mount Vesuvius distant."
    },
    {
        "id": "007", "name": "Brundisium Port", "base_type": "Object", "type": "Province", "subtype": "Harbor",
        "text": [
            "Tap to create ⚖.",
            "\"At Brundisium the great road meets the sea, and Rome looks east to Greece.\" — Caesar"
        ],
        "source": "Caesar, The Civil War, Book I",
        "scene": "Twin stone harbor moles at Brundisium lined with Roman triremes and merchant vessels unfurling ochre sails."
    },
    {
        "id": "008", "name": "Achaea Province", "base_type": "Object", "type": "Province", "subtype": "Province",
        "text": [
            "Tap to create ⚖.",
            "\"Captive Greece took her fierce conqueror captive, and brought arts to Rome.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Flamininus",
        "scene": "Doric marble temples and an Aegean harbor flying a Roman senatorial standard above olive-clad hills."
    },
    {
        "id": "009", "name": "Asia Proconsular", "base_type": "Object", "type": "Province", "subtype": "Province",
        "text": [
            "Tap to create ⚖. If you control a Public Work, you may pay 1 life to draw a card when this enters play.",
            "\"The tribute of Asia fills the treasury of the Senate.\" — Cicero"
        ],
        "source": "Cicero, Pro Lege Manilia",
        "scene": "Grand Hellenistic marble colonnades of Pergamum and Ephesus with Roman tax chests loaded onto coastal galleys."
    },
    {
        "id": "010", "name": "Sicily Granary", "base_type": "Object", "type": "Province", "subtype": "Province",
        "text": [
            "Tap to create ⚖.",
            "\"Sicily was the first province of Rome, and the nurse of the Roman people.\" — Cicero"
        ],
        "source": "Cicero, Against Verres",
        "scene": "Golden Sicilian grain fields beneath an ancient limestone temple overlooking the Mediterranean."
    },
    {
        "id": "011", "name": "Macedonia Garrison", "base_type": "Object", "type": "Province", "subtype": "Province",
        "text": [
            "Tap to create ⚖.",
            "\"Across the Via Egnatia marched the proconsuls guarding the eastern frontier.\" — Mommsen"
        ],
        "source": "Mommsen, History of Rome, Book IV",
        "scene": "A fortified Roman stone camp perched on a Macedonian ridge overlooking a paved military road."
    },
    {
        "id": "012", "name": "Utica Stronghold", "base_type": "Object", "type": "Province", "subtype": "Province",
        "text": [
            "Tap to create ⚖.",
            "\"In Utica, Cato held the last council of the free Republic.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Cato the Younger",
        "scene": "Sun-bleached stone walls of Utica beside the African sea, flying senatorial banners in the dry wind."
    },
    {
        "id": "013", "name": "Sacred Way", "base_type": "Object", "type": "Province", "subtype": "Road",
        "text": [
            "Tap to create ⚖.",
            "\"Along the Via Sacra pass both triumphs and funerals of the noble houses.\" — Livy"
        ],
        "source": "Livy, Ab Urbe Condita, Book II",
        "scene": "Basalt paving stones of the Via Sacra winding past marble temples and laurel-crowned statues toward the Forum."
    },
    {
        "id": "014", "name": "Temple of Saturn", "base_type": "Object", "type": "Province", "subtype": "Treasury",
        "text": [
            "Tap to create ⚖. Tap and sacrifice this: Create ⚖⚖⚖.",
            "\"Within the Temple of Saturn lies the Aerarium, the iron vault of the Republic.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Publicola",
        "scene": "Ionic columns of the Temple of Saturn rising above heavy bronze-bound treasury chests guarded by quaestors."
    },

    # =========================================================================
    # STARTING SENATORS — Cost 0, start in play (5 cards, IDs 015–019)
    # =========================================================================
    {
        "id": "015", "name": "Marcus Calpurnius Bibulus", "base_type": "Object", "type": "Senator", "subtype": "Starting Senator",
        "cost": "0", "attack": 1, "defense": 2, "combat": "1/2",
        "text": [
            "Starts in play. Tap: Target Decree costs 1 more to cast this turn.",
            "\"Bibulus shut himself in his house and declared he was watching the skies for omens.\" — Suetonius"
        ],
        "source": "Suetonius, Life of Julius Caesar",
        "scene": "A stern, bearded patrician senator standing on a rooftop terrace gazing up at omen birds crossing the Roman sky."
    },
    {
        "id": "016", "name": "Lucius Domitius Ahenobarbus", "base_type": "Object", "type": "Senator", "subtype": "Starting Senator",
        "cost": "0", "attack": 2, "defense": 2, "combat": "2/2",
        "text": [
            "Starts in play. Gets +1/+0 while blocking a Force.",
            "\"He swore he would not yield Corfinium nor the rights of the Senate.\" — Caesar"
        ],
        "source": "Caesar, The Civil War, Book I",
        "scene": "A red-bearded patrician senator in purple-bordered toga clasping a bronze sword hilt beside a stone battlement."
    },
    {
        "id": "017", "name": "Quintus Metellus Scipio", "base_type": "Object", "type": "Senator", "subtype": "Starting Senator",
        "cost": "0", "attack": 1, "defense": 3, "combat": "1/3",
        "text": [
            "Starts in play. Tap: Add 1 Influence counter to target rival Senator with cost 0.",
            "\"Proud of the ancient blood of the Metelli and the Scipios.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Pompey",
        "scene": "An aristocratic Roman senator standing before marble ancestral portrait busts in a sunlit atrium."
    },
    {
        "id": "018", "name": "Marcus Favonius", "base_type": "Object", "type": "Senator", "subtype": "Starting Senator",
        "cost": "0", "attack": 1, "defense": 2, "combat": "1/2",
        "text": [
            "Starts in play. Tap: Target Senator you control gets +0/+2 until end of turn.",
            "\"Favonius spoke with a blunt freedom that spared neither Pompey nor Caesar.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Cato the Younger",
        "scene": "An outspoken young senator gesturing boldly from the wooden benches of the Curia while older patricians nod."
    },
    {
        "id": "019", "name": "Servius Sulpicius Rufus", "base_type": "Object", "type": "Senator", "subtype": "Starting Senator",
        "cost": "0", "attack": 0, "defense": 3, "combat": "0/3",
        "text": [
            "Starts in play. Tap: Your next Public Work this turn costs 1 less.",
            "\"First among all Romans in the science of civil law and peaceful counsel.\" — Cicero"
        ],
        "source": "Cicero, Ninth Philippic",
        "scene": "A serene jurist senator unrolling a parchment scroll of Roman civil statutes beside a bronze stylus and scales."
    },

    # =========================================================================
    # PAID SENATORS — Cost 2–5 (8 cards, IDs 020–027)
    # =========================================================================
    {
        "id": "020", "name": "Gaius Cassius Longinus", "base_type": "Object", "type": "Senator", "subtype": "Liberator",
        "cost": "2⚖", "attack": 3, "defense": 2, "combat": "3/2",
        "text": [
            "Tap and pay 1: Deal 2 damage to target Senator or Force. If a Senator dies this way, gain 1 Tyranny.",
            "\"Yond Cassius has a lean and hungry look; he thinks too much.\" — Shakespeare"
        ],
        "source": "Shakespeare, Julius Caesar, Act I",
        "scene": "A lean, sharp-eyed Roman senator in dark-trimmed toga concealing a curved pugio dagger beneath his folds in a shadowed colonnade."
    },
    {
        "id": "021", "name": "Quintus Hortensius Hortalus", "base_type": "Object", "type": "Senator", "subtype": "Orator",
        "cost": "2⚖", "attack": 1, "defense": 3, "combat": "1/3",
        "text": [
            "Tap: Place 1 Influence counter on target rival Senator. (At Influence >= Defense, you sway it.)",
            "\"For years he reigned unchallenged as the King of the Roman Courts.\" — Cicero"
        ],
        "source": "Cicero, Brutus",
        "scene": "An eloquent patrician advocate in a finely draped toga addressing a crowded marble law court in the Forum."
    },
    {
        "id": "022", "name": "Lucius Licinius Lucullus", "base_type": "Object", "type": "Senator", "subtype": "Proconsul",
        "cost": "3⚖", "attack": 2, "defense": 4, "combat": "2/4",
        "text": [
            "When Lucullus enters play, draw a card. Public Works you cast cost 1 less.",
            "\"His libraries stood open to all men of letters, and his gardens adorned the Pincian Hill.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Lucullus",
        "scene": "A dignified patrician general-statesman strolling through a marble library colonnade lined with scroll shelves and laurels."
    },
    {
        "id": "023", "name": "Marcus Junius Brutus", "base_type": "Object", "type": "Senator", "subtype": "Liberator",
        "cost": "3⚖", "attack": 3, "defense": 3, "combat": "3/3",
        "text": [
            "Tap and sacrifice Brutus: Destroy target Senator with cost 4 or greater. (No Tyranny gained.)",
            "\"Not that I loved Caesar less, but that I loved Rome more.\" — Shakespeare"
        ],
        "source": "Plutarch, Life of Brutus",
        "scene": "Grave Marcus Junius Brutus standing beside a bronze bust of the elder Brutus, holding a liberty cap and short dagger."
    },
    {
        "id": "024", "name": "Marcus Porcius Cato", "base_type": "Object", "type": "Senator", "subtype": "Stoic",
        "cost": "3⚖⚖", "attack": 1, "defense": 5, "combat": "1/5",
        "text": [
            "Cato cannot be swayed. Whenever an opponent gains Tyranny, draw a card.",
            "\"He preferred to be good rather than merely to seem so.\" — Sallust"
        ],
        "source": "Sallust, Conspiracy of Catiline",
        "scene": "Austere Cato the Younger standing barefoot in a plain dark toga in the Curia, speaking relentlessly from dawn to dusk."
    },
    {
        "id": "025", "name": "Marcus Tullius Cicero", "base_type": "Object", "type": "Senator", "subtype": "Consul",
        "cost": "4⚖⚖", "attack": 1, "defense": 4, "combat": "1/4",
        "text": [
            "Tap: Veto target Decree unless its controller pays 2. Senators you control cannot be swayed this turn.",
            "\"O tempora! O mores!\" — Cicero"
        ],
        "source": "Cicero, First Catilinarian Oration",
        "scene": "Marcus Tullius Cicero standing on the marble steps of the Roman Curia in a purple-bordered toga, arm outstretched in fiery oratory before seated senators."
    },
    {
        "id": "026", "name": "Gnaeus Pompeius Magnus", "base_type": "Object", "type": "Senator", "subtype": "Imperator",
        "cost": "4⚖⚖", "attack": 4, "defense": 4, "combat": "4/4",
        "text": [
            "Doesn't tap while attacking. Forces you control get +1/+1.",
            "\"I have only to stamp my foot upon the soil of Italy, and legions will rise.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Pompey",
        "scene": "Pompey the Great in ceremonial cuirass and triumphal purple cloak standing beside a marble rostra adorned with captured ship prows."
    },
    {
        "id": "027", "name": "Lucius Cornelius Sulla", "base_type": "Object", "type": "Senator", "subtype": "Dictator",
        "cost": "5⚖⚖", "attack": 5, "defense": 4, "combat": "5/4",
        "text": [
            "When Sulla enters play, destroy target Senator and gain 2 Tyranny. Tap: Destroy target tapped Senator (gain 1 Tyranny).",
            "\"No friend ever served me, and no enemy ever wronged me, whom I have not repaid in full.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Sulla",
        "scene": "Cold, imperious Sulla in crimson-and-gold dictatorial cloak pointing toward a marble pillar posted with a wax proscription list."
    },

    # =========================================================================
    # FORCES — Legions, Lictors & Agents (6 cards, IDs 028–033)
    # =========================================================================
    {
        "id": "028", "name": "Consular Lictors", "base_type": "Object", "type": "Force", "subtype": "Guard",
        "cost": "1⚖", "attack": 1, "defense": 3, "combat": "1/3",
        "text": [
            "Tap: Prevent the next 2 damage that would be dealt to target Senator this turn.",
            "\"Twelve lictors bearing the fasces walk before the Consul in majesty of law.\" — Livy"
        ],
        "source": "Livy, Ab Urbe Condita, Book II",
        "scene": "A file of stern Roman lictors in crimson tunics carrying bound birch fasces before the bronze doors of the Curia."
    },
    {
        "id": "029", "name": "Milo's Bodyguards", "base_type": "Object", "type": "Force", "subtype": "Gladiators",
        "cost": "2⚖", "attack": 3, "defense": 2, "combat": "3/2",
        "text": [
            "When Milo's Bodyguards enters play, deal 1 damage to target Force.",
            "\"Along the Appian Way the armed retinues of Milo and Clodius clashed in blood.\" — Cicero"
        ],
        "source": "Cicero, Pro Milone",
        "scene": "Armored gladiator escorts with short swords and round shields guarding a patrician litter on the paved Via Appia."
    },
    {
        "id": "030", "name": "Urban Cohort", "base_type": "Object", "type": "Force", "subtype": "Legion",
        "cost": "2⚖", "attack": 2, "defense": 3, "combat": "2/3",
        "text": [
            "Doesn't tap while defending. Gets +0/+1 while you have 0 Tyranny.",
            "\"Order in the Forum keeps the courts open and the citizens safe.\" — Tacitus"
        ],
        "source": "Tacitus, Annals, Book IV",
        "scene": "Disciplined Roman soldiers in bronze helmets and oval shields standing shoulder to shoulder along a Forum colonnade."
    },
    {
        "id": "031", "name": "Pompeian Veterans", "base_type": "Object", "type": "Force", "subtype": "Legion",
        "cost": "3⚖", "attack": 3, "defense": 3, "combat": "3/3",
        "text": [
            "When Pompeian Veterans attacks a Senator, it gets +1/+0 until end of turn.",
            "\"Hardened by campaigns from Spain to the Euphrates under Magnus.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Pompey",
        "scene": "Scarred Roman legionaries in mail hauberks advancing beneath a weathered silver eagle standard in the Italian hills."
    },
    {
        "id": "032", "name": "Cavalry of Labienus", "base_type": "Object", "type": "Force", "subtype": "Cavalry",
        "cost": "3⚖", "attack": 4, "defense": 2, "combat": "4/2",
        "text": [
            "May attack the turn it enters play.",
            "\"Labienus broke with Caesar and swore his sword to the Republic.\" — Caesar"
        ],
        "source": "Caesar, The Civil War, Book III",
        "scene": "Roman equestrian cavalry in plumed bronze helmets charging across a dusty plain with raised lances."
    },
    {
        "id": "033", "name": "Legio Martia", "base_type": "Object", "type": "Force", "subtype": "Legion",
        "cost": "4⚖⚖", "attack": 4, "defense": 4, "combat": "4/4",
        "text": [
            "When Legio Martia enters play, destroy target Force. If you have 0 Tyranny, draw a card.",
            "\"The Martian Legion marched under the authority of the Senate and People of Rome.\" — Cicero"
        ],
        "source": "Cicero, Third Philippic",
        "scene": "A full Roman legion in crimson tunics and bronze armor forming a disciplined shield wall beneath a gilded Mars banner."
    },

    # =========================================================================
    # PUBLIC WORKS — Path 2 Win Condition (7 cards, IDs 034–040)
    # =========================================================================
    {
        "id": "034", "name": "Aqua Appia", "base_type": "Object", "type": "Public Work", "subtype": "Aqueduct",
        "cost": "2⚖",
        "text": [
            "Public Work (5 in play with 0 Tyranny wins). During your Overhead phase, heal 1 life.",
            "\"Appius Claudius brought pure mountain water into the heart of Rome.\" — Livy"
        ],
        "source": "Livy, Ab Urbe Condita, Book IX",
        "scene": "Monumental travertine stone aqueduct arches carrying glistening mountain water across the sunlit Roman countryside."
    },
    {
        "id": "035", "name": "Via Appia", "base_type": "Object", "type": "Public Work", "subtype": "Road",
        "cost": "2⚖",
        "text": [
            "Public Work (5 in play with 0 Tyranny wins). Tap: Untap target Province.",
            "\"Queen of the Long Roads, binding Rome to Capua and the southern sea.\" — Botsford"
        ],
        "source": "Livy, Ab Urbe Condita, Book IX",
        "scene": "Polygonal basalt paving stones of the Via Appia stretching straight between stone milestones and cypress trees."
    },
    {
        "id": "036", "name": "Basilica Aemilia", "base_type": "Object", "type": "Public Work", "subtype": "Law Court",
        "cost": "3⚖",
        "text": [
            "Public Work (5 in play with 0 Tyranny wins). Tap: Remove 1 Influence counter from target Senator.",
            "\"Under its marbled porticoes, magistrates dispense justice and bankers weigh coin.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Caesar",
        "scene": "A grand two-story marble basilica in the Forum with bronze shields hung along its frieze and citizens gathering in its shade."
    },
    {
        "id": "037", "name": "The Tabularium", "base_type": "Object", "type": "Public Work", "subtype": "Archive",
        "cost": "3⚖",
        "text": [
            "Public Work (5 in play with 0 Tyranny wins). During your Draw phase, look at the top 2 cards and draw 1.",
            "\"Where every bronze tablet of Roman law is kept against the forgetting of ages.\" — Mommsen"
        ],
        "source": "Mommsen, History of Rome, Book IV",
        "scene": "Arched peperino stone arcades of the Tabularium overlooking the Forum, with archivists storing inscribed bronze law tablets."
    },
    {
        "id": "038", "name": "Temple of Concord", "base_type": "Object", "type": "Public Work", "subtype": "Temple",
        "cost": "3⚖⚖",
        "text": [
            "Public Work (5 in play with 0 Tyranny wins). When this enters play, remove 1 Tyranny counter from yourself.",
            "\"Built to heal the rift between patrician and plebeian in the shadow of the Capitol.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Camillus",
        "scene": "A luminous white marble temple beneath the Capitoline slope with olive branches hung across its bronze portal."
    },
    {
        "id": "039", "name": "Pons Sublicius", "base_type": "Object", "type": "Public Work", "subtype": "Bridge",
        "cost": "2⚖",
        "text": [
            "Public Work (5 in play with 0 Tyranny wins). Opposing Forces get -1/-0 when attacking your Senators.",
            "\"Hew down the bridge, Sir Consul, with all the speed ye may!\" — Macaulay"
        ],
        "source": "Macaulay, Lays of Ancient Rome",
        "scene": "The ancient timber-piled bridge spanning the ochre waters of the Tiber toward the Janiculum hill."
    },
    {
        "id": "040", "name": "Cloaca Maxima", "base_type": "Object", "type": "Public Work", "subtype": "Civic Works",
        "cost": "3⚖",
        "text": [
            "Public Work (5 in play with 0 Tyranny wins). Public Works you control cannot be destroyed by Events.",
            "\"The great vaulted drain that turned a marsh into the Forum of the world.\" — Livy"
        ],
        "source": "Livy, Ab Urbe Condita, Book I",
        "scene": "A massive triple-ringed stone Roman archway draining clear water into the Tiber beneath terraced limestone walls."
    },

    # =========================================================================
    # DECREES & SCHEMES — Events (10 cards, IDs 041–050)
    # =========================================================================
    {
        "id": "041", "name": "Senatorial Veto", "base_type": "Event", "type": "Decree", "subtype": "Law",
        "cost": "2⚖",
        "text": [
            "Counter target Decree or Public Work being played.",
            "\"By a single word — Intercedo — the majesty of the Republic halts ambition.\" — Polybius"
        ],
        "source": "Polybius, Histories, Book VI",
        "scene": "A resolute magistrate raising an open palm across the Senate floor as a rival orator lowers his scroll in shock."
    },
    {
        "id": "042", "name": "Filibuster of Cato", "base_type": "Event", "type": "Decree", "subtype": "Oratory",
        "cost": "2⚖",
        "text": [
            "End the current Combat phase. Draw a card.",
            "\"Cato spoke on without pause until the sun set and no vote could lawfully be taken.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Cato the Younger",
        "scene": "Long golden shadows stretching across the marble Curia floor as a lone senator speaks calmly into twilight."
    },
    {
        "id": "043", "name": "Senatus Consultum Ultimum", "base_type": "Event", "type": "Decree", "subtype": "Emergency Decree",
        "cost": "3⚖⚖",
        "text": [
            "Destroy target Senator or Force. Gain 1 Tyranny.",
            "\"Let the Consuls see to it that the Republic suffers no harm.\" — Sallust"
        ],
        "source": "Sallust, Conspiracy of Catiline",
        "scene": "An emergency wax-sealed decree stamped with SPQR handed to armored lictors on the torchlit steps of the Senate."
    },
    {
        "id": "044", "name": "Proscription List", "base_type": "Event", "type": "Decree", "subtype": "Purge",
        "cost": "4⚖⚖",
        "text": [
            "Destroy up to two target Senators. Gain 2 Tyranny.",
            "\"Every morning fresh names were nailed up in the Forum, and no man knew if he would live till dusk.\" — Plutarch"
        ],
        "source": "Plutarch, Life of Sulla",
        "scene": "A crowd of pale citizens staring in silence at a tall whitened board of condemned names posted on a Forum column."
    },
    {
        "id": "045", "name": "Patrician Patronage", "base_type": "Event", "type": "Decree", "subtype": "Influence",
        "cost": "2⚖",
        "text": [
            "Place 2 Influence counters on target rival Senator. (At Influence >= Defense, you sway it.)",
            "\"In the morning salutatio, a hundred clients wait at the patron's door.\" — Botsford"
        ],
        "source": "Botsford, The Roman Assemblies",
        "scene": "A noble senator greeting a line of bowing clients and junior magistrates in a sunlit marble atrium."
    },
    {
        "id": "046", "name": "Oration from the Rostra", "base_type": "Event", "type": "Decree", "subtype": "Oratory",
        "cost": "3⚖",
        "text": [
            "Sway target rival Senator with Defense 2 or less, or place 2 Influence counters on any Senator.",
            "\"Never was a speech delivered in the Forum that moved the hearts of citizens more.\" — Cicero"
        ],
        "source": "Cicero, Philippics",
        "scene": "An orator standing atop the bronze-prowed Rostra addressing a dense sea of toga-clad citizens in the Roman Forum."
    },
    {
        "id": "047", "name": "Censor's Lustrum", "base_type": "Event", "type": "Decree", "subtype": "Reform",
        "cost": "2⚖",
        "text": [
            "Remove all Tyranny counters from yourself. Heal 2 life.",
            "\"Every fifth year the Censors purified the citizen roll and restored the moral order.\" — Livy"
        ],
        "source": "Livy, Ab Urbe Condita, Book I",
        "scene": "White-robed Censors performing a solemn purification ritual with laurel boughs and incense on the Campus Martius."
    },
    {
        "id": "048", "name": "Exile to Rhodes", "base_type": "Event", "type": "Decree", "subtype": "Banishment",
        "cost": "3⚖",
        "text": [
            "Return target paid Senator to its owner's hand. Draw a card.",
            "\"By fire and water he is barred from the city of Rome.\" — Cicero"
        ],
        "source": "Cicero, Letters",
        "scene": "A lone cloaked senator boarding a wooden galley at dusk as the marble silhouette of Rome fades behind him."
    },
    {
        "id": "049", "name": "Ides of March", "base_type": "Event", "type": "Decree", "subtype": "Conspiracy",
        "cost": "3⚖⚖",
        "text": [
            "Destroy target Senator with cost 4 or greater. If its controller had Tyranny, you gain 0 Tyranny; otherwise gain 1 Tyranny.",
            "\"Et tu, Brute? Then fall, Caesar!\" — Shakespeare"
        ],
        "source": "Shakespeare, Julius Caesar, Act III",
        "scene": "Robed senators encircling a fallen general beneath the marble statue of Pompey in the portico of the theater."
    },
    {
        "id": "050", "name": "Augury of the Chickens", "base_type": "Event", "type": "Decree", "subtype": "Omen",
        "cost": "1⚖",
        "text": [
            "Look at the top 3 cards of your deck. Put 1 into your hand and the rest on the bottom.",
            "\"No public business may proceed if the sacred auspices are unpropitious.\" — Polybius"
        ],
        "source": "Polybius, Histories, Book VI",
        "scene": "A robed Roman augur holding a curved wooden lituus staff beside a bronze cage of sacred birds on the Capitol."
    },
]
