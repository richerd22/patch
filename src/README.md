# The Patch - source

`build.py` turns `content/` into the static site at the repo root.

    STRICT=1 python3 src/build.py
    python3 src/og.py <row count> <source count>
    python3 src/meta_pixel.py . --pixel 2368576097306858
    python3 src/check.py

Needs `pip install markdown pillow`.

- `content/chapters.json` - chapter order, slugs, parts, descriptions, front-page buttons.
- `content/parts/NN-slug.md` - one chapter each. Tables use the markers below.
- `content/frag/*-sources.tsv` - key, title, URL, kind, date opened. Footnotes are `[^key]`.
- `content/STATE.md` - what is done and what is open. Read first, update last.

A table is a marker line, then a markdown table. The first column is the row id. The last column, `Source`, holds source keys.

    [[TABLE:no-sound|No sound]]
    | id | Symptom | Likely cause | First try | Next try | Source |

`[[TREE:id|Title]]` takes `id | Ask | Yes | No | Source`. A Yes or No cell starting `> id` jumps to that step.

Every table is also written to the repo root as `<table id>.json`, one object per row. `rows.json` has all of them.
Row ids are permanent. Other products and shared links point at them.

STRICT fails on: an unknown source key, a row with no source, a repeated row id, an em or en dash, a banned phrase.
