# Displays

| Display | Interface | Typical supply | Notes | Datasheet |
|---|---|---|---|---|
| SSD1306 OLED (128×64/128×32) | I2C or SPI | 3.3 V (module usually accepts 3.3–5 V with onboard regulator) | Monochrome, no backlight needed, very low power | [SSD1306 datasheet](https://cdn-shop.adafruit.com/datasheets/SSD1306.pdf) |
| ST7789 TFT (e.g. 240×240/240×320) | SPI | 3.3 V | Color, needs more current and a frame buffer than OLED for the same resolution | [ST7789 datasheet](https://www.buydisplay.com/download/ic/ST7789.pdf) |
| HD44780-compatible character LCD (16×2, 20×4) | Parallel (4-bit common) or I2C via PCF8574 backpack | 5 V (3.3 V-tolerant variants exist) | Simple, very common, I2C backpack frees up GPIO pins | [HD44780 datasheet](https://www.sparkfun.com/datasheets/LCD/HD44780.pdf) |
| WS2812B addressable RGB LED | Single-wire proprietary timing | 5 V | Needs precise timing (use a library — bit-banged timing is fragile); each LED draws up to ~60 mA at full white | [WS2812B datasheet](https://cdn-shop.adafruit.com/datasheets/WS2812B.pdf) |
| 7-segment (direct-drive or MAX7219 driver) | GPIO (direct) or SPI (MAX7219) | 5 V typical | MAX7219 driver handles multiplexing and current limiting for multiple digits | [MAX7219 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/max7219-max7221.pdf) |

## Power budgeting for addressable LEDs

Each WS2812B-type LED can draw up to roughly 60 mA at full white (all
three color channels at max brightness) — a strip of 60 LEDs at full
white could theoretically draw on the order of 3.6 A, so size your 5 V
supply and input wiring for the actual brightness/color pattern you'll
run, not just "a few LEDs, how much current could that be." Add a
large bulk capacitor (often 1000 µF+) across the strip's 5 V/GND input
to absorb the fast current transients the data protocol can cause.

## SPI display wiring checklist

- Confirm whether the module needs a separate **DC (data/command)** pin
  in addition to the standard SPI lines — most small color TFTs do.
- Confirm **reset (RST)** pin handling — some modules need an explicit
  reset pulse on power-up before the controller will respond.
- Check the module's logic-level tolerance before driving it directly
  from a 3.3 V MCU if the module is natively 5 V logic.
