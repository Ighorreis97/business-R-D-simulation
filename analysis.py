"""Reproduce the LiftOff case study calculations from data/results.csv.
Run: python3 analysis.py (standard library only).
"""
import csv
from decimal import Decimal
from pathlib import Path

with (Path(__file__).parent / "data" / "results.csv").open(newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
    values = {row["metric"]: Decimal(row["value"]) for row in rows}

initial = values["initial_equity"]
final = values["final_equity"]
print(f"Equity multiplier: {final / initial:.2f}x")
print(f"Equity increase: {(final / initial - 1) * 100:,.2f}%")
print(f"Pass threshold multiple: {final / values['pass_threshold']:.2f}x")
print(f"Local market equity ratio: {final / values['second_market_equity']:.2f}x")
print(f"Final equity rank / enrolled cohort: {values['final_equity_rank'] / values['cohort_enrollment'] * 100:.3f}%")

print("\nFinal ranks relative to course enrollment:")
for row in rows:
    if row["overall_final_rank"]:
        rank = Decimal(row["overall_final_rank"])
        share = rank / values["cohort_enrollment"] * 100
        print(f"{row['metric']}: #{rank}/{values['cohort_enrollment']} (top {share:.2f}%)")
