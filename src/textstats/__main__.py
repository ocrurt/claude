"""Command-line entry point: ``python -m textstats FILE``."""

import argparse
import sys

from .report import build_report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="textstats", description="Print text statistics.")
    parser.add_argument("file", help="text file to analyse, or - for stdin")
    parser.add_argument("-n", type=int, default=5, help="number of top words to show")
    args = parser.parse_args(argv)

    if args.file == "-":
        text = sys.stdin.read()
    else:
        with open(args.file, encoding="utf-8") as handle:
            text = handle.read()

    print(build_report(text, args.n).format())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
