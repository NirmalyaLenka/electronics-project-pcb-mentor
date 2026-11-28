# Using This Repo

## As a reference while designing

Each `docs/` page is self-contained — you don't need to read the whole repo
to use one page. Start from the component or topic you're working on, check
the table/formula, and follow the citation if you need the full datasheet
section.

## As a starting point for a new project

Copy the structure under [`projects/blinking-led-button/`](../projects/blinking-led-button)
or [`projects/bluetooth-sensor-node/`](../projects/bluetooth-sensor-node):

```
projects/<your-project>/
├── README.md       overview, schematic description, build + bring-up steps
├── schematic.svg   schematic image
└── bom.csv         bill of materials with part numbers and links
```

## Verifying a number before you trust it

Every specific value in `docs/` (a current draw, a clock speed, a trace
width) is either:

- **Cited** — attributed to a datasheet or standard in the same sentence/
  paragraph, or
- **Marked as calculated** — explicitly called an estimate from a formula or
  calculator, with the formula's source given.

If you find a number with neither, open an issue using the bug report
template — that's a documentation bug.

## Where the Claude Skill fits in

[`electronics-pcb-mentor-skill/`](../electronics-pcb-mentor-skill) packages
this same reference material so Claude can answer design questions from it
directly, rather than from general training knowledge. It's meant to be
accurate to what's actually in `docs/`, not a separate source of truth — if
the skill and the docs ever disagree, the docs (and their citations) win.


Before you order a board, use [`design-review-checklist.md`](design-review-checklist.md). For component specifications and measurements, follow [`sources-and-claims.md`](sources-and-claims.md). The supplied SVGs are illustrative, not manufacturing outputs.
