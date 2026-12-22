#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to /output/entry.txt."""

import os
import sys

LINES = (
    "Golden Pear Blossom, 10 ml, inspired by J'adore - an original blend, "
    "not its proprietary formula. Use fragrance oils, clean spray bottle.",
    "Base: 6 drops vanilla, 5 drops musk, 3 drops cedar, 2 drops blackberry.",
    "Heart: 8 drops jasmine, 6 drops tuberose, 5 drops lily-of-the-valley, "
    "4 drops freesia, 4 drops rose, 3 drops orchid, 3 drops violet, 2 drops plum.",
    "Top: 5 drops pear, 4 drops peach, 4 drops mandarin, 3 drops bergamot, "
    "2 drops melon, 2 drops magnolia.",
    "Carrier: 8.5 g perfumer's alcohol.",
    "Mix: pour in alcohol, add base drops and swirl 30 seconds. "
    "Add heart drops and swirl, then top drops last; cap and shake gently 1 minute.",
    "Macerate 12 days in a dark cupboard, shaking daily; judge only after "
    "day 12, when the floral heart settles over the warm base. Label and date it.",
    "Patch test: spray inner elbow once, wait 24 hours; stop if it "
    "itches or reddens, and keep away from eyes and flames.",
)


def entry_text():
    return "\n".join(LINES) + "\n"


def output_path():
    if len(sys.argv) > 1:
        return os.path.join(sys.argv[1], "entry.txt")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


REQUIRED_NOTES = (
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet", "musk", "vanilla", "cedar", "blackberry",
)


def check(text):
    if not 1 <= len(text) <= 900:
        raise ValueError("entry must be 1-900 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError("missing notes: %s" % ", ".join(missing))
    for phrase in ("drops", "8.5 g", "base", "heart", "top",
                   "Macerate 12 days", "Patch test"):
        if phrase not in text:
            raise ValueError("missing required part: %s" % phrase)


def main():
    text = entry_text()
    check(text)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("read-back does not match entry text")


if __name__ == "__main__":
    main()
