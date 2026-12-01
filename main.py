#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — writes the entry to /output/entry.txt."""

ENTRY = "This week, Saturn enters your on-call rotation: the page that wakes you at 3 a.m. will be for the service you wrote yourself."


def main() -> None:
    # Gate: /output/entry.txt must hold 1-159 UTF-8 chars, one horoscope line.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 159, f"entry must be 1-159 chars, got {len(text)}"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
