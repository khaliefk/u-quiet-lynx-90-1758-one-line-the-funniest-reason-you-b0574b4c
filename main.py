#!/usr/bin/env python3
"""Write the one-line late excuse entry for the make.fun bounty."""

import os

# Chosen from 14 candidates across different angles (GPS, Roomba, toddler,
# tortoise, elevator, duck, fridge, ...): the cat-bouncer line is the clearest
# funny excuse on first read, takes an unexpected turn, ends on a quotable
# punchline, paints a doorway scene, and stays tight in one sentence.
ENTRY = (
    "Sorry, my cat planted herself in the doorway like a bouncer, checked "
    "her list twice, and my name still wasn't on it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be one line"

    candidates = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            print(f"wrote {len(ENTRY)} chars to {path}")
            return
        except OSError as exc:
            last_error = exc
    raise SystemExit(f"could not write entry: {last_error}")


if __name__ == "__main__":
    main()
