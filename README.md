<div align="center">
  <img src="assets/logo.svg" alt="Electronics & PCB Mentor logo" width="180" />
  <h1>Electronics &amp; PCB Mentor</h1>
  <p><strong>A practical, source-conscious guide from breadboard ideas to PCB design.</strong></p>
  <p>Component selection · Schematics · Power budgeting · PCB routing · Bring-up</p>
  <img src="assets/pcb-trace-animation.gif" alt="Decorative animation of abstract PCB-style traces around a controller; concept art, not a board layout" width="520" />
  <p><sub>Visual concept only — see the status note below for the actual CAD deliverables included.</sub></p>
</div>

This repository is an educational reference for electronics students and makers. It combines component/driver guides, a tested Python trace-width estimator, two reference project write-ups, checklists, and a Claude Skill. The aim is to teach sound design decisions, not to replace datasheets, standards, or engineering review.

> **Important status note:** the included schematic/board SVGs are illustrative drawings. This release does **not** include validated native KiCad `.kicad_sch`/`.kicad_pcb` design projects, production Gerbers, fabricated-board evidence, or bench-tested hardware claims. Do not treat the examples as ready-to-order manufacturing packages. See [`docs/design-review-checklist.md`](docs/design-review-checklist.md) before fabricating any design.

## Explore the repository

| Path | Contents |
|---|---|
| [`docs/getting_started.md`](docs/getting_started.md) | Tools and how to work through the material |
| [`docs/microcontrollers.md`](docs/microcontrollers.md) | MCU and development-board selection |
| [`docs/sensors.md`](docs/sensors.md) | Common sensors, interfaces, and selection notes |
| [`docs/communication.md`](docs/communication.md) | UART, I²C, SPI, BLE, Wi-Fi, and LoRa |
| [`docs/motor-drivers.md`](docs/motor-drivers.md) | H-bridges, driver selection, and MOSFET basics |
| [`docs/power-management.md`](docs/power-management.md) | LDOs, switching regulators, sleep current, and energy budgets |
| [`docs/pcb-routing.md`](docs/pcb-routing.md) | Ground planes, net classes, trace-width estimates, and layout |
| [`docs/connectors-passives.md`](docs/connectors-passives.md) | Connectors, resistors, capacitors, and inductors |
| [`docs/batteries.md`](docs/batteries.md) | Cell chemistry, charging, protection, and fuel gauging |
| [`docs/displays.md`](docs/displays.md) | OLED, TFT, LCD, and addressable LED displays |
| [`docs/protection-circuits.md`](docs/protection-circuits.md) | ESD, reverse polarity, flyback, and surge protection |
| [`docs/debugging-programming.md`](docs/debugging-programming.md) | Programmers, debug headers, and staged bring-up |
| [`docs/design-review-checklist.md`](docs/design-review-checklist.md) | Review before ordering or powering hardware |
| [`docs/sources-and-claims.md`](docs/sources-and-claims.md) | Citation and evidence policy for technical claims |
| [`scripts/trace_calc.py`](scripts/trace_calc.py) | IPC-2221 curve-fit trace-width estimate plus DC loss estimate |
| [`projects/`](projects/) | LED/button and BLE sensor-node reference write-ups |
| [`electronics-pcb-mentor-skill/`](electronics-pcb-mentor-skill/SKILL.md) | Claude Skill and packaged reference guidance |
| [`CHANGELOG.md`](CHANGELOG.md) | Changes by release |
| [`SECURITY.md`](SECURITY.md) | Safety/security report guidance |
| [`RELEASE_CHECKS.md`](RELEASE_CHECKS.md) | What was tested and what remains unverified |
| [`PUBLISH_TO_GITHUB_WINDOWS.md`](PUBLISH_TO_GITHUB_WINDOWS.md) | Windows PowerShell publishing steps |

## Quick start

### 1. Get the repository

```powershell
git clone https://github.com/NirmalyaLenka/electronics-project-pcb-mentor.git
cd electronics-project-pcb-mentor
```

### 2. Run the trace-width estimator

Python 3.9+ is required. Example for 1.5 A, a 20 °C allowed rise, 1 oz/ft² copper, and an external layer:

```powershell
python scripts/trace_calc.py --current 1.5 --temp-rise 20 --copper-oz 1 --layer external
python scripts/trace_calc.py --current 1.5 --temp-rise 20 --copper-oz 1 --layer external --length-mm 80
```

The second command also estimates DC resistance, voltage drop, and power loss at the supplied length. The temperature rise and copper assumptions are inputs, not automatically safe values. See [`docs/pcb-routing.md`](docs/pcb-routing.md).

### 3. Run tests

```powershell
python -m pip install pytest
python -m pytest tests/ -v
```

### 4. Learn the workflow

Start at [`docs/getting_started.md`](docs/getting_started.md), then use [`docs/design-review-checklist.md`](docs/design-review-checklist.md) whenever a design moves toward fabrication.

