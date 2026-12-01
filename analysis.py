"""Reproduce the LiftOff case study calculations from data/results.csv.
Run: python3 analysis.py (standard library only).
"""
import csv
from decimal import Decimal
from pathlib import Path

with (Path(__file__).parent / "data" / "results.csv").open(newline="", encoding="utf-8") as file:
    values = {row["metric"]: Decimal(row["value"]) for row in csv.DictReader(file)}

initial = values["initial_equity"]
final = values["final_equity"]
print(f"Equity multiplier: {final / initial:.2f}x")
print(f"Equity increase: {(final / initial - 1) * 100:,.2f}%")
print(f"Pass threshold multiple: {final / values['pass_threshold']:.2f}x")
print(f"Local market equity ratio: {final / values['second_market_equity']:.2f}x")
print(f"Reported rank / enrolled cohort: {values['reported_final_rank'] / values['cohort_enrollment'] * 100:.3f}%")
