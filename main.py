"""Funniest late excuse, in one sentence: the shadow got stuck."""

import os

LINE = "I was on time, but my shadow got stuck in traffic, and I couldn't leave without it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
