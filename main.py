"""Text From Dad entry.

Writes one dad reply to /output/entry.txt.
"""

import os

LINE = (
    "You paid HOW much for that? I could've built it in the garage "
    "for $12 and only three weekends. Anyway, proud of you. Check your oil."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
