# Microcontrollers / Dev Boards

Reference table for commonly used beginner-to-intermediate boards. Figures
are from the manufacturer datasheets linked in the last column; always
confirm against the current revision before design-in, since some vendors
revise power/clock specs between silicon revisions.

| Board | Core | Clock | GPIO | Key peripherals | Supply | Datasheet |
|---|---|---|---|---|---|---|
| Arduino Uno R3 | ATmega328P (8-bit AVR) | 16 MHz | 14 digital / 6 analog | UART, I2C, SPI, 6×10-bit ADC | 7–12 V in (VIN), 5 V logic | [ATmega328P datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/Atmel-7810-Automotive-Microcontrollers-ATmega328P_Datasheet.pdf) |
| ESP32 (WROOM-32) | Dual-core Xtensa LX6 | up to 240 MHz | up to 34 usable | Wi-Fi, BT Classic + BLE, UART/I2C/SPI, 12-bit ADC, DAC, touch | 3.0–3.6 V | [ESP32 datasheet](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf) |
| ESP8266 (ESP-12) | Single-core Tensilica L106 | 80 MHz (160 MHz OC) | ~11 usable | Wi-Fi, UART, I2C (bit-banged), 1×10-bit ADC | 3.0–3.6 V | [ESP8266EX datasheet](https://www.espressif.com/sites/default/files/documentation/0a-esp8266ex_datasheet_en.pdf) |
| STM32 Nucleo-F103RB | Arm Cortex-M3 | 72 MHz | up to 51 | UART, I2C, SPI, CAN, 12-bit ADC | 2.0–3.6 V (3.3 V typical) | [STM32F103 datasheet](https://www.st.com/resource/en/datasheet/stm32f103rb.pdf) |
| Raspberry Pi Pico (RP2040) | Dual-core Arm Cortex-M0+ | 133 MHz | 26 multiplexed | PIO (programmable I/O), UART, I2C, SPI, 12-bit ADC | 1.8–5.5 V (via onboard regulator) | [RP2040 datasheet](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf) |
| Raspberry Pi (3B+/4/5, single-board computer) | Quad-core Arm Cortex-A (varies by model) | 1.4–2.4 GHz depending on model | 40-pin GPIO header | Full Linux, USB, Ethernet, CSI/DSI | 5 V / 3 A+ via USB-C or micro-USB | [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/) |

## Notes

- **Logic level:** Uno is 5 V logic; ESP32/ESP8266/STM32/RP2040 are 3.3 V.
  Mixing a 5 V sensor with a 3.3 V MCU needs a level shifter or a
  resistor-divider on the signal line, not a direct connection.
- **Wi-Fi/BLE boards draw bursts in the hundreds of mA** during radio
  transmission (ESP32: on the order of 240 mA during Wi-Fi TX, per
  Espressif's datasheet current-consumption table) — size your regulator
  and decoupling for the peak, not the average. See
  [`power-management.md`](power-management.md).
- **Choosing between these:** reach for the Uno/ATmega for simple,
  low-peripheral-count projects where 5 V tolerance matters; ESP32 when you
  need wireless and enough processing headroom for sensor fusion or TLS;
  STM32 when you need more deterministic timing, more peripherals, or
  lower power than an ESP32 at idle; RP2040 when PIO's flexible bit-banging
  is a good fit (custom protocols, LED strip driving, etc.).

## Minimal power-up circuit checklist (any MCU)

- Decoupling: a 100 nF ceramic capacitor directly at each VCC/VDD pin, plus
  one bulk capacitor (1–10 µF) per supply rail near the regulator output.
- Reset: pull-up resistor to VCC (value per datasheet, commonly 10 kΩ) with
  a small capacitor to ground if you need power-on reset timing, plus an
  accessible reset button/pad for bring-up.
- Programming/debug header broken out before you commit to an enclosure —
  see [`debugging-programming.md`](debugging-programming.md).
