"""Estimate the cost of a single FDM print job."""

import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import json
import re


ZERO = Decimal("0")
CENT = Decimal("0.01")


def nonnegative_decimal(value):
    try:
        number = Decimal(value)
    except InvalidOperation as error:
        raise argparse.ArgumentTypeError("enter a valid number") from error
    if not number.is_finite() or not ZERO <= number <= 1_000_000:
        raise argparse.ArgumentTypeError("enter a finite number from 0 to 1,000,000")
    return number


def spool_mass(value):
    number = nonnegative_decimal(value)
    if number < Decimal("0.001"):
        raise argparse.ArgumentTypeError("spool filament mass must be at least 0.001 g")
    return number


def currency_code(value):
    if re.fullmatch(r"[A-Za-z]{3}", value) is None:
        raise argparse.ArgumentTypeError("enter a three-letter currency code, such as CNY")
    return value.upper()


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grams", required=True, type=nonnegative_decimal,
                        help="filament mass for the job, in grams")
    parser.add_argument("--hours", required=True, type=nonnegative_decimal,
                        help="print duration in decimal hours, e.g. 2.5 for 2 h 30 min")
    parser.add_argument("--spool-price", required=True, type=nonnegative_decimal,
                        help="price paid for one spool")
    parser.add_argument("--spool-grams", type=spool_mass, default=Decimal("1000"),
                        help="net weight of filament on the spool (default: 1000 g)")
    parser.add_argument("--waste-percent", type=nonnegative_decimal, default=ZERO,
                        help="extra material as a percent of --grams (default: 0)")
    parser.add_argument("--watts", type=nonnegative_decimal, default=ZERO,
                        help="average power draw during the print (default: 0)")
    parser.add_argument("--kwh-price", type=nonnegative_decimal, default=ZERO,
                        help="electricity cost per kWh (default: 0)")
    parser.add_argument("--machine-hourly", type=nonnegative_decimal, default=ZERO,
                        help="equipment cost per print hour (default: 0)")
    parser.add_argument("--extra", type=nonnegative_decimal, default=ZERO,
                        help="any extra cost for the entire job (default: 0)")
    parser.add_argument("--currency", type=currency_code, default="CNY",
                        help="three-letter currency label used in output (default: CNY)")
    parser.add_argument("--json", action="store_true", help="output a JSON object")
    return parser.parse_args()


def money(value):
    return str(value.quantize(CENT, rounding=ROUND_HALF_UP))


def main():
    args = parse_args()
    effective_grams = args.grams * (1 + args.waste_percent / 100)
    energy_kwh = args.hours * args.watts / 1000
    costs = {
        "material": effective_grams / args.spool_grams * args.spool_price,
        "electricity": energy_kwh * args.kwh_price,
        "machine": args.hours * args.machine_hourly,
        "extra": args.extra,
    }
    total = sum(costs.values(), ZERO)

    if args.json:
        result = {key: money(value) for key, value in costs.items()}
        result.update(currency=args.currency, total=money(total))
        print(json.dumps(result, indent=2))
        return

    for label, value in costs.items():
        print(f"{label.title():<12} {money(value):>9} {args.currency}")
    print(f"{'Total':<12} {money(total):>9} {args.currency}")


if __name__ == "__main__":
    main()
