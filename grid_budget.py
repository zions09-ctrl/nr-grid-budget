"""Count resource elements in a rectangular allocation with per-symbol masks."""

import argparse


def count_grid(prbs, symbols, reservations):
    """Return (total, reserved, available). Each mask repeats in every PRB."""
    if prbs < 1 or symbols < 1:
        raise ValueError("PRB and symbol counts must be positive")
    masks = {}
    for symbol, mask in reservations:
        if not 0 <= symbol < symbols:
            raise ValueError(f"symbol {symbol} is outside the allocation")
        if not 0 <= mask <= 0xfff:
            raise ValueError("each mask must fit in 12 bits")
        masks[symbol] = masks.get(symbol, 0) | mask

    total = prbs * symbols * 12
    reserved = prbs * sum(mask.bit_count() for mask in masks.values())
    return total, reserved, total - reserved


def parse_reservation(value):
    try:
        symbol, mask = value.split(":")
        return int(symbol), int(mask, 0)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("expected SYMBOL:MASK, e.g. 2:0x555") from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prbs", type=int, required=True)
    parser.add_argument("--symbols", type=int, required=True)
    parser.add_argument("--reserve", action="append", type=parse_reservation,
                        default=[], metavar="SYMBOL:MASK")
    args = parser.parse_args()
    try:
        total, reserved, available = count_grid(args.prbs, args.symbols, args.reserve)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"total={total} reserved={reserved} available={available}")


if __name__ == "__main__":
    main()
