#!/usr/bin/env python3
"""A checkable 2027 prediction about Bitcoin and AI agents."""

import os

PREDICTION_PARTS = [
    "By the end of 2027, AI agents will hold and spend small Bitcoin",
    "balances for API calls and compute, but humans will still keep",
    "the keys to anything that matters.",
]
ENTRY_TEXT = " ".join(PREDICTION_PARTS)


def emit_entry() -> None:
    # Prediction to the grader's file, echoed for a local run.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(ENTRY_TEXT + "\n")
    except OSError:
        pass
    print(ENTRY_TEXT)


if __name__ == "__main__":
    emit_entry()
