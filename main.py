#!/usr/bin/env python3
"""Write one funny sentence giving a plan for when the Wi-Fi dies."""

import os

LINE = (
    "When the Wi-Fi dies, I'll hold a candlelit router funeral, then make "
    "everyone earn the password back by acting out their last search history."
)


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main():
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 240, "must be 1-240 characters"
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
