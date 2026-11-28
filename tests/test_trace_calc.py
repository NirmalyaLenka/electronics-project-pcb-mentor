import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import trace_calc  # noqa: E402


def test_required_area_matches_known_worked_example():
    # 3A, external layer, 1oz copper, 20C rise -> ~48.7 mil^2 (NextPCB worked example)
    area = trace_calc.required_area_mils2(3.0, 20.0, "external")
    assert math.isclose(area, 48.7, rel_tol=0.01)


def test_internal_layer_requires_more_area_than_external():
    ext = trace_calc.required_area_mils2(3.0, 20.0, "external")
    internal = trace_calc.required_area_mils2(3.0, 20.0, "internal")
    assert internal > ext
    # k_external/k_internal = 2, and area scales as k^(-1/c) with c=0.725,
    # so the area ratio is 2**(1/0.725) ≈ 2.60, not a flat doubling
    assert math.isclose(internal / ext, 2 ** (1 / 0.725), rel_tol=0.01)


def test_width_matches_known_worked_example():
    area = trace_calc.required_area_mils2(3.0, 20.0, "external")
    w = trace_calc.width_mils(area, copper_oz=1.0)
    assert math.isclose(w, 35.34, rel_tol=0.01)


def test_width_halves_when_copper_weight_doubles():
    area = trace_calc.required_area_mils2(1.0, 10.0, "external")
    w1 = trace_calc.width_mils(area, copper_oz=1.0)
    w2 = trace_calc.width_mils(area, copper_oz=2.0)
    assert math.isclose(w1 / w2, 2.0, rel_tol=1e-9)


def test_mils_to_mm_conversion():
    assert math.isclose(trace_calc.mils_to_mm(1000), 25.4, rel_tol=1e-9)


def test_higher_temp_rise_allows_narrower_trace():
    area_low_rise = trace_calc.required_area_mils2(2.0, 10.0, "external")
    area_high_rise = trace_calc.required_area_mils2(2.0, 40.0, "external")
    assert area_high_rise < area_low_rise


def test_invalid_current_raises():
    try:
        trace_calc.required_area_mils2(-1.0, 20.0, "external")
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_invalid_copper_weight_raises():
    try:
        trace_calc.width_mils(100.0, copper_oz=0)
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_trace_resistance_scales_with_length():
    r_short = trace_calc.trace_resistance_ohms(10.0, area_mils2=50.0)
    r_long = trace_calc.trace_resistance_ohms(20.0, area_mils2=50.0)
    assert math.isclose(r_long / r_short, 2.0, rel_tol=1e-9)


def test_cli_runs_without_error(capsys):
    rc = trace_calc.main(["--current", "1.5", "--temp-rise", "20",
                           "--copper-oz", "1", "--layer", "external"])
    assert rc == 0
    out = capsys.readouterr().out
    assert "Minimum width" in out


def test_invalid_layer_raises():
    import pytest
    with pytest.raises(ValueError, match="layer"):
        trace_calc.required_area_mils2(1.0, 20.0, "typo")


def test_non_finite_inputs_raise():
    import pytest
    with pytest.raises(ValueError):
        trace_calc.required_area_mils2(float("nan"), 20.0, "external")
    with pytest.raises(ValueError):
        trace_calc.required_area_mils2(1.0, float("inf"), "external")
    with pytest.raises(ValueError):
        trace_calc.width_mils(100.0, float("nan"))


def test_negative_or_non_finite_length_raises():
    import pytest
    with pytest.raises(ValueError, match="length_mm"):
        trace_calc.trace_resistance_ohms(-1.0, 50.0)
    with pytest.raises(ValueError, match="length_mm"):
        trace_calc.trace_resistance_ohms(float("inf"), 50.0)


def test_zero_length_has_zero_resistance():
    assert trace_calc.trace_resistance_ohms(0.0, 50.0) == 0.0
