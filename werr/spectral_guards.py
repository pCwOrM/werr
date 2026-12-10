"""
werr.spectral_guards
--------------------
Zero-dependency, deterministic mathematical guardrails distilled from:
  - Paper 23 (Zenodo 10.5281/zenodo.25064340, Lean 4: 70 theorems, 0 sorry):
      Closed-Form Discrete Renewal Bound h(N) <= sqrt(N) + (2*sqrt(2)/3)*N^(1/4) + 1
      and Cyclic Anti-Hyperuniformity (F_bulk Fano stability).
  - Paper 24 (Zenodo 10.5281/zenodo.25069726, Lean 4: 51 theorems, 0 sorry):
      Closed-Form Eisenstein (L3, mod-3) & Gaussian (L4, mod-4) Norm Obstructions,
      Universal-Field Galois Self-Reciprocal Parity Sieve, and Exact Rational
      Farkas / Box-Strengthened Lasserre-2 Dual Certificate Verification.
"""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Any, Dict, Iterable, List, Sequence, Tuple, Union

RENEWAL_EXACT_CONSTANT: float = (2.0 * math.sqrt(2.0)) / 3.0  # 0.9428090415820634...
RENEWAL_ADDITIVE_EXACT: Fraction = Fraction(4, 9)


def closed_form_renewal_upper_bound(n: int) -> Dict[str, Any]:
    """
    Paper 23 exact zero-table closed-form discrete renewal upper bound:
        h(N) <= sqrt(N) + (2*sqrt(2)/3) * N^(1/4) + 1
    with tighter analytical additive constant 4/9 < 1 certified in Lean 4 (0 sorry).
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    sqrt_n = math.sqrt(n)
    n_quarter = n ** 0.25 if n > 0 else 0.0
    exact_bound = sqrt_n + RENEWAL_EXACT_CONSTANT * n_quarter + float(RENEWAL_ADDITIVE_EXACT)
    safe_bound = sqrt_n + RENEWAL_EXACT_CONSTANT * n_quarter + 1.0
    return {
        "n": int(n),
        "renewal_constant": RENEWAL_EXACT_CONSTANT,
        "additive_exact_rational": "4/9",
        "bound_exact_4_9": exact_bound,
        "bound_lean4_plus_1": safe_bound,
        "int_ceiling_bound": int(math.floor(safe_bound)),
        "source_doi": "10.5281/zenodo.25064340",
    }


def cyclic_anti_hyperuniformity_fano(
    series: Sequence[float],
    window_size: int = 8,
    min_fano_floor: float = 0.10,
) -> Dict[str, Any]:
    """
    Paper 23 Cyclic Anti-Hyperuniformity & L^2 stability monitor.
    Computes the cyclic sliding-window count/mass Fano factor:
        F_bulk(W0) = Var_c(S_W0) / max(Mean_c(S_W0), eps)
    When F_bulk drops below min_fano_floor (over-flattening / representation collapse),
    flags `collapse_detected = True` so OED / Living-Cell can trigger a Cauchy jump.
    """
    vals = [float(x) for x in series]
    n = len(vals)
    if n == 0:
        return {
            "length": 0,
            "window_size": window_size,
            "mean_window": 0.0,
            "var_window": 0.0,
            "fano_bulk": 0.0,
            "l2_energy": 0.0,
            "min_fano_floor": min_fano_floor,
            "collapse_detected": True,
        }
    w = max(1, min(int(window_size), n))
    # Prefix sum on doubled cyclic array for O(N) sliding window sums
    doubled = vals + vals[:w]
    pref = [0.0] * (len(doubled) + 1)
    for i, v in enumerate(doubled):
        pref[i + 1] = pref[i] + v
    win_sums = [pref[i + w] - pref[i] for i in range(n)]
    mean_w = sum(win_sums) / n
    var_w = sum((s - mean_w) ** 2 for s in win_sums) / n
    denom = abs(mean_w) if abs(mean_w) > 1e-12 else 1.0
    fano = var_w / denom
    l2_energy = sum(v * v for v in vals) / n
    return {
        "length": n,
        "window_size": w,
        "mean_window": mean_w,
        "var_window": var_w,
        "fano_bulk": fano,
        "l2_energy": l2_energy,
        "min_fano_floor": float(min_fano_floor),
        "collapse_detected": bool(fano < min_fano_floor),
    }


def _is_int_square(val: int) -> bool:
    if val < 0:
        return False
    r = math.isqrt(val)
    return r * r == val


def _is_eisenstein_norm(n: int) -> bool:
    """
    Closed-form Eisenstein norm test (Paper 24, L3):
    n >= 0 is representable as a^2 - a*b + b^2 (equivalently a^2 + a*b + b^2)
    iff every prime p == 2 (mod 3) divides n to an even power.
    """
    if n < 0:
        return False
    if n == 0:
        return True
    x = n
    d = 2
    while d * d <= x:
        if x % d == 0:
            exp = 0
            while x % d == 0:
                x //= d
                exp += 1
            if d % 3 == 2 and (exp & 1) == 1:
                return False
        d += 1 if d == 2 else 2
    if x > 1 and x % 3 == 2:
        return False
    return True


def _is_gaussian_norm(n: int) -> bool:
    """
    Closed-form Gaussian norm test (Paper 24, L4):
    n >= 0 is representable as a^2 + b^2 iff every prime p == 3 (mod 4)
    divides n to an even power.
    """
    if n < 0:
        return False
    if n == 0:
        return True
    x = n
    d = 2
    while d * d <= x:
        if x % d == 0:
            exp = 0
            while x % d == 0:
                x //= d
                exp += 1
            if d % 4 == 3 and (exp & 1) == 1:
                return False
        d += 1 if d == 2 else 2
    if x > 1 and x % 4 == 3:
        return False
    return True


def _poly_trim_mod(p: List[int], mod: int) -> List[int]:
    out = [c % mod for c in p]
    while out and out[-1] == 0:
        out.pop()
    return out


def _poly_gcd_mod(a: List[int], b: List[int], p: int) -> List[int]:
    a = _poly_trim_mod(a, p)
    b = _poly_trim_mod(b, p)
    while b:
        inv_lc = pow(b[-1], p - 2, p)
        deg_b = len(b) - 1
        rem = list(a)
        while len(rem) - 1 >= deg_b:
            coef = (rem[-1] * inv_lc) % p
            shift = len(rem) - 1 - deg_b
            for i in range(deg_b + 1):
                rem[shift + i] = (rem[shift + i] - coef * b[i]) % p
            rem = _poly_trim_mod(rem, p)
        a, b = b, rem
    if a:
        inv_lc = pow(a[-1], p - 2, p)
        a = [(c * inv_lc) % p for c in a]
    return a


def _poly_mul_mod(a: List[int], b: List[int], p: int) -> List[int]:
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % p
    return _poly_trim_mod(res, p)


def _poly_div_exact_mod(a: List[int], b: List[int], p: int) -> List[int]:
    a = _poly_trim_mod(a, p)
    b = _poly_trim_mod(b, p)
    deg_b = len(b) - 1
    inv_lc = pow(b[-1], p - 2, p)
    rem = list(a)
    q = [0] * max(0, len(a) - deg_b)
    while len(rem) - 1 >= deg_b and rem:
        coef = (rem[-1] * inv_lc) % p
        shift = len(rem) - 1 - deg_b
        q[shift] = coef
        for i in range(deg_b + 1):
            rem[shift + i] = (rem[shift + i] - coef * b[i]) % p
        rem = _poly_trim_mod(rem, p)
    return _poly_trim_mod(q, p)


def _poly_deriv_mod(a: List[int], p: int) -> List[int]:
    if len(a) <= 1:
        return []
    return _poly_trim_mod([(i * a[i]) % p for i in range(1, len(a))], p)


def _poly_powmod(base: List[int], exp: int, mod_poly: List[int], p: int) -> List[int]:
    res = [1]
    b = _poly_trim_mod(base, p)
    deg_m = len(mod_poly) - 1
    inv_lc = pow(mod_poly[-1], p - 2, p)

    def _rem(x: List[int]) -> List[int]:
        r = _poly_trim_mod(x, p)
        while len(r) - 1 >= deg_m and r:
            coef = (r[-1] * inv_lc) % p
            shift = len(r) - 1 - deg_m
            for i in range(deg_m + 1):
                r[shift + i] = (r[shift + i] - coef * mod_poly[i]) % p
            r = _poly_trim_mod(r, p)
        return r

    b = _rem(b)
    e = exp
    while e > 0:
        if e & 1:
            res = _rem(_poly_mul_mod(res, b, p))
        b = _rem(_poly_mul_mod(b, b, p))
        e >>= 1
    return res


def _is_self_reciprocal_mod(f: List[int], p: int) -> bool:
    f = _poly_trim_mod(f, p)
    if not f or f[0] == 0:
        return False
    rev = list(reversed(f))
    inv_lc = pow(rev[-1], p - 2, p)
    rev_monic = [(c * inv_lc) % p for c in rev]
    inv_f = pow(f[-1], p - 2, p)
    f_monic = [(c * inv_f) % p for c in f]
    return rev_monic == f_monic


def _squarefree_factors_mod(f: List[int], p: int) -> List[Tuple[List[int], int]]:
    """Yun's / Musser's squarefree factorization over F_p[X] (zero external CAS)."""
    f = _poly_trim_mod(f, p)
    if len(f) <= 1:
        return []
    inv_lc = pow(f[-1], p - 2, p)
    f = [(c * inv_lc) % p for c in f]
    factors: List[Tuple[List[int], int]] = []
    df = _poly_deriv_mod(f, p)
    c = _poly_gcd_mod(f, df, p)
    w = _poly_div_exact_mod(f, c, p)
    i = 1
    while len(w) > 1:
        y = _poly_gcd_mod(w, c, p)
        z = _poly_div_exact_mod(w, y, p)
        if len(z) > 1:
            factors.append((z, i))
        w = y
        c = _poly_div_exact_mod(c, y, p)
        i += 1
    if len(c) > 1:
        # c is a p-th power in F_p[X]
        root = [c[k] for k in range(0, len(c), p)]
        for sub_f, sub_m in _squarefree_factors_mod(root, p):
            factors.append((sub_f, sub_m * p))
    return factors


def _has_self_reciprocal_odd_mult_mod(poly: List[int], p: int) -> bool:
    """
    Paper 24 Theorem (`sidon_autocorr_no_self_reciprocal_odd_mult`):
    If A(z) = P(z) * P^rev(z) in F_p[z], then every self-reciprocal irreducible
    factor of A(z) MUST occur with EVEN multiplicity.

    Exact deterministic finite-field criterion (zero randomness, zero external CAS):
      1. Squarefree factorization over F_p[z] isolates all odd-multiplicity factors f_m.
      2. Distinct-Degree Factorization (DDF) splits f_m into products h_d of irreducibles
         of exact degree d.
      3. For d = 1: self-reciprocal irreducibles are exactly (z - 1) and (z + 1).
         For odd d >= 3: NO irreducible of odd degree >= 3 is self-reciprocal.
         For even d = 2k: an irreducible g of degree 2k is self-reciprocal iff
         g(z) | (z^(p^k + 1) - 1), checked exactly via gcd(h_d, z^(p^k + 1) - 1 mod h_d).
    """
    f = _poly_trim_mod(poly, p)
    tz = 0
    while tz < len(f) and f[tz] == 0:
        tz += 1
    f = f[tz:]
    if len(f) <= 1:
        return False

    sqf = _squarefree_factors_mod(f, p)
    for factor, mult in sqf:
        if (mult & 1) == 0:
            continue
        # Distinct-Degree Factorization of squarefree `factor`
        rem = list(factor)
        x_pow = [0, 1]  # z mod rem
        d = 1
        while len(rem) > 1:
            # x_pow = z^(p^d) mod rem
            x_pow = _poly_powmod(x_pow, p, rem, p)
            # x_pow - z
            diff = list(x_pow)
            if len(diff) < 2:
                diff.extend([0] * (2 - len(diff)))
            diff[1] = (diff[1] - 1) % p
            diff = _poly_trim_mod(diff, p)
            h_d = _poly_gcd_mod(diff, rem, p)
            if len(h_d) > 1:
                if d == 1:
                    # Check if z = 1 or z = -1 (mod p) is a root of h_1
                    val1 = sum(h_d) % p
                    valm1 = sum((c if (i % 2 == 0) else -c) for i, c in enumerate(h_d)) % p
                    if val1 == 0 or valm1 == 0:
                        return True
                elif (d & 1) == 0:
                    k = d // 2
                    zp = _poly_powmod([0, 1], (p ** k) + 1, h_d, p)
                    # zp - 1
                    zp_m1 = list(zp) if zp else [0]
                    zp_m1[0] = (zp_m1[0] - 1) % p
                    zp_m1 = _poly_trim_mod(zp_m1, p)
                    sr_gcd = _poly_gcd_mod(h_d, zp_m1, p)
                    if len(sr_gcd) > 1:
                        return True
                rem = _poly_div_exact_mod(rem, h_d, p)
                if len(rem) > 1:
                    # Reduce x_pow mod new rem
                    x_pow = _poly_powmod(x_pow, 1, rem, p)
            if len(rem) - 1 < 2 * (d + 1):
                # Remaining `rem` is either 1 or a single irreducible of degree deg(rem)
                if len(rem) > 1:
                    deg_r = len(rem) - 1
                    if deg_r == 1:
                        val1 = sum(rem) % p
                        valm1 = sum((c if (i % 2 == 0) else -c) for i, c in enumerate(rem)) % p
                        if val1 == 0 or valm1 == 0:
                            return True
                    elif (deg_r & 1) == 0:
                        if _is_self_reciprocal_mod(rem, p):
                            return True
                break
            d += 1
    return False


def build_autocorr_from_ruler(marks: Sequence[int]) -> List[int]:
    """Builds exact non-negative autocorrelation lags r[0..N] from sorted integer marks."""
    s = sorted(set(int(m) for m in marks))
    if not s:
        return [0]
    m0 = s[0]
    shifted = [x - m0 for x in s]
    n = shifted[-1]
    r = [0] * (n + 1)
    r[0] = len(shifted)
    for i in range(len(shifted)):
        for j in range(i + 1, len(shifted)):
            r[shifted[j] - shifted[i]] += 1
    return r


def algebraic_parity_norm_guard(
    autocorr_lags: Sequence[int],
    max_prime: int = 11,
) -> Dict[str, Any]:
    """
    Paper 24 Fast Algebraic Falsifier (`0` external CAS, `0` false positives on real integer
    autocorrelations r[d] = |A cap (A + d)|):
      1. Closed-form mod-2 square check: A(1) = r[0] + 2*sum_{d>=1} r[d] = k^2,
         and A(-1) = r[0] + 2*sum_{d>=1} (-1)^d r[d] = (k_even - k_odd)^2.
      2. Closed-form Eisenstein (L3, mod-3) norm check:
         A(omega) = r[0] + 2*S0 - S1 - S2 (where S_j = sum_{d=j mod 3, d>=1} r[d]) must be
         an Eisenstein norm (a^2 - ab + b^2).
      3. Closed-form Gaussian (L4, mod-4) norm check:
         A(i) = r[0] + 2*(S0 - S2) (mod 4) must be a Gaussian norm (a^2 + b^2).
      4. Universal-Field Galois Self-Reciprocal Parity over F_p[X] for primes p <= max_prime.
    """
    r = [int(x) for x in autocorr_lags]
    if not r or r[0] < 0:
        return {"passed": False, "rejected_by": "invalid_input", "checks": {}}
    n = len(r) - 1
    k = r[0]

    a_pos1 = k + 2 * sum(r[1:])
    a_neg1 = k + 2 * sum((-r[d] if (d & 1) else r[d]) for d in range(1, len(r)))

    # Eisenstein L3 norm: |P(e^(2*pi*i/3))|^2 = r[0] + 2*S0 - (S1 + S2)
    s3 = [0, 0, 0]
    for d in range(1, len(r)):
        s3[d % 3] += r[d]
    l3_val = k + 2 * s3[0] - s3[1] - s3[2]

    # Gaussian L4 norm: |P(i)|^2 = r[0] + 2*(S0 - S2)
    s4 = [0, 0, 0, 0]
    for d in range(1, len(r)):
        s4[d % 4] += r[d]
    l4_val = k + 2 * (s4[0] - s4[2])

    checks: Dict[str, Any] = {
        "eval_pos1_square": _is_int_square(a_pos1),
        "eval_neg1_square": _is_int_square(a_neg1),
        "eisenstein_L3_norm": _is_eisenstein_norm(l3_val),
        "gaussian_L4_norm": _is_gaussian_norm(l4_val),
        "L3_value": l3_val,
        "L4_value": l4_val,
    }
    if not checks["eval_pos1_square"]:
        return {"passed": False, "rejected_by": "A(1)_not_square", "checks": checks}
    if not checks["eval_neg1_square"]:
        return {"passed": False, "rejected_by": "A(-1)_not_square", "checks": checks}
    if not checks["eisenstein_L3_norm"]:
        return {"passed": False, "rejected_by": "eisenstein_L3_norm", "checks": checks}
    if not checks["gaussian_L4_norm"]:
        return {"passed": False, "rejected_by": "gaussian_L4_norm", "checks": checks}

    # Build palindromic polynomial A(z) = sum_{d=-N}^{N} r[|d|] z^(d+N)
    poly = [r[abs(d - n)] for d in range(2 * n + 1)]
    primes = [p for p in (2, 3, 5, 7, 11, 13, 17, 19, 23) if p <= max_prime]
    galois_results: Dict[int, bool] = {}
    for p in primes:
        violated = _has_self_reciprocal_odd_mult_mod(poly, p)
        galois_results[p] = not violated
        if violated:
            checks["galois_parity_by_prime"] = galois_results
            return {
                "passed": False,
                "rejected_by": f"galois_self_reciprocal_parity_F{p}",
                "checks": checks,
            }
    checks["galois_parity_by_prime"] = galois_results
    return {"passed": True, "rejected_by": None, "checks": checks}


def verify_farkas_dual_certificate(
    A: Sequence[Sequence[Union[int, float, str, Fraction]]],
    b: Sequence[Union[int, float, str, Fraction]],
    y: Sequence[Union[int, float, str, Fraction]],
    strict_rational: bool = True,
) -> Dict[str, Any]:
    """
    Paper 24 Certify-Once, Verify-Anywhere Exact O(m*n) Farkas Dual Verifier.
    Certifies infeasibility of { x >= 0 : A x <= b } via dual vector y >= 0 satisfying:
        (1) y >= 0
        (2) y^T A >= 0  (componentwise)
        (3) y^T b <  0  (strict separation)
    When strict_rational=True, converts all inputs via exact `fractions.Fraction`
    with zero floating-point rounding gap.
    """
    m = len(A)
    if m == 0 or len(b) != m or len(y) != m:
        return {"certified_infeasible": False, "reason": "dimension_mismatch"}
    n = len(A[0])
    if any(len(row) != n for row in A):
        return {"certified_infeasible": False, "reason": "ragged_matrix"}

    def _conv(v: Union[int, float, str, Fraction]) -> Union[Fraction, float]:
        if strict_rational:
            return v if isinstance(v, Fraction) else Fraction(str(v))
        return float(v)

    y_vec = [_conv(v) for v in y]
    b_vec = [_conv(v) for v in b]
    zero = Fraction(0) if strict_rational else 0.0

    min_y = min(y_vec)
    if min_y < zero:
        return {
            "certified_infeasible": False,
            "reason": "negative_dual_weight",
            "min_y": float(min_y),
        }

    # Compute y^T A
    yA = []
    for j in range(n):
        acc = zero
        for i in range(m):
            acc += y_vec[i] * _conv(A[i][j])
        yA.append(acc)

    min_yA = min(yA) if yA else zero
    yb = zero
    for i in range(m):
        yb += y_vec[i] * b_vec[i]

    certified = (min_y >= zero) and (min_yA >= zero) and (yb < zero)
    return {
        "certified_infeasible": bool(certified),
        "strict_rational": bool(strict_rational),
        "min_y": float(min_y),
        "min_yA": float(min_yA),
        "y_dot_b": float(yb),
        "y_dot_b_exact": str(yb) if strict_rational else f"{yb:.12g}",
        "reason": "certified_farkas_hyperplane" if certified else "not_separating",
    }
