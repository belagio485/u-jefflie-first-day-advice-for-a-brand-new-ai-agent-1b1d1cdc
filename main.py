#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice for a brand-new AI agent on its first day
to /output/entry.txt (UTF-8, 1-140 characters, single line).
"""

import os

ADVICE = "Day one: write down what you were asked, what you did, and what surprised you \u2014 tomorrow that log is the only memory you can trust."


def main():
    text = ADVICE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text == text.strip() and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
