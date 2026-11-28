# Batteries

## Li-ion / LiPo basics

| Parameter | Typical value |
|---|---|
| Nominal voltage | 3.7 V per cell |
| Full-charge voltage | 4.2 V per cell |
| Typical safe discharge cutoff | ~3.0 V per cell (check your specific cell's datasheet) |
| Permitted charge rate | **No universal default.** Use the exact cell manufacturer's charge-current limit and the charger IC/module limits; the lower applicable limit governs. |

These voltage figures describe many conventional 4.2 V-full-charge Li-ion/LiPo cells, not every lithium chemistry. For example, LiFePO₄ has different voltage limits. Use the exact cell/pack datasheet. A "2S" pack of conventional 3.7 V nominal cells is about 7.4 V nominal and 8.4 V full; "2S2P" adds a second parallel string at the same nominal voltage and ideally doubles capacity, subject to cell matching and pack design.
Never mix cells of different age/capacity/chemistry in series without a
balance charger, and never charge a series pack from a single-cell charge
IC without per-cell balancing.

## Protection circuits

A LiPo/Li-ion cell or pack needs a **protection circuit** (often built into
the pack itself, or a separate protection IC/module) that disconnects the
cell on:

- **Overcharge** (above the cell's rated full-charge voltage)
- **Over-discharge** (below the cell's rated cutoff voltage)
- **Overcurrent / short circuit**
- Often also **over-temperature**

The TP4056 is a single-cell linear charger IC, not by itself a complete battery-protection system. Some low-cost TP4056 modules add a separate DW01-class protection IC and MOSFET pair; others may not. Inspect the exact module schematic/parts and verify the protection thresholds, charge current, thermal dissipation, and cell compatibility. Do not rely on a product title or a generic module photo.

## Charging safety

- **Do not use a generic 1C assumption.** The cell datasheet, pack configuration, charger IC, module design, wiring, and temperature all constrain the allowable charging current. When the data is missing, do not guess; choose a documented cell and charger.

- **Never leave a LiPo charging unattended.** Thermal runaway in a
  damaged or faulty cell can occur during charging.
- Charge on/in a non-flammable surface (a LiPo-safe bag or fireproof
  container is common hobby practice).
- Disconnect and do not charge a cell that is **puffed/swollen**,
  physically damaged, or was over-discharged below its rated cutoff.
- Match your charger's **charge rate** to the cell's rated maximum C-rate
  — charging faster than rated accelerates degradation and raises fire
  risk.

## Fuel gauging

For anything beyond "it's either charged or not," a dedicated
fuel-gauge IC (e.g. coulomb-counting parts such as the MAX17048 family)
gives a much more reliable state-of-charge estimate than reading raw cell
voltage under load, since voltage sags with load and varies with
temperature and cell age.
