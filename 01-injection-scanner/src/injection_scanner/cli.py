"""Command-line entry point. The real scanning arrives in the MVP milestone (see docs/design.md)."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from injection_scanner import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="injection-scan",
        description="Scan text, files or web pages for prompt-injection payloads.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("targets", nargs="*", help="Files, folders or URLs to scan.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if not args.targets:
        print("Nothing to scan yet. Pass a file, folder or URL.", file=sys.stderr)
        return 2
    print("Scanner not implemented yet: see 01-injection-scanner/docs/design.md", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
