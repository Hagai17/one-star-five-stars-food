#!/usr/bin/env python3
"""One Star, Five Stars for the Food — make.fun entry.

Writes one sentence (an alien tourist's one-star review of Earth that
still compliments the food) to /output/entry.txt and prints it.
Gate: UTF-8 text of 1 to 200 characters.
"""

ENTRY = "One star — the dominant species eats a fruit that sets its own mouth on fire, then sweats, weeps, and orders another; I have wept through four bowls and requested the recipe for my home world."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
