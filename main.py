"""Write one line spoken by a suitcase right after the trip."""

import os

LINE = (
    "You sat on me to zip three outfits you never wore, "
    "then left me by the door for a week like unpacking was my job."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
