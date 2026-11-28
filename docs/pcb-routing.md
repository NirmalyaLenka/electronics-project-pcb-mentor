# PCB Routing

## Ground and power planes (KiCad)

Per KiCad's own documentation, a ground or power plane is created as a
**filled zone**: draw a copper zone across the board outline (or a region
of it), assign it to the GND or a power net, and KiCad fills it with
copper on that layer, routing around other traces and pads automatically
on zone refill. A solid ground plane on at least one layer of a two-layer
board:

- gives return currents a low-impedance path directly under the signal
  trace, which matters for both noise and signal integrity at higher
  switching speeds;
- acts as a heatsink for power components, if thermally connected with
  enough copper/vias;
- shields analog signals from noisy digital switching when the regions
  are placed away from each other.

**Via stitching** — placing ground vias at intervals along a plane edge or
between plane sections on different layers — ties the planes together
electrically at RF, reducing ground-loop antenna effects. As a rough
starting point for mixed-signal hobby boards, stitch vias roughly every
5–10 mm along board edges and around any RF or high-speed sections; tighten
spacing for anything above a few hundred MHz.

## Net classes

KiCad's Board Setup lets you define **net classes** — named groups of nets
that share a track width, clearance, and via size. Typical classes for a
mixed digital/power board:

| Net class | Track width | Clearance | Used for |
|---|---|---|---|
| Default (signals) | 0.25 mm (10 mil) | 0.2 mm | Logic-level digital signals |
| Power | sized per current — see below | 0.3–0.5 mm | VCC/VDD, motor supply rails |
| High-current | sized per current — see below | 0.4–0.6 mm | Battery input, motor driver output |

Assign nets to classes in the schematic (net class directives or
by net/pattern in Board Setup), then let KiCad's zone fill and DRC enforce
the class's rules automatically, rather than manually setting each trace's
width.

## Trace width: IPC-2221 estimate

Required trace width depends on current and your allowed temperature
rise, not current alone. IPC-2221's commonly used curve-fit formula:

```
A = (I / (k × ΔT^0.44)) ^ (1 / 0.725)
```

- `A` = required cross-sectional area, mil²
- `I` = current, A
- `ΔT` = allowed temperature rise above ambient, °C
- `k` = 0.048 for external (outer, air-exposed) layers, 0.024 for internal layers

Trace width is then `A` divided by copper thickness (1 oz/ft² copper ≈
1.378 mil thick, i.e. ~35 µm). **Internal-layer traces need noticeably more
area than external ones for the same current** — internal layers can't
shed heat by convection to open air — so the same 3 A trace is roughly
2.6× the area, and therefore meaningfully wider, as an internal trace vs.
an external one at the same copper weight and temperature budget.

### Worked example

3 A, external layer, 1 oz copper, 20 °C allowed rise:

| Step | Value |
|---|---|
| Required area | 48.7 mil² |
| Minimum width | ≈35.3 mil ≈ 0.90 mm |

The same current/copper/rise on an **internal** layer requires ≈126.7 mil²,
or roughly 91.9 mil (≈2.33 mm) wide — about 2.6× the external-layer width.

[`scripts/trace_calc.py`](../scripts/trace_calc.py) computes this
(and, optionally, resistance/voltage-drop/power-loss for a given trace
length) for your own current/temperature-rise/copper-weight/layer inputs:

```bash
python3 scripts/trace_calc.py --current 3 --temp-rise 20 --copper-oz 1 --layer external
python3 scripts/trace_calc.py --current 3 --temp-rise 20 --copper-oz 1 --layer internal
```

### Important caveats

This is an **IPC-2221 estimate**, not a thermal simulation. It does not
account for:

- adjacent copper (a trace routed over/near a ground pour behaves
  differently than one in open board space);
- airflow or enclosure effects;
- board thickness and layer stack-up;
- 90° bends, which locally narrow the effective conducting path (route
  45° or curved corners for high-current traces where practical);
- your fab's minimum manufacturable width/spacing (check their capability
  table — many standard fabs specify a minimum around 4–6 mil for 1–2 oz
  copper, tighter for HDI processes).

Add margin for anything safety-critical, and prefer IPC-2152 (which models
more of the above) or a full thermal simulation for high-reliability or
high-current designs rather than relying on IPC-2221 alone.

## Decoupling, pull-ups, and connector placement

- Place decoupling capacitors as close to the IC's supply pin as routing
  allows, with the shortest practical loop back to ground — long
  decoupling-cap traces add inductance that defeats the capacitor's
  purpose at high frequency.
- Keep pull-up/pull-down resistors close to the pin they condition, not
  routed across the board.
- Place connectors at board edges with mechanical clearance for the
  mating cable/header, and keep high-current connectors away from
  sensitive analog routing.
