# Debugging & Programming

## Programmer/debugger reference

| Tool | Targets | Protocol | Notes |
|---|---|---|---|
| USB-to-UART adapter (CP2102, CH340, FT232) | Any UART-capable MCU | UART (serial) | Cheapest bring-up path; used for Arduino bootloader uploads and ESP32/ESP8266 flashing over UART |
| ST-Link V2/V3 | STM32 | SWD (or JTAG) | Also gives hardware breakpoints/single-step debugging, not just flashing |
| J-Link (Segger) | Arm Cortex-M/A, many others | SWD/JTAG | Broad device support, better debugging performance than budget clones, higher cost |
| ESP-Prog | ESP32/ESP8266/ESP32-S*/C* | UART + JTAG | Espressif's official combined UART+JTAG debug probe |

## Debug header checklist (design it in before enclosure/final layout)

- Break out **SWD (SWDIO/SWCLK) or JTAG** pins to an accessible header,
  even if you plan to remove the header for production — it's far easier
  to debug a bring-up issue with a header than to rework a bare board.
- Include **GND and a reference voltage pin** on the debug header, not
  just the signal lines.
- For UART-based bring-up, broadly accessible **TX/RX/GND** test points
  or a header, ideally positioned away from tall components so a
  USB-UART adapter's header can seat cleanly.
- If your MCU needs a **boot-mode strap** (e.g. ESP32's GPIO0 pulled low
  to enter flashing mode), make that pin and its pull-up/pull-down
  accessible, or add a dedicated reset/boot button pair for one-touch
  flashing.

## Bring-up checklist (first power-on of a new board)

1. **Before applying power:** visually inspect for solder bridges,
   especially on fine-pitch parts; confirm polarized components
   (electrolytic caps, diodes, battery connectors) are oriented correctly
   against the silkscreen/schematic.
2. **Current-limited supply first.** Power the board from a bench supply
   with a conservative current limit before connecting a battery or
   unlimited supply, so a short circuit trips the limit instead of
   releasing magic smoke.
3. **Check rail voltages** at the regulator output and at the MCU's
   supply pin before programming anything, confirming they match the
   expected value within the regulator's tolerance.
4. **Flash a minimal blink/heartbeat program first** rather than your full
   application, to confirm the programming path and basic GPIO function
   work before debugging application-level logic.
5. **Bring up peripherals one at a time** (one sensor, one bus) rather
   than flashing the full sensor-fusion application immediately — it's
   much faster to isolate a wiring or address conflict with one peripheral
   active than with all of them running at once.

## Common first-bring-up failure modes

- **I2C device not responding:** check pull-ups are present (not every
  breakout includes them), confirm the device address against the
  datasheet (some parts have an address pin that changes the 7-bit
  address), and scan the bus with a simple I2C scanner sketch before
  assuming the sensor itself is faulty.
- **MCU won't enter flash mode:** check the boot-strap pin's state at
  reset — a pull-up/pull-down fighting with your programmer's own control
  of that line is a common cause on ESP-series parts.
- **Board draws far more current than expected at idle:** suspect a
  reversed polarized component, a solder bridge on a power net, or a
  regulator oscillating outside its stable operating region (check its
  datasheet's recommended input/output capacitor values).
