"""One-Line Laugh-Off entry (variant 3).

Writes a single funny line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``.

The joke is one concrete kitchen disaster with an escalating twist:
cooking dinner to impress a date ends with the fire department
treating the narrator's address as a regular stop. Home cooking
and dating, a fresh family neither earlier variant used (variant 1
was a parrot and a marriage, variant 2 was IT and a laptop). One
scene, one turn, no setup outside the line itself. Stdlib only,
deterministic, no network at runtime.
"""

import os

ENTRY = (
    "I cooked dinner to impress my date, so the fire department "
    "now has my address saved as a favorite."
)

# Competition gate for entry.txt: at least one character, at most
# two hundred. ENTRY is 98 characters, comfortably inside the window.
GATE_LOWER = 1
GATE_UPPER = 200

DEFAULT_OUTPUT_FOLDER = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
OUTPUT_FILENAME = "entry.txt"


def _resolve_destination_folder() -> str:
    """Pick where entry.txt goes.

    The harness may point us elsewhere through MAKEFUN_OUTPUT_DIR;
    when it does not, fall back to the conventional /output folder.
    """
    chosen = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    if not chosen:
        chosen = DEFAULT_OUTPUT_FOLDER
    return chosen


def _check_gate(line: str) -> int:
    """Self-check the joke against the 1-200 character gate.

    Returns the measured length and raises ValueError if the line
    ever drifts outside the gate, picks up a control character, or
    carries stray surrounding whitespace that would silently change
    what the gate actually counts.
    """
    measured = len(line)
    if measured < GATE_LOWER or measured > GATE_UPPER:
        raise ValueError(
            f"entry is {measured} characters, "
            f"outside the {GATE_LOWER}-{GATE_UPPER} gate"
        )
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry contains a control character")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    return measured


def _persist(payload: str, folder: str) -> str:
    """Create the output folder if needed and write entry.txt.

    No trailing newline is added and nothing is reformatted, so the
    file holds precisely the joke line and nothing else. That keeps
    the output byte-identical on every run.
    """
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, OUTPUT_FILENAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(payload)
    return target


def main() -> int:
    """Validate the joke, write it, and report the result."""
    folder = _resolve_destination_folder()
    counted = _check_gate(ENTRY)
    target = _persist(ENTRY, folder)
    print(f"wrote {counted} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
