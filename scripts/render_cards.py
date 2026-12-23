#!/usr/bin/env python3
"""Batch-render all 100 JRUCS Rome Tarot cards (2K, 9:16) using gemini-api."""
import argparse
import concurrent.futures
import glob
import os
import re
import subprocess
import sys
import time

REPO = "/Users/ben/antigravity/rome"
GEMINI_BIN = "/Users/ben/.local/bin/gemini-api"
OPTIMATES_REF = os.path.join(REPO, "prototypes/Marcus Tullius Cicero.jpg")
POPULARES_REF = os.path.join(REPO, "prototypes/Gaius Julius Caesar.jpg")

SKIP_EXISTING = {
    "optimates/senator/Marcus Tullius Cicero.jpg",
    "populares/senator/Gaius Julius Caesar.jpg",
}


def parse_card_yaml(path: str) -> dict:
    text = open(path, encoding="utf-8").read()

    def get_scalar(key: str) -> str:
        m = re.search(rf"^  {key}:\s*(.+)$", text, re.M)
        if not m:
            return ""
        v = m.group(1).strip()
        if v.startswith('"') and v.endswith('"'):
            v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        return v

    def get_list(key: str) -> list[str]:
        m = re.search(rf"^  {key}:\n((?:    - .+\n?)+)", text, re.M)
        if not m:
            return []
        items = []
        for line in m.group(1).splitlines():
            v = line.strip()[2:].strip()
            if v.startswith('"') and v.endswith('"'):
                v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
            items.append(v)
        return items

    return {
        "id": get_scalar("id"),
        "name": get_scalar("name"),
        "element": get_scalar("element"),
        "type": get_scalar("type"),
        "subtype": get_scalar("subtype"),
        "cost": get_scalar("cost"),
        "combat": get_scalar("combat"),
        "text": get_list("text"),
        "prompt": get_list("prompt"),
    }


def build_prompt(card: dict) -> str:
    name = card["name"]
    element = card["element"]
    ctype = card["type"]
    cost = card["cost"]
    combat = card["combat"]
    text_lines = card["text"]
    initial = name[0].upper()

    scene = ""
    for p in card["prompt"]:
        if p.startswith("Fresco scene:"):
            scene = p.replace("Fresco scene:", "").strip()
            break

    if len(text_lines) >= 2:
        rules_line, flavor_line = text_lines[0], text_lines[1]
    else:
        rules_line, flavor_line = "", text_lines[0] if text_lines else ""

    type_footer = f"{ctype} — {combat}" if combat else ctype
    cost_footer = (
        "Bottom left corner: leave completely blank with NO cost or symbols (this is a Province)."
        if not cost
        else f"Bottom left corner: render EXACTLY the cost '{cost}' (exact digits and exact count of faction symbols, nothing extra)."
    )
    text_block = (
        f"Rules text: {rules_line} Italicized flavor quote below: {flavor_line}"
        if rules_line
        else f"Italicized flavor quote: {flavor_line}"
    )

    if element == "Optimates":
        return (
            f"Create a new vertical 9:16 Tarot-sized trading card matching the EXACT visual style, weathered cream travertine plaster texture, "
            f"Tyrian-purple and gold mosaic guilloche border, classical pediment, typography, and authentic 1st-century BC Pompeian fresco brushwork "
            f"of the attached reference card—replacing all text and the central fresco scene with this new card's content. "
            f"Do NOT copy the character or text from the reference card. "
            f"Upper left header in dark charcoal Roman epigraphic capitals with a larger Tyrian-purple and gold initial {initial}: {name.upper()}. "
            f"Central vertical fresco panel inside the Roman mosaic border: {scene} "
            f"Lower text box on the weathered cream plaster with crisp dark serif text: {text_block} "
            f"{cost_footer} Bottom right in dark Roman serif: {type_footer}. "
            f"Spell every single word and symbol accurately and legibly."
        )
    else:
        return (
            f"Create a new vertical 9:16 Tarot-sized trading card matching the EXACT visual style, deep weathered Pompeian cinnabar-red fresco plaster texture, "
            f"bone-white and ochre-gold mosaic guilloche border, classical pediment, typography, and authentic 1st-century BC Pompeian fresco brushwork "
            f"of the attached reference card—replacing all text and the central fresco scene with this new card's content. "
            f"Do NOT copy the character or text from the reference card. "
            f"Upper left header in pale ivory-white Roman epigraphic capitals with a larger burnished gold initial {initial}: {name.upper()}. "
            f"Central vertical fresco panel inside the Roman mosaic border: {scene} "
            f"Lower text box on the weathered Pompeian red plaster with crisp pale ivory-white serif text: {text_block} "
            f"{cost_footer} Bottom right in pale ivory-white Roman serif: {type_footer}. "
            f"Spell every single word and symbol accurately and legibly."
        )


