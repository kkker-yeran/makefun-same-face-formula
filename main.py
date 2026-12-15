#!/usr/bin/env python3
"""Write one reusable AI image formula locking face, style, and light."""
import argparse
import os
import sys

SECTIONS = [
    ("CHAR", "Mara Voss,34:long-oval face,high cheekbones,straight nose,full lower lip,green almond eyes,left-brow scar,black chin bob,center-part,right-jaw mole"),
    ("STYLE", "matte gouache editorial,muted teal-rust,paper grain,soft ink contours,no photorealism"),
    ("LIGHT", "left window 45deg,warm 3200K key,cool teal fill,soft right-cheek shadow,catchlight10"),
    ("PROMPT", '"[CHAR],[STYLE],[LIGHT],{outfit},{scene},{action},{mood},bust 4:5 --seed 481516 --cref {ref} --cw 85 --s 250"'),
    ("SLOTS", "edit only {outfit}|{scene}|{action}|{mood};paste CHAR/STYLE/LIGHT verbatim"),
    ("EX1", "rust coat|cafe dawn|holding cup|tired smile;scar/mole/bob hold"),
    ("EX2", "teal coat|rain market|buying oranges|laughing;face+left key hold"),
    ("EX3", "cream sweater|night train|window reflection|pensive;eyes/grain hold"),
    ("NEG", "no morph,age/hair change,beauty filter,extra fingers,neon,flash,drift"),
    ("SEED", "fix seed+ref,batch4 keep1;drift:raise --cw85>95,lower --s250>150"),
    ("CHECK", "scar+mole|chin bob|green eyes|teal-rust|left warm/cool|grain+ink;no scar/mole or fail2=regen"),
]


def build():
    names = [name for name, _ in SECTIONS]
    assert len(names) == len(set(names)), "duplicate section"
    assert {"CHAR", "STYLE", "LIGHT", "EX1", "EX2", "EX3", "CHECK"} <= set(names)
    assert all(text.strip() == text and text for _, text in SECTIONS), "blank/padded section"
    lines = [f"{name}={text}" for name, text in SECTIONS]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 1000, f"length {len(text)} outside 1-1000"
    assert all(line == line.rstrip() for line in text.splitlines()), "trailing space"
    assert "Mara Voss" in text and "{scene}" in text and "CHECK=" in text
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args()
    text = build()
    directory = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(directory, exist_ok=True)
    with open(args.output, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(args.output, 0o644)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
