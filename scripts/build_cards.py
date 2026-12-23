#!/usr/bin/env python3
"""Generate all 100 JRUCS Rome card YAML files and ROSTER.md from optimates_data.py and populares_data.py."""
import os
import sys

REPO = "/Users/ben/antigravity/rome"
sys.path.insert(0, os.path.join(REPO, "scripts"))

from optimates_data import OPTIMATES_CARDS
from populares_data import POPULARES_CARDS

TYPE_TO_DIR = {
    "Province": "province",
    "Senator": "senator",
    "Force": "force",
    "Public Work": "public-work",
    "Decree": "decree",
}


def yaml_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def build_prompt_lines(card: dict, element: str) -> list[str]:
    name = card["name"]
    ctype = card["type"]
    cost = card.get("cost", "")
    combat = card.get("combat", "")
    scene = card["scene"]
    initial = name[0].upper()
    type_footer = f"{ctype} — {combat}" if combat else ctype

    if element == "Optimates":
        style = [
            "Use an 11:19 vertical Tarot aspect ratio for the output image.",
            "Strictly authentic 1st-century BC Roman Pompeian fresco painting on weathered cream travertine lime plaster with subtle mineral texture and hairline fresco craquelure — NO modern 3D CGI, NO glossy digital fantasy polish, NO clean vector gradients.",
            "Use flat matte mineral fresco pigments (Pompeian ochre, Tyrian senatorial purple, Egyptian blue, olive laurel green, terracotta, chalk white, burnt umber).",
            "Frame the central vertical fresco panel with an authentic Roman geometric mosaic border (interlocking Greek-key meander and braided guilloche in ivory, Tyrian purple, ochre, and charcoal tesserae, crowned by a small carved classical pediment).",
            f"The card name goes in the upper left in classical Roman epigraphic capitals (dark charcoal ink) with a slightly larger Tyrian purple and gold-ochre initial {initial}: {name.upper()}.",
            "Leave the bottom-left corner blank (no cost for a Province)." if not cost else f"The cost goes in the lower left in dark Roman serif calligraphy: {cost}.",
            f"The type line goes in the lower right in dark Roman serif calligraphy: {type_footer}.",
            "Place the text box directly on the weathered cream plaster below the fresco panel with faint hand-ruled terracotta lines, containing the rules text followed by the italicized historical quote.",
            f"Fresco scene: {scene} Painted in authentic 1st-century BC Pompeian fresco brushwork on aged lime plaster.",
            "Frame the entire card with a thin hand-painted dark umber and Tyrian purple outer border.",
        ]
    else:
        style = [
            "Use an 11:19 vertical Tarot aspect ratio for the output image.",
            "Strictly authentic 1st-century BC Roman Pompeian Third Style fresco painting on deep weathered cinnabar-red / terracotta-crimson lime plaster with subtle mineral texture and hairline craquelure — NO modern 3D CGI, NO glossy digital fantasy polish, NO clean vector gradients.",
            "Use luminous matte mineral fresco pigments (warm ochre gold, bone white, bronze, scarlet, obsidian indigo, olive laurel, burnt umber) glowing off the deep Pompeian red plaster.",
            "Frame the central vertical fresco panel with an authentic Roman geometric mosaic border (interlocking Greek-key meander and braided guilloche in bone white, ochre gold, obsidian black, and terracotta tesserae, crowned by a small carved classical pediment).",
            f"The card name goes in the upper left in classical Roman epigraphic capitals (pale ivory-white ink) with a slightly larger burnished gold-ochre initial {initial}: {name.upper()}.",
            "Leave the bottom-left corner blank (no cost for a Province)." if not cost else f"The cost goes in the lower left in pale ivory-white Roman serif calligraphy: {cost}.",
            f"The type line goes in the lower right in pale ivory-white Roman serif calligraphy: {type_footer}.",
            "Place the text box directly on the weathered Pompeian red plaster below the fresco panel with faint pale ochre hand-ruled lines, containing the rules text followed by the italicized historical quote.",
            f"Fresco scene: {scene} Painted in authentic 1st-century BC Pompeian fresco brushwork on aged lime plaster.",
            "Frame the entire card with a thin weathered ochre-gold and bone-white outer border.",
        ]
    return style


def write_card_yaml(card: dict, element: str) -> str:
    el_dir = element.lower()
    sub_dir = TYPE_TO_DIR[card["type"]]
    out_dir = os.path.join(REPO, el_dir, sub_dir)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"{card['name']}.yaml")

    lines = [
        "card:",
        f'  id: "{card["id"]}"',
        f'  name: "{yaml_escape(card["name"])}"',
        f"  element: {element}",
        f'  base_type: {card["base_type"]}',
        f'  type: {card["type"]}',
        f'  subtype: "{yaml_escape(card["subtype"])}"',
    ]
    if "cost" in card and card["cost"] != "":
        lines.append(f'  cost: "{yaml_escape(card["cost"])}"')
    if "attack" in card:
        lines.append(f'  attack: {card["attack"]}')
        lines.append(f'  defense: {card["defense"]}')
        lines.append(f'  combat: "{card["combat"]}"')

    lines.append("  text:")
    for t in card["text"]:
        lines.append(f'    - "{yaml_escape(t)}"')
    lines.append(f'  source: "{yaml_escape(card["source"])}"')
    lines.append("  prompt:")
    for p in build_prompt_lines(card, element):
        lines.append(f'    - "{yaml_escape(p)}"')

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return out_path


def write_roster_md(opt_cards, pop_cards):
    out = [
        "# Rome — Complete 100-Card Roster",
        "",
        "Two 50-card decks: **Optimates (`⚖`, #001–#050)** and **Populares (`⚑`, #051–#100)**.",
        "",
    ]
    for title, cards in [("Optimates (`⚖`) — Cards #001–#050", opt_cards), ("Populares (`⚑`) — Cards #051–#100", pop_cards)]:
        out.append(f"## {title}")
        out.append("")
        out.append("| ID | Name | Type | Cost | Stats | Rules |")
        out.append("| :--- | :--- | :--- | :---: | :---: | :--- |")
        for c in cards:
            cost = c.get("cost", "—")
            stats = c.get("combat", "—")
            rules = c["text"][0].replace("|", "\\|")
            out.append(f"| `{c['id']}` | **{c['name']}** | {c['type']} ({c['subtype']}) | `{cost}` | `{stats}` | {rules} |")
        out.append("")

    with open(os.path.join(REPO, "ROSTER.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def main():
    all_ids = set()
    all_names = set()
    written = 0

    for element, cards in [("Optimates", OPTIMATES_CARDS), ("Populares", POPULARES_CARDS)]:
        assert len(cards) == 50, f"Expected 50 {element} cards, got {len(cards)}"
        for c in cards:
            assert c["id"] not in all_ids, f"Duplicate ID: {c['id']}"
            assert c["name"] not in all_names, f"Duplicate name: {c['name']}"
            all_ids.add(c["id"])
            all_names.add(c["name"])
            write_card_yaml(c, element)
            written += 1

    write_roster_md(OPTIMATES_CARDS, POPULARES_CARDS)
    print(f"Successfully generated {written} unique card YAML files and ROSTER.md!")


if __name__ == "__main__":
    main()
