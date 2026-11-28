# Motor Drivers / MOSFETs

| Driver | Type | Max current | Max voltage | Notes | Datasheet |
|---|---|---|---|---|---|
| L298N | Dual H-bridge (bipolar) | 2 A per channel (datasheet peak, lower continuous) | 46 V | Simple, widely available, but ~2 V drop per leg — inefficient and runs hot at higher currents | [L298 datasheet](https://www.st.com/resource/en/datasheet/l298.pdf) |
| DRV8833 | Dual H-bridge (MOSFET) | 1.5 A per channel (2 A peak) | 2.7–10.8 V | Much lower drop than L298N, built-in current limiting | [DRV8833 datasheet](https://www.ti.com/lit/ds/symlink/drv8833.pdf) |
| A4988 | Stepper driver | 2 A per coil (with heatsink) | 8–35 V | Microstepping up to 1/16; needs current-limit potentiometer set correctly before first use | [A4988 datasheet](https://www.allegromicro.com/-/media/files/datasheets/a4988-datasheet.pdf) |
| TMC2208 | Stepper driver | 1.2 A RMS per coil | 4.75–36 V | Silent (voltage-mode) microstepping, popular for 3D printers | [TMC2208 datasheet](https://www.trinamic.com/fileadmin/assets/Products/ICs_Documents/TMC2208_Datasheet_Rev1.10.pdf) |
| IRLZ44N (logic-level MOSFET) | N-channel MOSFET | 47 A (datasheet max, package/thermal-limited in practice) | 55 V VDS | Logic-level gate (fully on at ~5 V VGS) — use this family, not a standard-threshold MOSFET, when switching directly from a 3.3/5 V GPIO | [IRLZ44N datasheet](https://www.infineon.com/dgdl/irlz44npbf.pdf) |

## Driving a MOSFET directly from a GPIO

- Use a **logic-level** MOSFET (VGS(th) low enough to fully turn on at
  your GPIO's output-high voltage) — a standard-threshold MOSFET may stay
  partially on, dissipating significant power as heat.
- Add a **gate resistor** (commonly 100–220 Ω) in series to limit inrush
  current into the gate capacitance and reduce ringing.
- Add a **pull-down resistor** (commonly 10 kΩ) from gate to source so the
  MOSFET defaults off if the GPIO is floating (e.g. during MCU reset/boot).
- For **inductive loads** (motors, relay coils, solenoids), add a flyback
  diode across the load — see [`protection-circuits.md`](protection-circuits.md).

## H-bridge sizing checklist

1. Confirm **continuous** current rating, not just the peak/datasheet-max
   figure often printed on the breakout board silkscreen.
2. Check the **voltage drop per leg** at your operating current — this
   determines both efficiency and the heat the driver has to dissipate.
3. Confirm the **logic-supply** and **motor-supply** pins are separate
   where the part supports it (most dual H-bridges do), and that logic
   ground and motor ground are joined at a single point to avoid ground
   loops.
4. Add a **bulk capacitor** near the motor-supply input sized for the
   motor's startup current, not just its running current.
