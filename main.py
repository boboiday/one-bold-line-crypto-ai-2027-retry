#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027."""

from pathlib import Path

ENTRY = "By December 2027, AI agents will be stablecoins' biggest spenders, paying other agents by the second for compute, data and verification while most active wallets belong to no human."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("bold-line entry must stay one unbroken line within the 200-character gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
