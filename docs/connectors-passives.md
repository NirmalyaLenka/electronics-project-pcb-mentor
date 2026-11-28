# Connectors & Passives

## Connector families

| Connector | Typical use | Notes |
|---|---|---|
| JST-PH (2.0 mm pitch) | Battery/sensor connections on compact boards | Common on LiPo battery packs; polarized, keyed |
| JST-XH (2.5 mm pitch) | Battery balance leads, general wiring | Easier to hand-solder than PH due to larger pitch |
| Dupont / 2.54 mm header | Breadboard/prototyping jumpers | Not vibration-resistant — avoid in anything that moves |
| USB-C | Power + data, modern dev boards | Confirm CC resistor requirements if designing your own USB-C power input rather than using a pre-certified module |
| Screw terminal (5.08 mm or 3.5 mm pitch) | Field-wired power, motor leads | Rated current varies by pitch/body — check the specific part's datasheet, don't assume |
| Molex KK (2.54 mm, locking) | Internal wiring harnesses needing a positive lock | More vibration-resistant than plain Dupont headers |

## Passive component selection

- **Resistors:** 1% tolerance, 1/8–1/4 W is a safe default for signal-level
  work; check power dissipation (`P = I² × R`) for anything carrying real
  current, and size up the wattage rating with margin.
- **Ceramic capacitors (MLCC):** X7R or better dielectric for anything
  where capacitance stability over temperature/voltage matters (power
  rails, timing); Y5V/Z5U parts can lose a large fraction of their rated
  capacitance under DC bias and temperature — fine for non-critical
  bypass, risky for anything precision-dependent.
- **Electrolytic capacitors:** check voltage rating with margin (a common
  rule of thumb is derating to ~80% of rated voltage or less) and
  orientation — they're polarized, and reverse connection can cause
  venting or failure.
- **Inductors (for switching regulators):** match the regulator IC
  datasheet's recommended inductance and saturation-current rating — an
  inductor that saturates below your peak switching current will perform
  far worse than its inductance value alone would suggest.

## Fuses and resettable fuses (PTC)

- A **PTC resettable fuse** trips (raises its resistance sharply) above
  its hold current and resets once the fault clears and it cools — useful
  on USB/battery inputs where you want auto-recovery rather than a
  blown-fuse field replacement.
- A standard **fast-blow fuse** is a better choice when you need a hard,
  predictable disconnect (e.g. ahead of a battery protection circuit) and
  are willing to replace it after a fault.
