"""Write the one-line last-cookie excuse to /output/entry.txt."""

import os

LINE = (
    "I ate it because Grandma said save it for someone special; "
    "I held auditions, judged alone, and won unanimously."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
