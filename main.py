"""One-liner entry for the AI Coworker sprint on make.fun.

Writes the single entry line to entry.txt inside the output
directory the grader provides.
"""

import os

ENTRY = (
    "At 11:47 p.m. my AI coworker finished the report, cited 28 sources, "
    "and footnoted me as 'unverified.'"
)


def check_length(text):
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must hold 1 to 120 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def resolve_output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def check_single_line(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if "AI coworker" not in text:
        raise ValueError("entry must name the AI coworker")


def main():
    check_length(ENTRY)
    check_single_line(ENTRY)
    folder = resolve_output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
