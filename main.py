"""Write the one-line snooze excuse for the make.fun competition."""

import os

ENTRY = (
    "Yesterday-me set this alarm like a delusional optimist; "
    "present-me hit snooze in self-defense."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
