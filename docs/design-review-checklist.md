# Design review checklist

Use this checklist before ordering a PCB or applying power to a new assembly. A checked box records a review step; it does not certify a design as safe.

## 1. Requirements and architecture

- [ ] State the input supply range, expected load current, environmental conditions, size, interface, service life, and cost constraints.
- [ ] Draw a block diagram and identify power domains, external connectors, and hazardous interfaces.
- [ ] Separate requirements from assumptions. Record every assumption that could change component selection or safety margins.
- [ ] Define how success will be measured and how faults will be detected.

## 2. Component and datasheet review

- [ ] Record exact manufacturer part numbers, package variants, lifecycle/status, and official datasheet URLs.
- [ ] Check absolute maximum ratings separately from recommended operating conditions.
- [ ] Verify supply range, logic-level compatibility, startup state, maximum current, thermal limits, and decoupling recommendations.
- [ ] Check pinout and package drawing against the exact variant. Do not copy a pinout from a similar part or breakout board.
- [ ] For batteries, verify chemistry, series count, cell charge/discharge limits, charger configuration, protection, and temperature constraints.
- [ ] For inductive loads, review flyback paths, MOSFET/driver ratings, switching losses, and transient suppression.

## 3. Schematic review

- [ ] Run KiCad electrical-rule checks (ERC) and inspect each warning rather than merely silencing it.
- [ ] Verify connector pin numbering, polarity marks, orientation, and pin-1 conventions.
- [ ] Add required pull-ups/pull-downs, reset/boot circuitry, decoupling, bulk capacitance, and programming/debug access.
- [ ] Verify open-drain buses, voltage translators, termination, and external protection where needed.
- [ ] Confirm that no power nets are shorted or left unintentionally unpowered.

## 4. PCB layout and manufacturability

- [ ] Use a board outline on the intended Edge.Cuts layer; check mounting holes and mechanical clearances.
- [ ] Verify each footprint and pad numbering against the manufacturer's recommended land pattern.
- [ ] Place decoupling capacitors close to the pins they serve and keep high-current loops compact.
- [ ] Provide a deliberate return-current path and avoid splitting reference planes under high-speed signals.
- [ ] Size traces using current, allowable temperature rise, copper thickness, layer and thermal context; separately check voltage drop and losses.
- [ ] Check creepage/clearance, creepage slots if needed, connectors, test points, soldering access, thermal reliefs, and antenna keep-outs.
- [ ] Set rules from the selected fabricator's actual stack-up and capability table.
- [ ] Run KiCad design-rule checks (DRC), refill zones, inspect all unconnected items, and export/review Gerbers and drill files.
- [ ] Archive the native project, rule settings, BOM, and fabrication outputs with a revision identifier.

## 5. Bring-up and evidence

- [ ] Inspect the fabricated board and check for shorts before inserting expensive parts or batteries.
- [ ] First power-up uses a current-limited supply where appropriate; measure rail voltage and idle current.
- [ ] Test reset/programming, communications, sensor readings, protection behaviour, and every load separately.
- [ ] Record board revision, test setup, firmware version, instruments, ambient conditions, observed results, and known failures.
- [ ] Clearly label statements as **datasheet specification**, **calculated estimate**, **simulation**, or **measured result**.

## Stop conditions

Do not treat this checklist as sufficient sign-off for mains-connected, high-voltage, high-energy battery, medical, automotive, or other safety-critical equipment. Those designs require applicable standards, independent review, appropriate test equipment, and qualified engineering judgement.
