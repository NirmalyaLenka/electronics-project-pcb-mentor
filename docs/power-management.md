# Power Management & Efficiency

## Linear vs. switching regulators

A linear regulator (e.g. AMS1117, LM1117, 78xx/79xx series) dissipates the
difference between input and output voltage as heat, at the full load
current:

```
P_dissipated = (V_in − V_out) × I_load
```

Example: an AMS1117-3.3 dropping 5 V to 3.3 V at 500 mA dissipates
(5 − 3.3) × 0.5 = 0.85 W as heat — enough to need a heatsink or copper pour
on a compact board. Linear regulators make sense when the input/output
drop is small, when you need very low output noise (e.g. feeding an analog
reference), or when the load current is low enough that the wasted power
doesn't matter.

A switching regulator (buck for step-down, boost for step-up) stores
energy in an inductor each switching cycle instead of burning the
difference as heat. Well-designed buck converters commonly reach
**85–95%+ efficiency** under moderate-to-heavy load, though efficiency
drops at very light loads due to switching losses — check the specific
part's efficiency-vs-load curve rather than assuming a flat percentage
across the whole load range.

| | Linear (LDO) | Switching (buck/boost) |
|---|---|---|
| Efficiency at moderate drop | Low (∝ Vout/Vin) | High (typically 85–95%+) |
| Output noise | Very low | Higher (switching ripple) — often needs output filtering |
| Component count | Minimal (often just input/output caps) | More (inductor, diode or sync FET, compensation) |
| Best for | Small drop, low current, noise-sensitive analog rails | Larger drop, higher current, battery-powered designs |

## MCU low-power modes

Most modern MCUs expose several sleep depths with a time/power trade-off:
lighter sleep retains more state and wakes faster; deeper sleep saves more
power but may require re-initializing peripherals on wake.

For the ESP32 specifically, Espressif's datasheet current-consumption
figures (as summarized in third-party power-consumption writeups citing
that datasheet) put:

| Mode | Typical chip current |
|---|---|
| Active, Wi-Fi TX | ~240 mA |
| Light sleep | ~0.8 mA |
| Deep sleep (RTC timer + RTC memory retained) | ~10 µA |

That deep-sleep figure is for the **bare chip**. A typical ESP32
development board (with its onboard AMS1117 regulator, USB-UART bridge,
and power LED left connected) can draw on the order of several mA in deep
sleep regardless of chip state, because those support components don't
sleep with the chip — the regulator's own quiescent current alone can
exceed the chip's entire deep-sleep budget by 100–500×. To actually reach
microamp-level sleep current, you need a custom board (or a bare module)
with a low-quiescent-current regulator and the USB-UART bridge removed or
power-gated.

## Estimating battery life

```
battery_life_hours ≈ battery_capacity_mAh / average_current_mA
```

`average_current_mA` is a duty-cycle-weighted average across active and
sleep states, not just the sleep-mode figure — a node that wakes for 200 ms
of 100 mA Wi-Fi activity once a minute still averages roughly:

```
(100 mA × 0.2 s + 0.01 mA × 59.8 s) / 60 s ≈ 0.343 mA average
```

which is dominated by the active burst even though it's a small fraction
of the duty cycle — always compute the weighted average rather than
assuming sleep current alone determines battery life.

## Enabling deep sleep (ESP32, Arduino framework)

```cpp
#define WAKE_INTERVAL_US 60ULL * 1000000ULL // 60 seconds

void setup() {
  Serial.begin(115200);
  // ... take a reading, transmit it ...

  esp_sleep_enable_timer_wakeup(WAKE_INTERVAL_US);
  esp_deep_sleep_start(); // does not return — chip resets on wake
}

void loop() {
  // unreachable after esp_deep_sleep_start(); re-runs setup() on wake
}
```

Deep sleep on ESP32 resets the chip on wake (unlike light sleep, which
preserves full RAM) — anything you need to persist across a sleep cycle
must be stored in RTC memory (`RTC_DATA_ATTR`) rather than ordinary
globals.
