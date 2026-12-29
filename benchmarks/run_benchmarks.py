"""Print the audit tables. Run: python3 benchmarks/run_benchmarks.py"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shiftmind_lab.core import (  # noqa: E402
    QA_PAIRS, RECORDS, active_fraction, data_yield, fair_correct,
    intersection_bounds, pooled, recovered_bounds,
    specialist_top20_correct, spectune_correct, toy_loop_active_passes,
    wilson,
)


def pct(fr: Fraction) -> str:
    return f"{float(fr) * 100:.4f}%"


print("== 1. Recovered integer counts (unique under 2-dp rounding) ==")
print(f"Spectune-524 Top-1 91.41% -> {spectune_correct()}/524 "
      f"({spectune_correct() / 524 * 100:.4f}%), errors {524 - spectune_correct()}")
print(f"FairNMR-500  Top-1 90.20% -> {fair_correct()}/500, "
      f"errors {500 - fair_correct()}")
k, n, p = pooled()
print(f"Pooled {k}/{n} = {float(p):.6f}% -> reported overall 90.82%")
print(f"Simple average of percentages = {(91.41 + 90.20) / 2:.3f}% "
      "(would round to 90.81, so 'overall' is the pooled figure)")

print("\n== 2. Specialist top-20 vs agent Top-1 (Spectune-524) ==")
print(f"Gap +4.01 points -> exactly {spectune_correct() - specialist_top20_correct()} items; "
      f"specialist top-20 coverage {specialist_top20_correct()}/524 "
      f"= {specialist_top20_correct() / 524 * 100:.4f}%")
print(f"Specialist top-20 misses: {524 - specialist_top20_correct()}")
lo, hi = intersection_bounds()
print(f"Overlap bounds (Frechet): [{lo}, {hi}]")
rlo, rhi = recovered_bounds()
print(f"Agent-correct outside specialist top-20: [{rlo}, {rhi}] items "
      f"= at least {rlo / 66 * 100:.2f}% of specialist misses, "
      f"at least {rlo / spectune_correct() * 100:.2f}% of agent correct")
print("Caveat: multiple System-1 calls could union beyond one top-20 list; "
      "call count not in abstract.")

print("\n== 3. Uncertainty (toy iid Wilson 95%) ==")
for label, kk, nn in [("Spectune", 479, 524), ("FairNMR", 451, 500),
                      ("Pooled", 930, 1024), ("Specialist top-20", 458, 524)]:
    a, b = wilson(kk, nn)
    print(f"{label:16s} {kk}/{nn}  [{a * 100:.2f}%, {b * 100:.2f}%]")

print("\n== 4. Data and model scale ==")
print(f"{QA_PAIRS} QA pairs / {RECORDS} records = {pct(data_yield())} pairs per record; "
      f"{RECORDS / QA_PAIRS:.3f} records per pair (reuse/filtering unknown)")
print(f"Bilingual pairs -> {2 * QA_PAIRS} questions if each pair is two languages")
print(f"Active fraction 6B/176B = {pct(active_fraction())}; "
      f"total/active = {176 / 6:.3f}x")
for loops in (1, 2, 4, 8, 16):
    print(f"  toy loops={loops:2d}: {toy_loop_active_passes(loops)}B active-param passes/token "
          "(loop count, tokens, latency not reported)")
