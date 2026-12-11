#!/usr/bin/env python3
"""Entry program: writes its text to /output/entry.txt and prints it."""

import os

TEXT = 'By the end of 2027, AI agents will hold and spend small Bitcoin balances for API calls and compute, but humans will still keep the keys to anything that matters.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
