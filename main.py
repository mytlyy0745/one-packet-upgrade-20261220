"""One Packet, One Genius Upgrade - judged-artifact entry.

Writes a single sentence (<=178 chars including the trailing newline)
to /output/entry.txt, falling back to ./entry.txt for local runs.
Standard library only.
"""

import os

ENTRY_TEXT = (
    "Off the heat, whisk a raw egg yolk with butter and hot noodle water "
    "into a glossy emulsion, then toss noodles through until each strand "
    "turns silky, savory, and carbonara-shiny."
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    assert text, "entry must not be empty"
    assert text.endswith("."), "entry must be a complete sentence"
    # One sentence: no internal sentence terminators.
    assert text.count(".") == 1, "entry must be exactly one sentence"
    payload = text + "\n"
    assert 1 <= len(payload) <= 178, f"entry.txt must be 1-178 chars, got {len(payload)}"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(payload)


if __name__ == "__main__":
    main()
