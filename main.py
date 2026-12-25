"""Wi-Fi router excuse — make.fun one-line entry.

Writes one line (at most 160 characters), spoken by a Wi-Fi
router explaining why it dropped your call, to
/output/entry.txt. The joke gives the router a human motive:
it panicked at the boss's name and faked the drop to dodge a
meeting that should have been an email.
Revised: "fake a dropped call" beats a technical excuse
because the router confessing intent is the surprise, and
the boss/meeting pairing lands without any setup.
"""
import os

ENTRY = (
    "Sorry, I saw your boss calling and panicked: even routers "
    "fake a dropped call to dodge a meeting that could have "
    "been an email."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
