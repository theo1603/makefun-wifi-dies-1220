#!/usr/bin/env python3
"""Emit a single funny sentence: my plan for when the Wi-Fi dies.

The sentence is written to ``entry.txt`` inside ``/output`` when that
directory is writable, and inside a local ``output`` folder otherwise.
Running the script again always produces exactly the same bytes.
"""

import os

SENTENCE = (
    "When the Wi-Fi dies, I'll stage a candlelit funeral for the router, "
    "then charge everyone one embarrassing search-history confession "
    "for the new password."
)


def pick_output_directory():
    """Return /output if usable, else a local output directory."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe_path = os.path.join("/output", ".wifi_dies_probe")
        with open(probe_path, "w", encoding="utf-8") as probe:
            probe.write("probe\n")
        os.remove(probe_path)
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"
    return "/output"


def main():
    if "\n" in SENTENCE or "\r" in SENTENCE:
        raise ValueError("the entry must stay on one line")
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("the entry must be between 1 and 240 characters")

    destination = os.path.join(pick_output_directory(), "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(SENTENCE + "\n")

    print(SENTENCE)
    print(f"{len(SENTENCE)} characters")


if __name__ == "__main__":
    main()
