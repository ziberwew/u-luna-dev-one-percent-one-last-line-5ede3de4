# SPDX-License-Identifier: MIT
"""One Percent, One Last Line — entry by Freya (@wew-ziber).

Writes the phone's final line to /output/entry.txt, falling back to a
local entry.txt when /output is not available.
"""

import os

LINE = "You ignored me at 20%, 10%, and 5%. At 1%, suddenly I'm family."


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-159 characters, one line.
    assert 1 <= len(LINE) <= 159 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
