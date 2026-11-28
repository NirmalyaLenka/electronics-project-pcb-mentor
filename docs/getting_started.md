# Getting Started

## Tools

| Tool | Version | Used for |
|---|---|---|
| [KiCad](https://www.kicad.org/) | 7.0+ | Schematic capture, PCB layout, DRC |
| Python | 3.9+ | `scripts/trace_calc.py`, test suite |
| A serial terminal (e.g. `screen`, PuTTY, Arduino IDE Serial Monitor) | any | Debug output from the reference projects |

## Repo layout

```
electronics-project-pcb-mentor/
├── docs/          reference pages (one topic per file)
├── assets/        logo, diagrams, example board images
├── scripts/       trace_calc.py and other runnable tools
├── tests/         pytest suite for scripts/
├── projects/      complete reference builds (schematic + BOM + steps)
└── electronics-pcb-mentor-skill/   Claude Skill built on this content
```

## Suggested reading order

If you're new to PCB design rather than just microcontrollers:

1. [`microcontrollers.md`](microcontrollers.md) — pick a chip
2. [`power-management.md`](power-management.md) — size your regulator before you lay anything out
3. [`pcb-routing.md`](pcb-routing.md) — ground planes, net classes, trace width
4. [`connectors-passives.md`](connectors-passives.md) and [`protection-circuits.md`](protection-circuits.md) — the parts around your MCU
5. One of [`projects/`](../projects) — see the above applied end to end

## Running the trace-width calculator

```bash
python3 scripts/trace_calc.py --current 1.5 --temp-rise 20 --copper-oz 1 --layer external
```

See [`pcb-routing.md`](pcb-routing.md) for what the flags mean and where the
underlying formula comes from.

## Running the tests

```bash
pip install pytest
pytest tests/ -v
```
