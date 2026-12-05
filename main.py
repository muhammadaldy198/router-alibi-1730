#!/usr/bin/env python3
"""Write the router's alibi to the output file."""

import os

# A household appliance with strong opinions about household income.
LINE = "Sorry I dropped mid-salary negotiation—you said 'flexible' three times, and someone here enjoys electricity."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
