"""Unit tests for werr.spectral_guards (Papers 23-24 verified guardrails)."""

import math
from fractions import Fraction

from werr import (
    RENEWAL_EXACT_CONSTANT,
    closed_form_renewal_upper_bound,
    cyclic_anti_hyperuniformity_fano,
    build_autocorr_from_ruler,
    algebraic_parity_norm_guard,
    verify_farkas_dual_certificate,
)

# Optimal Golomb rulers OGR-5..OGR-10 (100% real integer Sidon sets -> 0 false positives)
OGR_RULERS = {
    "OGR-5": [0, 1, 4, 9, 11],
    "OGR-6": [0, 1, 4, 10, 12, 17],
    "OGR-7": [0, 1, 4, 10, 18, 23, 25],
    "OGR-8": [0, 1, 4, 9, 15, 22, 32, 34],
    "OGR-9": [0, 1, 5, 12, 25, 27, 35, 41, 44],
    "OGR-10": [0, 1, 6, 10, 23, 26, 34, 41, 53, 55],
}


def test_closed_form_renewal_bound_exact():
    assert abs(RENEWAL_EXACT_CONSTANT - (2.0 * math.sqrt(2.0) / 3.0)) < 1e-15
    for n, k in [(11, 5), (17, 6), (25, 7), (34, 8), (44, 9), (55, 10), (10000, 100)]:
        res = closed_form_renewal_upper_bound(n)
        assert res["bound_lean4_plus_1"] >= k
        assert res["bound_exact_4_9"] < res["bound_lean4_plus_1"]
        assert res["source_doi"] == "10.5281/zenodo.25064340"


def test_cyclic_anti_hyperuniformity_detects_collapse():
    flat_collapsed = [0.5] * 32
    res_flat = cyclic_anti_hyperuniformity_fano(flat_collapsed, window_size=8, min_fano_floor=0.10)
    assert res_flat["fano_bulk"] == 0.0
    assert res_flat["collapse_detected"] is True

    # Realistic active boundary bursts (healthy non-collapsed variance)
    active = [1.0 if i in (0, 1, 4, 9, 11, 18, 25) else 0.0 for i in range(32)]
    res_active = cyclic_anti_hyperuniformity_fano(active, window_size=8, min_fano_floor=0.10)
    assert res_active["fano_bulk"] > 0.10
    assert res_active["collapse_detected"] is False


def test_algebraic_parity_norm_guard_zero_false_positives_on_real_rulers():
    for name, marks in OGR_RULERS.items():
        r = build_autocorr_from_ruler(marks)
        res = algebraic_parity_norm_guard(r, max_prime=11)
        assert res["passed"] is True, f"False positive on {name}: {res}"
        assert res["rejected_by"] is None


def test_algebraic_parity_norm_guard_rejects_synthetic_ghosts():
    # Ghost 1: fails Eisenstein L3 norm (k=5, sum=10 -> A(1)=25=5^2, A(-1)=1=1^2,
    # but L3 = 5 + 2*S0 - S1 - S2 = 5 + 0 - 10 = -5 or 2 mod 3 odd exponent)
    # Construct valid A(1)=25, A(-1)=9 (so S_even=6, S_odd=4 -> sum=10):
    # Pick lags [1..11] with 6 even and 4 odd lags, e.g., lags = {1,2,3,4,5,6,7,8,10,12}:
    r_ghost = [0] * 13
    r_ghost[0] = 5
    for d in (1, 2, 3, 4, 5, 6, 7, 8, 10, 12):
        r_ghost[d] = 1
    res = algebraic_parity_norm_guard(r_ghost, max_prime=11)
    assert res["passed"] is False
    assert res["rejected_by"] is not None


def test_verify_farkas_dual_certificate_exact_rational():
    # System: x1 + x2 <= -1, x1 >= 0, x2 >= 0 (infeasible)
    A = [[1, 1]]
    b = [-1]
    y = [1]
    res = verify_farkas_dual_certificate(A, b, y, strict_rational=True)
    assert res["certified_infeasible"] is True
    assert res["y_dot_b"] == -1.0
    assert res["y_dot_b_exact"] == "-1"

    # Non-separating certificate (feasible system x1 + x2 <= 2)
    res_bad = verify_farkas_dual_certificate([[1, 1]], [2], [1], strict_rational=True)
    assert res_bad["certified_infeasible"] is False

    # Fractional exact certificate: 1/3 * (3*x1 + 6*x2 <= -1) + 1/2 * (0 <= 0)
    res_frac = verify_farkas_dual_certificate(
        [[3, 6], [1, -1]],
        [-1, 0],
        [Fraction(1, 3), Fraction(0)],
        strict_rational=True,
    )
    assert res_frac["certified_infeasible"] is True
    assert res_frac["y_dot_b_exact"] == "-1/3"
