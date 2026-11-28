#!/usr/bin/env python3
"""IPC-2221 PCB trace-width calculator.

Implements the standard curve-fit formula used by IPC-2221-based trace
width calculators (e.g. the Digi-Key, Farnell/Newark, and NextPCB tools):

    A = (I / (k * dT^b)) ** (1 / c)

where:
    A  = required cross-sectional area, in mil^2
    I  = current, in amps
    dT = allowed temperature rise above ambient, in degrees C
    k  = 0.048 for external (outer) layers, 0.024 for internal layers
    b  = 0.44
    c  = 0.725

Trace width is then area divided by copper thickness:

    width_mils = A / (copper_oz * 1.378)

(1 oz/ft^2 copper is approximately 1.378 mils thick, i.e. ~35 micrometers.)

This is an IPC-2221 *estimate*, not a full thermal simulation — it does not
account for adjacent copper pours, airflow, board stack-up, or trace bends.
Add margin for anything safety-critical, and verify with your PCB
manufacturer's capability (minimum trace width/spacing) before finalizing.
"""

from __future__ import annotations

import argparse
import math
import sys

MILS_PER_MM = 1.0 / 0.0254  # 1 mm = 1 / 0.0254 mils
MILS_PER_OZ_THICKNESS = 1.378  # 1 oz/ft^2 copper thickness, in mils

K_EXTERNAL = 0.048
K_INTERNAL = 0.024
B_EXPONENT = 0.44
C_EXPONENT = 0.725

COPPER_RESISTIVITY_OHM_CM = 1.7e-6  # copper resistivity, ohm*cm, ~20-25 C


def required_area_mils2(current_a: float, temp_rise_c: float, layer: str) -> float:
    """Required cross-sectional area in mil^2 for a given current and
    allowed temperature rise, per the IPC-2221 curve-fit formula."""
    if not math.isfinite(current_a) or current_a <= 0:
        raise ValueError("current_a must be a finite positive number")
    if not math.isfinite(temp_rise_c) or temp_rise_c <= 0:
        raise ValueError("temp_rise_c must be a finite positive number")
    if layer not in ("external", "internal"):
        raise ValueError("layer must be 'external' or 'internal'")

    k = K_EXTERNAL if layer == "external" else K_INTERNAL
    area = (current_a / (k * (temp_rise_c ** B_EXPONENT))) ** (1.0 / C_EXPONENT)
    return area


def width_mils(area_mils2: float, copper_oz: float) -> float:
    """Convert a required area to a trace width, for a given copper weight."""
    if not math.isfinite(area_mils2) or area_mils2 <= 0:
        raise ValueError("area_mils2 must be a finite positive number")
    if not math.isfinite(copper_oz) or copper_oz <= 0:
        raise ValueError("copper_oz must be a finite positive number")
    thickness_mils = copper_oz * MILS_PER_OZ_THICKNESS
    return area_mils2 / thickness_mils


def mils_to_mm(value_mils: float) -> float:
    return value_mils / MILS_PER_MM


def trace_resistance_ohms(length_mm: float, area_mils2: float) -> float:
    """DC resistance of a trace of given length and cross-sectional area,
    using copper resistivity at ~20-25 C. Does not account for skin effect
    (irrelevant at DC/low frequency) or temperature-dependent resistivity
    at an elevated operating temperature."""
    if not math.isfinite(length_mm) or length_mm < 0:
        raise ValueError("length_mm must be a finite non-negative number")
    if not math.isfinite(area_mils2) or area_mils2 <= 0:
        raise ValueError("area_mils2 must be a finite positive number")
    length_cm = length_mm / 10.0
    area_cm2 = area_mils2 * (0.00254 ** 2)  # 1 mil = 0.00254 cm
    return COPPER_RESISTIVITY_OHM_CM * length_cm / area_cm2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Estimate minimum PCB trace width from IPC-2221's "
        "curve-fit formula."
    )
    parser.add_argument("--current", type=float, required=True,
                         help="Current the trace must carry, in amps")
    parser.add_argument("--temp-rise", type=float, required=True,
                         help="Allowed temperature rise above ambient, in degrees C")
    parser.add_argument("--copper-oz", type=float, default=1.0,
                         help="Copper weight in oz/ft^2 (default: 1.0)")
    parser.add_argument("--layer", choices=["external", "internal"],
                         default="external",
                         help="External (outer, air-exposed) or internal layer")
    parser.add_argument("--length-mm", type=float, default=None,
                         help="Optional trace length in mm, to also report "
                              "resistance, voltage drop, and power loss")
    args = parser.parse_args(argv)

    try:
        if args.length_mm is not None and (not math.isfinite(args.length_mm) or args.length_mm < 0):
            raise ValueError("length-mm must be a finite non-negative number")
        area = required_area_mils2(args.current, args.temp_rise, args.layer)
        w_mils = width_mils(area, args.copper_oz)
        w_mm = mils_to_mm(w_mils)
    except ValueError as exc:
        parser.error(str(exc))

    print(f"Layer:              {args.layer}")
    print(f"Copper weight:      {args.copper_oz} oz/ft^2")
    print(f"Current:            {args.current} A")
    print(f"Allowed temp rise:  {args.temp_rise} C")
    print(f"Required area:      {area:.2f} mil^2")
    print(f"Minimum width:      {w_mils:.2f} mil  ({w_mm:.3f} mm)")

    if args.length_mm is not None:
        r = trace_resistance_ohms(args.length_mm, area)
        v_drop = args.current * r
        p_loss = r * args.current ** 2
        print(f"Trace length:       {args.length_mm} mm")
        print(f"Resistance:         {r * 1000:.2f} mOhm")
        print(f"Voltage drop:       {v_drop:.4f} V")
        print(f"Power loss:         {p_loss:.4f} W")

    return 0


if __name__ == "__main__":
    sys.exit(main())