## Install the Claude Skill

The repository contains `electronics-pcb-mentor-skill/SKILL.md` and packaged references for safety/evidence, component selection, and design review. For the most complete guidance, keep the Skill alongside the repository docs or provide the repository files to the assistant. Standalone installation only has the references inside the Skill directory; it cannot automatically read files elsewhere on your computer.

## Evidence and safety policy

- Use exact manufacturer part numbers and official datasheets for electrical limits and footprints.
- Separate specifications, estimates, simulations, and measurements.
- No universal battery charge-rate assumption; follow cell and charger ratings.
- Trace widths from IPC-2221 are estimates, not a full thermal model or a safety certification.
- Mains/high-voltage, high-energy battery, medical, automotive, and other safety-critical designs require applicable standards and qualified review.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). New claims should be sourced; mark estimates clearly; do not submit invented test results or imply an SVG is a manufacturing-ready board.

## Contact

Maintainer: **Nirmalya Lenka** (`@NirmalyaLenka`)  
Questions and corrections: [carmodbhai@gmail.com](mailto:carmodbhai@gmail.com)

## Licence

Code under `scripts/`, `tests/`, and workflow configuration is MIT-licensed; original documentation, project write-ups, Skill instructions, and diagrams are generally CC BY-SA 4.0 unless a file states otherwise. See [`LICENSE`](LICENSE) and [`LICENSE-DOCS`](LICENSE-DOCS), and respect third-party notices for datasheets and other source material.

## Citation

See [`CITATION.cff`](CITATION.cff).

## Maintenance & verification audit

- **Audit date:** 1 January 2027.
- **Repository integrity tests:** commit [`218fd3d`](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/commit/218fd3da0d28b78918f8031889bad247b6b484c0) added `tests/test_repo_integrity.py`, covering relative Markdown links, SVG XML parsing, and citation owner metadata. The diff was inspected; these tests were not independently executed during this audit.
- **CI/status for the test commit:** no combined status checks or push-triggered workflow runs were returned for `218fd3d`. This is missing evidence, not proof that CI is absent.
- **CI/status for the prior README audit commit:** the push-triggered `CI` workflow for [`bf1422f`](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/commit/bf1422f6274f1c7c7f52e0aa072fb6164dd2c58e) completed successfully (run [50815268448](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/actions/runs/50815268448)). This verifies that workflow run only; it does not mean tests were manually rerun during this audit.
- **CI/status for the 25 December README audit commit:** the push-triggered `CI` workflow for [`767c049`](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/commit/767c0495b45201a0c9fec2eca44edf8a8b270796) completed successfully (run [51596948671](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/actions/runs/51596948671)). This verifies that workflow run only; no tests were independently rerun.
- **CI/status for the 25 December audit-record commit:** the push-triggered `CI` workflow for [`0a86fd9`](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/commit/0a86fd90bd685457af5298ba26abbae3d56ac2cc) completed successfully (run [51798141025](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/actions/runs/51798141025)). This verifies that workflow run only; no tests were independently rerun.
- **CI/status for the 26 December audit-record commit:** the push-triggered `CI` workflow for [`8d65224`](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/commit/8d65224ddaed53849dec63aeb156f5a4c197e3e0) completed successfully (run [51957448579](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/actions/runs/51957448579)). This verifies the workflow run only; no tests were independently rerun.
- **CI/status for the 27 December audit-record commit:** the push-triggered `CI` workflow for [`3d22d40`](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/commit/3d22d40d216b68cf0074d03ce1554c4943794e46) completed successfully (run [52118180915](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/actions/runs/52118180915)). This verifies that workflow run only; no tests were independently rerun.
- **CI/status for the 28 December audit-record commit:** the push-triggered `CI` workflow for [`70e490a`](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/commit/70e490a19a7df02e2a4da5d66f155fa455e42643) completed successfully (run [52313872231](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/actions/runs/52313872231)). This verifies the workflow run only; no tests were independently rerun.
- **CI/status for the 30 December audit-record commit:** the push-triggered `CI` workflow for [`7c7219f`](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/commit/7c7219f0abb3d3e8fbde7e17e7ae8de3666b3ea2) completed successfully (run [52767589145](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/actions/runs/52767589145), 30 December 2026). This verifies the workflow run only; no tests were independently rerun.
- **CI/status for the 31 December audit-record commit:** the push-triggered `CI` workflow for [`35c3e22`](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/commit/35c3e224452e25b700619d5a06f20929c016eaf9) completed successfully (run [52975166025](https://github.com/NirmalyaLenka/electronics-project-pcb-mentor/actions/runs/52975166025), checked 1 January 2027). This verifies the workflow run only; no tests were independently rerun.
 - **Scope:** documentation, commit metadata/diff, and available CI evidence reviewed. No application tests, local builds, or hardware checks were run during this audit.
