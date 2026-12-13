"""Write the character's one-star Yelp review to /output/entry.txt."""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Parked me AFK in a tavern for three days; "
    "I returned owing rent, knowing the innkeeper's entire divorce. "
    "One star. No tip."
)


def main():
    assert 1 <= len(LINE) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
