#!/usr/bin/env python3
"""One-line recipe for the perfect pancakes (make.fun entry).

Writes the single recipe line to /output/entry.txt, creating the
output directory first so the program also runs outside the grader.
"""
import os

LINE = (
    "Whisk 120g flour, 180ml buttermilk, 1 tsp baking powder, ½ tsp soda "
    "for its acid, sugar, salt, yolk, brown butter; rest 10 min, fold in "
    "whipped white, fry medium-low, flip as bubbles pop, never press."
)


REQUIRED = ("120g flour", "180ml buttermilk", "baking powder", "soda",
            "rest 10 min", "medium-low", "bubbles pop")


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    for token in REQUIRED:
        assert token in LINE, token
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
