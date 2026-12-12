#!/usr/bin/env python3
"""Write one loading-screen tip for real life to /output/entry.txt."""

import os

LINE = (
    "Tip: Booking a dentist takes two minutes, which is why you've "
    "been chewing on one side since March."
)


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write_probe")
        with open(probe, "w", encoding="utf-8") as f:
            f.write("")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main():
    assert "\n" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 160, f"must be 1-160 chars, got {len(LINE)}"
    words = LINE.split()
    assert len(words) <= 25, f"must be at most 25 words, got {len(words)}"
    # Single sentence: exactly one sentence-ending mark, at the end.
    assert LINE.endswith((".", "!", "?")), "must end a sentence"
    assert sum(LINE.count(mark) for mark in ".!?") == 1, "must be one sentence"

    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters, {len(words)} words")


if __name__ == "__main__":
    main()