def render_one(yaml_path: str, force: bool = False) -> tuple[str, str, str]:
    rel_jpg = os.path.relpath(yaml_path, REPO).replace(".yaml", ".jpg")
    out_jpg = os.path.join(REPO, rel_jpg)

    if not force and os.path.exists(out_jpg) and rel_jpg in SKIP_EXISTING:
        return ("SKIP", rel_jpg, "finalized prototype")
    if not force and os.path.exists(out_jpg) and os.path.getsize(out_jpg) > 50000:
        return ("SKIP", rel_jpg, "already exists")

    card = parse_card_yaml(yaml_path)
    prompt = build_prompt(card)
    ref_img = OPTIMATES_REF if card["element"] == "Optimates" else POPULARES_REF

    cmd = [
        GEMINI_BIN, "image",
        "-m", "gemini-nano-banana-2.1",
        "--image-size", "2K",
        "--aspect-ratio", "9:16",
        "--output-mime-type", "image/jpeg",
        "-i", ref_img,
        "--out", out_jpg,
        prompt,
    ]

    last_err = ""
    for attempt in range(1, 4):
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
            if proc.returncode == 0 and os.path.exists(out_jpg) and os.path.getsize(out_jpg) > 50000:
                return ("OK", rel_jpg, f"{os.path.getsize(out_jpg)//1024} KB")
            last_err = (proc.stderr or proc.stdout).strip()[:240]
        except Exception as e:
            last_err = str(e)
        time.sleep(attempt * 3)
    return ("FAIL", rel_jpg, last_err)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--only", nargs="*", help="Specific relative yaml paths to render")
    args = parser.parse_args()

    if args.only:
        yamls = [os.path.join(REPO, p) for p in args.only]
    else:
        yamls = sorted(
            glob.glob(os.path.join(REPO, "optimates/*/*.yaml"))
            + glob.glob(os.path.join(REPO, "populares/*/*.yaml"))
        )

    print(f"Found {len(yamls)} card YAML files. Starting {args.workers}-worker 2K batch render...", flush=True)
    ok_cnt = skip_cnt = fail_cnt = 0
    failed = []
    t0 = time.time()

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(render_one, y, args.force): y for y in yamls}
        for i, fut in enumerate(concurrent.futures.as_completed(futs), start=1):
            status, rel, info = fut.result()
            if status == "OK":
                ok_cnt += 1
            elif status == "SKIP":
                skip_cnt += 1
            else:
                fail_cnt += 1
                failed.append((rel, info))
            print(f"[{i:03d}/{len(yamls)}] {status:4s} {rel} ({info})", flush=True)

    elapsed = int(time.time() - t0)
    print(f"\nDONE in {elapsed}s — OK: {ok_cnt}, SKIP: {skip_cnt}, FAIL: {fail_cnt}", flush=True)
    if failed:
        print("Failed cards:", flush=True)
        for rel, err in failed:
            print(f"  - {rel}: {err}", flush=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
