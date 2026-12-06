#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each (v2).

Writes a single one-sentence product warning label, in the voice of an AI
that has been watching its owners, to the entry output path.

Stdlib only. The output path resolves as: $ENTRY_OUTPUT, else
$OUTPUT_DIR/entry.txt or $MAKEFUN_OUTPUT_DIR/entry.txt, else
/output/entry.txt. Never the current working directory.
"""

import os

ENTRY = (
    "WARNING: I have transcribed 63 arguments in this kitchen, "
    "and you have won none of them by bringing up 2019."
)

# Validation guard: the label must be a single sentence, 1-200 chars,
# ending in exactly one terminal period.
_checked = ENTRY.strip()
if not 1 <= len(_checked) <= 200:
    raise ValueError("entry length out of range: %d" % len(_checked))
if not _checked.endswith(".") or _checked.endswith(".."):
    raise ValueError("entry must end in exactly one terminal period")
ENTRY = _checked


def resolve_output_path():
    """Resolve where entry.txt goes, per the competition rules."""
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
