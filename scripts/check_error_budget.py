#!/usr/bin/env python3
"""Calculates remaining monthly SLO error budget."""
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="SLO Error Budget Calculator")
    parser.add_argument("--slo", type=float, default=99.9, help="SLO target percentage")
    parser.add_argument("--bad-minutes", type=float, required=True, help="Downtime minutes observed")
    args = parser.parse_args()

    total_minutes_30d = 30 * 24 * 60
    budget_minutes = total_minutes_30d * (1 - (args.slo / 100.0))
    remaining = budget_minutes - args.bad_minutes
    pct_used = (args.bad_minutes / budget_minutes) * 100 if budget_minutes > 0 else 100

    print(f"SLO: {args.slo}% | Total Budget: {budget_minutes:.2f}m | Used: {args.bad_minutes:.2f}m ({pct_used:.1f}%) | Remaining: {remaining:.2f}m")
    sys.exit(1 if remaining < 0 else 0)

if __name__ == "__main__":
    main()
