"""Exact-arithmetic audit of the ShiftMind abstract (arXiv:2612.44685).

Abstract-only: this module does not reimplement ShiftMind, the NMR
specialist, or dual-system RL.  It checks what the reported numbers
imply, what they bound, and what they leave unidentified.  Every
quantity labelled "toy" is an explicit modelling assumption, not a
claim about the original system.
"""

from fractions import Fraction
import math

# --- Numbers stated in the abstract -------------------------------------
RECORDS = 400_613            # molecular records
QA_PAIRS = 23_808            # bilingual question pairs constructed
TOTAL_B = 176                # ShiftMind-176B
ACTIVE_B = 6                 # active backbone parameters per token (B)
SPECTUNE_N = 524
SPECTUNE_TOP1_PCT = Fraction(9141, 100)      # 91.41%
FAIR_N = 500
FAIR_TOP1_PCT = Fraction(9020, 100)          # 90.20% with formula
OVERALL_PCT = Fraction(9082, 100)            # 90.82% overall
TOP20_GAP_PCT = Fraction(401, 100)           # +4.01 points vs specialist top-20


def counts_consistent_with_rounded_pct(pct: Fraction, n: int) -> list[int]:
    """Integer counts k whose 100*k/n rounds (half-up, 2 dp) to ``pct``."""
    lo = (pct - Fraction(1, 200)) * n / 100   # inclusive lower bound on k
    hi = (pct + Fraction(1, 200)) * n / 100   # exclusive upper bound on k
    return [k for k in range(n + 1) if lo <= k < hi]


def spectune_correct() -> int:
    ks = counts_consistent_with_rounded_pct(SPECTUNE_TOP1_PCT, SPECTUNE_N)
    assert len(ks) == 1
    return ks[0]


def fair_correct() -> int:
    ks = counts_consistent_with_rounded_pct(FAIR_TOP1_PCT, FAIR_N)
    assert len(ks) == 1
    return ks[0]


def pooled() -> tuple[int, int, Fraction]:
    """Pooled correct/total across both benchmarks, as a percentage."""
    k = spectune_correct() + fair_correct()
    n = SPECTUNE_N + FAIR_N
    return k, n, Fraction(100 * k, n)


def specialist_top20_gap_items() -> int:
    """Item gap implied by the rounded +4.01-point headline."""
    ks = counts_consistent_with_rounded_pct(TOP20_GAP_PCT, SPECTUNE_N)
    assert len(ks) == 1
    return ks[0]


def specialist_top20_correct() -> int:
    return spectune_correct() - specialist_top20_gap_items()


def intersection_bounds() -> tuple[int, int]:
    """Bounds on |agent-correct AND inside specialist top-20|.

    Frechet bounds from the two margins alone; the abstract does not
    report the overlap itself.
    """
    a, b, n = spectune_correct(), specialist_top20_correct(), SPECTUNE_N
    return max(0, a + b - n), min(a, b)


def recovered_bounds() -> tuple[int, int]:
    """Agent-correct answers outside the specialist top-20: (min, max)."""
    lo, hi = intersection_bounds()
    a = spectune_correct()
    return a - hi, a - lo


def wilson(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    """Wilson score interval (proportion), toy iid assumption."""
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def data_yield() -> Fraction:
    """QA pairs per molecular record (not a usage rate: reuse unknown)."""
    return Fraction(QA_PAIRS, RECORDS)


def active_fraction() -> Fraction:
    return Fraction(ACTIVE_B, TOTAL_B)


def toy_loop_active_passes(loops: int) -> int:
    """Toy: active-parameter passes per token if the loop runs L times.

    The abstract mentions a looped Transformer and recursive
    self-improvement at inference but gives no loop count, token
    count, latency, or cost, so accuracy is not compute-normalised.
    """
    return ACTIVE_B * loops
