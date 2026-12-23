"""One line naming Santa's backup reindeer.

The entry is written to /output/entry.txt when that directory is
available, and always echoed to stdout.
"""

import os

ENTRY = (
    "Meet Plan Bambi: Santa's backup reindeer, promoted after "
    "Dasher called in sick and the sleigh union demanded a sub."
)


def main() -> None:
    # One line, at most 160 characters, naming the backup reindeer.
    assert len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
