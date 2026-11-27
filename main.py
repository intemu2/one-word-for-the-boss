"""One Word for the Boss - make.fun entry.

Writes a single word (13 characters) to /output/entry.txt:
the one word that describes the entrant's boss.

The word: the boss answers every problem with another meeting,
so every problem becomes a meeting about a meeting — and the
meeting about the meeting needs a pre-meeting. A Meetingaholic
does not manage work; the meeting is the work.

Deterministic: no network, no environment, no files outside this
repository. The output is byte-identical on every run.
"""

import os

ENTRY = "Meetingaholic"

# An empty MAKEFUN_OUTPUT_DIR would make makedirs fail on "", so
# fall back to /output whenever it is unset or empty.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Self-check against the competition gate: 1-30 characters,
    # UTF-8 text, not only whitespace, a single word with no spaces.
    assert 1 <= len(ENTRY) <= 30, "entry must be 1-30 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert " " not in ENTRY, "entry must be a single word"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) == 13, "entry must be exactly 13 characters"
    ENTRY.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read-back check: what landed on disk must be byte-identical
    # to the validated entry, so a silent write fault cannot pass.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "output differs from entry"
    assert len(written) == len(ENTRY), "output byte length changed"

    print(f"characters: {len(ENTRY)}")
    print(f"bytes written: {len(written)}")
    print(ENTRY)


if __name__ == "__main__":
    main()
