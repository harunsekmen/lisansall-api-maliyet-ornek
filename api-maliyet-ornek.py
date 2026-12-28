"""Print the estimated list-price cost of a text workload from Lisansall's CSV."""

import argparse
import csv
from decimal import Decimal
import io
from urllib.request import Request, urlopen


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

    url = "https://lisansall.com/api-token-maliyeti/fiyatlar.csv"
    request = Request(url, headers={"User-Agent": "Lisansall API cost example/1.0", "Accept": "text/csv"})
    with urlopen(request, timeout=10) as response:
        prices = list(csv.DictReader(io.TextIOWrapper(response, encoding="utf-8")))
    applicable = {"off_peak"} if args.off_peak else {"standard", "peak"}
    row = next((r for r in prices if r["model_id"] == args.model and r["tariff"] in applicable), None)
    if row is None:
        parser.error("model or tariff is unavailable in the public price table")

    uncached_cost = (args.input - args.cached) * Decimal(row["input"])
    cached_cost = args.cached * Decimal(row["cached_input"])
    output_cost = args.output * Decimal(row["output"])
    usd = args.requests * (uncached_cost + cached_cost + output_cost) / Decimal(1_000_000)
    print(f"{args.model}: {usd:.4f} USD | {usd * args.rate:.4f} TRY")
    print(f"Tarife kaynağı: {row['source']} · Doğrulama tarihi: {row['verified_on']}")


if __name__ == "__main__":
    main()
