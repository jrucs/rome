# Rome — Game Design Document

A JRUCS card set (**100 unique cards**, two 50-card decks: **Optimates `⚖`** vs. **Populares `⚑`**) about the struggle to control the **Roman Senate**.

---

## Setup: The Starting Senators

- Each player begins the game with **5 zero-cost Senators** already in play on their side of the Curia (*Pedarii* / junior senators).
- Each player draws a **10-card starting hand** from the remaining 45 cards of their 50-card deck.
- Decks also contain **non-zero-cost Senators** (named statesmen, generals, tribunes, and patrician heavyweights) that you pay to play later—reinforcing your Senate bench and unlocking faction abilities.
- Senators are **Objects** that can be **tapped** for votes/resources, **swayed** (taken control of by a rival), **protected**, or **killed**.

---

## Three Win Conditions

| Path | Name | How You Win | Core Playstyle |
| :--- | :--- | :--- | :--- |
| **Path 1** | **Imperator** *(Become Emperor)* | **Kill the competition** — eliminate all opposing Senators so no rival has any Senators left in play. | Legions, proscriptions, assassinations, street violence, crossing the Rubicon. Fast and brutal, but generates **Tyranny**. |
| **Path 2** | **Res Publica** *(Fair Governance & Public Works)* | **Build Rome's Golden Age** — have **5 Public Works** in play (e.g., Aqueduct, Via Appia, Grain Fleet, Basilica, Harbor) while maintaining Fair Governance (0 Tyranny, and at least 1 Senator alive). | Civic construction, fair laws, honest censors, trade & alliances during the Overhead phase. Public Works are physical **Object** cards on the table that also buff/protect your board. |
| **Path 3** | **Princeps Senatus** *(Control the Senate)* | **Take control of the others** — sway/steal opposing Senators across the aisle until you control all Senators in play (or control **10+ Senators**). | Patronage, bribery, *cursus honorum* appointments, rhetoric, blackmail, and coalition-building. Wins the chamber without bloodshed. |

### Strategic Triangle

- **Path 1 (Kill) vs. Path 3 (Control):** Assassinating a Senator erases the influence a rival spent swaying them—but killing Senators also destroys their abilities and generates Tyranny.
- **Path 2 (Public Works) vs. Path 1 (Kill):** Public Works sit right on the board (and require 0 Tyranny + a living Senate), so they can be protected, taxed, vetoed, or razed in a civil war—no abstract victory track needed.
- **Path 2 (Public Works) vs. Path 3 (Control):** While you spend turns building aqueducts and courts, a schemer can quietly buy up your Senators and veto your projects—so you still must contest the Curia.

---

## Factions: Optimates (`⚖`) vs. Populares (`⚑`)

### Optimates (`⚖`) — *Tradition, Law, Institutional Power*
- **Historical Roster:** Cicero, Cato the Younger, Pompey Magnus, Sulla, Marcus Junius Brutus, Bibulus, Scipio Nasica, Hortensius.
- **Identity:** *Mos maiorum* (ancestral custom), the courts, Censors, aristocratic patronage, filibusters, and constitutional vetoes—with Sulla's proscriptions and *Senatus Consultum Ultimum* as their ruthless fallback.
- **Strengths:** Clean vetoes/removal, defensive lictors, Senator protection, strong civic laws, and patrician patronage to sway backbenchers.

### Populares (`⚑`) — *Reform, Crowd, Ambition*
- **Historical Roster:** Julius Caesar, Tiberius & Gaius Gracchus, Gaius Marius, Marcus Licinius Crassus, Mark Antony, Publius Clodius, Catiline.
- **Identity:** Tribunes of the Plebs, grain doles, agrarian reform, equestrian wealth, urban crowds, and veteran legions loyal to their general rather than the Senate.
- **Strengths:** Fast resource bursts (Crassus's gold, provincial loot), aggressive legions, populist public works (grain fleets, baths, roads), and high-impact bribes/demagoguery to flip Senators.

---

## Proposed 50-Card Deck Blueprint (Per Faction)

| Category | Type | Count | Role |
| :--- | :--- | :---: | :--- |
| **Provinces** | Object | 14 | Tap to produce `⚖` or `⚑` (and occasional civic/military perks) |
| **Starting Senators (Cost 0)** | Object | 5 | Start in play at game setup; tap for votes, defend, or get swayed/killed |
| **Paid Senators (Cost 1–5)** | Object | 8 | Named historical statesmen & powerhouses played from hand |
| **Forces (Legions & Agents)** | Object | 6 | Combat units, bodyguards, lictors, assassins, and street gangs |
| **Public Works** | Object | 7 | Civic monuments & infrastructure (5 in play + 0 Tyranny wins Path 2) |
| **Decrees & Schemes** | Event | 10 | Laws, vetoes, bribes, proscriptions, omens, and conspiracies |
| **Total** | | **50** | **100 unique cards across both decks** |

---

## Shared Mechanics (JRUCS-Native)

- **Glass Counters:** Used for **Influence** placed on Senators to sway them across the aisle, and **Tyranny** counters.
- **Overhead Phase:** Collect bonuses from controlled Senators and Public Works, pay Legion upkeep, and negotiate/trade tokens.
- **The Consulship:** Whoever controls the most Senators at the start of a round holds the **Consulship** (e.g., draw 1 extra card or veto 1 Event).
- **Tyranny:** Gained when you kill a Senator via Proscription/Assassination or march a Legion inside the *Pomerium*. Having Tyranny blocks a **Path 2 (Fair Governance)** victory until cleared by a Reform/Atonement card (e.g., *Censor's Lustrum* or *Restitutio*).
