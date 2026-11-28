# Protection Circuits

## Reverse-polarity protection

| Method | Trade-off |
|---|---|
| Series diode (e.g. Schottky) | Simple, but wastes power as a forward-voltage drop (0.2–0.5 V for Schottky) at the full load current — adds up at higher currents |
| P-channel MOSFET (gate tied to ground, source to supply, body diode oriented to block reverse current) | Far lower voltage drop than a diode at the same current, but needs correct source/drain orientation and a gate pull-up |
| PTC + diode combination | Diode blocks reverse current; PTC adds overcurrent protection in the same stage |

## ESD protection

- Add TVS (transient-voltage-suppression) diodes on any line exposed to
  an external connector a user will touch or plug/unplug (USB data lines,
  external sensor cables) — placed as close to the connector as routing
  allows, so transients are clamped before reaching sensitive silicon.
- USB connectors commonly benefit from a dedicated USB-ESD-array part
  rated for the USB data-line voltage swing, rather than a generic TVS
  chosen without checking its clamping voltage against the bus's logic
  levels.

## Flyback protection (inductive loads)

Any relay coil, solenoid, or motor winding generates a voltage spike when
its driving current is suddenly interrupted (the inductor resists the
change in current, generating `V = -L × dI/dt`, which can be a large
negative spike relative to the supply). Unprotected, this spike can
exceed the driving transistor's breakdown voltage.

- **Flyback diode** across the coil (cathode to the supply side, anode to
  the switched side) is the standard fix for a DC relay/solenoid — it
  gives the collapsing field a path to dissipate without spiking the
  driver.
- For **faster-switching** loads (some motor-driver topologies), a
  snubber (series RC network) across the switch may be used instead of or
  alongside a flyback diode, to limit ringing without the diode's
  recovery-time penalty on switching speed — only needed in
  higher-frequency switching applications, not a simple on/off relay
  driver.

## Overvoltage / surge

- A **TVS diode** sized for your supply rail, placed near the power
  input, clamps transient overvoltage events (e.g. inductive load
  switching elsewhere on the same supply, or a ESD event on an external
  power connector) before they reach downstream regulators and logic.
- For anything powered from a vehicle or similarly noisy 12 V-class
  supply, budget for load-dump and surge test levels per the relevant
  automotive/industrial standard rather than assuming a generic TVS part
  is automatically sufficient.
