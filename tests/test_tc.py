import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from calculate_tc import MATERIALS, calculate_tc  # noqa: E402


def test_monolayer_lic6():
    """Smoke test from the lab guide: inline formula."""
    lam = 0.61
    mu = 0.115
    omega = 277.8 * 1.438776877
    tc = omega / 1.2 * math.exp(-1.04 * (1 + lam) / (lam - mu * (1 + 0.62 * lam)))
    assert abs(tc - 8.1) < 0.2


def test_function_matches_paper_mono_lic6():
    assert calculate_tc(0.61, 277.8) == pytest.approx(8.17, abs=0.01)


def test_function_bulk_lic6_value():
    # Simplified formula gives 0.63 K vs 0.9 K in the paper (documented gap).
    assert calculate_tc(0.33, 715.7) == pytest.approx(0.63, abs=0.01)


def test_tc_increases_with_lambda():
    values = [calculate_tc(lam, 277.8) for lam in (0.4, 0.61, 0.8, 1.0)]
    assert values == sorted(values)


def test_all_materials_within_half_kelvin_of_paper():
    for name, lam, omega, paper in MATERIALS:
        assert abs(calculate_tc(lam, omega) - paper) < 0.5, name


@pytest.mark.parametrize("lam,omega", [(0, 277.8), (-0.1, 277.8), (0.61, 0), (0.61, -5)])
def test_invalid_parameters(lam, omega):
    with pytest.raises(ValueError):
        calculate_tc(lam, omega)


def test_outside_domain():
    # lambda too small compared with mu* -> denominator <= 0.
    with pytest.raises(ValueError):
        calculate_tc(0.1, 277.8)
