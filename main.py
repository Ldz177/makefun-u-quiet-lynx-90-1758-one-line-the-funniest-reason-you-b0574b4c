"""Write the winning one-line late excuse to /output/entry.txt.

Final line verified against fresh challengers and variants; kept unchanged.
MIT licensed.
"""

import os

LINE = (
    "Sorry I'm late: I helped an old lady cross the street, "
    "she helped me cross back because I looked lost, and we're tied 2-2."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
