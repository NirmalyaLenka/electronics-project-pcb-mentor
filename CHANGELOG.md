# Changelog

## 1.1.0 — 2026-11-28

- Corrected citation metadata to identify Nirmalya Lenka.
- Split code and documentation licence notices for clarity.
- Removed the unsafe universal 1C battery charging default and clarified charger/protection-module limitations.
- Replaced the BLE sensor-node example's 300 ms/temperature-only approach with a CRC-checked SHT31 read, temperature and humidity GATT characteristics, and an explicit connection window.
- Corrected the BLE example's battery-life assumptions and marked runtime as unverified until measured on the target board.
- Hardened trace-calculator argument validation and expanded automated tests.
- Added design-review and evidence/source policies, standalone Skill reference notes, and Windows GitHub publishing instructions.
- Clarified that current SVGs are illustrative and not native KiCad/manufacturing files.
