"""Command-line entry point."""

from __future__ import annotations

import argparse

from qready import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="qready",
        description=(
            "Scan TLS and SSH endpoints for quantum-vulnerable key exchange. "
            "Only scan systems you are authorized to test."
        ),
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: list[str] | None = None) -> int:
    build_parser().parse_args(argv)
    return 0
