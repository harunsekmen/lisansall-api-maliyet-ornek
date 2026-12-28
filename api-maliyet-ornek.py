"""Estimate a text workload's list-price cost from a dated local tariff snapshot."""

import argparse
import csv
from decimal import Decimal
from pathlib import Path


def nonnegative(value):
    count = int(value)
    if count < 0:
        raise argparse.ArgumentTypeError("must be nonnegative")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model")
    parser.add_argument("--requests", type=nonnegative, required=True)
    parser.add_argument("--input", type=nonnegative, required=True)
    parser.add_argument("--cached", type=nonnegative, default=0)
    parser.add_argument("--output", type=nonnegative, required=True)
    parser.add_argument("--rate", type=Decimal, required=True, help="TRY per USD")
    parser.add_argument("--off-peak", action="store_true")
    args = parser.parse_args()

    if args.cached > args.input:
        parser.error("cached input cannot exceed total input")
    if args.requests == 0 or not args.rate.is_finite() or args.rate <= 0:
        parser.error("requests and rate must be positive")

    snapshot = Path(__file__).with_name("tarifeler.csv")
    with snapshot.open(encoding="utf-8", newline="") as source:
        prices = list(csv.DictReader(source))
    applicable = {"off_peak"} if args.off_peak else {"standard", "peak"}
    row = next((r for r in prices if r["model_id"] == args.model and r["tariff"] in applicable), None)
    if row is None:
        parser.error("model or tariff is unavailable in the local price snapshot")

    uncached_cost = (args.input - args.cached) * Decimal(row["input"])
    cached_cost = args.cached * Decimal(row["cached_input"])
    output_cost = args.output * Decimal(row["output"])
    usd = args.requests * (uncached_cost + cached_cost + output_cost) / Decimal(1_000_000)
    print(f"{args.model}: {usd:.4f} USD | {usd * args.rate:.4f} TRY")
    print(f"Tarife kaynağı: {row['source']} · Doğrulama tarihi: {row['verified_on']}")


if __name__ == "__main__":
    main()
