"""The Honest Excuse — one line for the boss, honest enough to work.

The mechanism: a status update that was technically a lie of omission.
Everyone who has sat in a standup knows the 90% that means the hard part
has not been touched, and the confession lands because it admits the
real reason the number was chosen.
"""

import os

LINE = (
    "At Tuesday's standup I said 90% done, because "
    "'the hard part is untouched' felt too honest."
)


def main() -> None:
    # Gate guard: the sealed scorer takes 1-280 UTF-8 characters, one line.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
