# Reference project: BLE Temperature/Humidity Sensor Node

A battery-powered ESP32-C3 + SHT31 reference build. It reads temperature and relative humidity over I²C, exposes both readings as standard Bluetooth Low Energy (BLE) GATT characteristics, then enters deep sleep. This is a **learning/reference design**, not a validated battery-life product.

> **Hardware status:** the SVG is an illustrative wiring diagram, not a native KiCad schematic or fabrication-ready PCB. This repository's firmware has not been compiled on every ESP32-C3 board variant or bench-tested against hardware. Verify board pin mappings and library compatibility before wiring or ordering a board.

## Circuit and bill of materials

- Wiring concept: [`schematic.svg`](schematic.svg)
- BOM: [`bom.csv`](bom.csv)
- Firmware: [`firmware/BleSensorNode.ino`](firmware/BleSensorNode.ino)

The concept is a single-cell Li-ion/LiPo battery feeding an appropriate charger/protection arrangement, an ESP32-C3 board, and an SHT31 sensor on I²C. **Do not assume every TP4056-labelled module includes battery protection.** Check the exact module schematic, charge-current setting, thermal limits, and cell compatibility. Set the I²C pins for your specific ESP32-C3 board.

## What the firmware does

1. Issues an SHT31 single-shot measurement command.
2. Reads the six-byte result and checks both CRC bytes.
3. Converts the raw values into °C and %RH.
4. Exposes temperature (`0x2A6E`, signed hundredths of a degree Celsius) and humidity (`0x2A6F`, unsigned hundredths of a percent) under the Environmental Sensing service (`0x181A`).
5. Advertises a connectable GATT service for 10 seconds, then disables BLE and enters a timer deep-sleep interval.

The phone or BLE client must **connect during the advertising window** to read these values. This sketch does not place the readings into the advertising packet. For initial testing, increase `ADVERTISING_WINDOW_MS` to 30,000 or more, and only shorten it after confirming your client can connect reliably.

## Build and test

1. Install the Espressif Arduino core for ESP32 and open `firmware/BleSensorNode.ino` in Arduino IDE.
2. Select the exact ESP32-C3 board you own. Confirm the board's I²C SDA/SCL defaults or edit the code to call `Wire.begin(SDA_PIN, SCL_PIN)` with valid pins for that board.
3. Install/use the BLE APIs supplied by the selected ESP32 Arduino core. API differences between core versions may require small compatibility adjustments.
4. Wire the SHT31 to the board's correct logic voltage, SDA, SCL, and ground. Confirm the sensor address (normally `0x44`, alternate `0x45` when configured accordingly).
5. Keep serial monitoring enabled for initial testing. A failed I²C transaction or CRC causes the sketch to skip BLE advertising for that cycle.
6. Use a BLE scanner/client app to find `PCB-Mentor-Sensor`, connect during the advertising window, and read both characteristics. Check the client's units and confirm the characteristic values against a known reference thermometer/hygrometer before relying on them.
7. Add deep sleep only after sensor and BLE behaviour is confirmed. Measure current in active, advertising, and deep-sleep states with an appropriate current meter/power analyzer.

## Power budget: do not trust an unmeasured battery-life number

A previous draft used a 300 ms advertising burst to estimate hundreds of days from a 1000 mAh cell. That assumption did not match the GATT connection workflow and is removed here. The current example leaves BLE enabled for about 10 seconds, which has a much higher duty-cycle cost.

For illustration only, if active current averaged 30 mA for 10 seconds and total sleep current were 0.01 mA for 50 seconds, then:

```text
average current = (30 mA × 10 s + 0.01 mA × 50 s) / 60 s ≈ 5.01 mA
ideal runtime = 1000 mAh / 5.01 mA ≈ 200 hours ≈ 8.3 days
```

This is **not a prediction for your hardware**. Active current and deep-sleep current can differ substantially, particularly on development boards with regulators, USB-UART bridges, LEDs, charger modules, or other always-on circuitry. The 1000 mAh label is not the same as usable capacity in every condition. Measure the actual current profile and use the exact cell's datasheet before making battery-life claims.

## Taking this to a PCB

Use [`docs/pcb-routing.md`](../../docs/pcb-routing.md), [`docs/power-management.md`](../../docs/power-management.md), and [`docs/batteries.md`](../../docs/batteries.md) for planning. Before fabricating a custom board, create and validate native KiCad schematic and PCB files, run ERC/DRC, check footprints against manufacturer drawings, review clearances and antenna keep-out guidance, and perform a documented bring-up. The files in this example are not substitutes for those checks.
