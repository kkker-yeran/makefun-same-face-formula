# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

Writes one reusable AI image formula (957 characters) that locks a named
character's face, a fixed style, and a fixed lighting spec at once, with a
fill-in prompt template, three example scenes, negative prompts, seed/weight
advice, and a quality checklist for likeness drift, light mismatch, and
palette creep.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` and prints it. Use `--output PATH` for another
destination:

```sh
python3 main.py --output /tmp/entry.txt
```

Python 3 standard library only.
