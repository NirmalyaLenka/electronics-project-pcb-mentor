# Release checks — 2026-11-28

## Checks performed on this source package

- Python test suite: **17 passed**.
- Relative Markdown links: checked by automated test; no broken local links found.
- SVG files: parsed as well-formed XML by automated test.
- Trace calculator: valid worked examples and invalid/non-finite inputs covered by tests.
- Citation metadata: confirms the intended author name is Nirmalya Lenka.

## Checks not performed

- The BLE Arduino sketch was not compiled against a particular ESP32 Arduino core/board package in this environment. Confirm core/library compatibility and compile it for the exact board you own.
- No hardware bench testing, current measurement, thermal measurement, or battery-runtime measurement was performed.
- No KiCad executable was available for ERC/DRC checks. This release intentionally does not claim native KiCad schematic/PCB files or fabrication-ready Gerbers; SVGs are illustrations only.
- The GitHub Actions workflow has not been run on GitHub as part of this packaging operation.

Do not convert a passing documentation/script test suite into a claim that the electronics examples have been validated in hardware.
