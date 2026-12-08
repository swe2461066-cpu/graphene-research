# Allen–Dynes Formula (simplified, f1 = f2 = 1)

Tc = ω_log/1.2 · exp[−1.04(1+λ) / (λ − μ*(1+0.62λ))], μ* = 0.115, 1 cm⁻¹ = 1.4387769 K.

Implemented in `scripts/calculate_tc.py`, tested in `tests/test_tc.py` (10 tests pass).
Valid only when λ − μ*(1+0.62λ) > 0.

Related: [[superconducting-critical-temperature]], [[electron-phonon-coupling]]
