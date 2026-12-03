#!/usr/bin/env python3
"""Midnight Honey-Peanut Rescue: a 2:47 a.m. toast recipe.

One slice of bread, four ordinary pantry ingredients, three steps.
The entry is assembled from parts (bread, ingredients, steps) and
validated against the contest limits before it is written, so the
submitted text always fits the gate: 1-600 chars, 1 slice, <=4 items.
Every ingredient and step is checked to survive the assembly: if a
part goes missing from the text, the run fails instead of submitting
a broken recipe.

Usage:  python3 main.py
Output: /output/entry.txt
"""
import os

CLOCK = "2:47 a.m."
DISH = "Midnight Honey-Peanut Rescue"
BREAD = "One slice of white sandwich bread"
INGREDIENTS = [
    "1 tablespoon creamy peanut butter",
    "1 teaspoon honey",
    "half a banana",
    "a pinch of flaky sea salt",
]
STEPS = [
    "Toast the bread golden at the edges, soft inside.",
    "Spread the peanut butter thick while the toast is hot, "
    "so it melts into the crumb.",
    "Lay thin banana slices in one row, drizzle the honey in a "
    "zigzag, finish with the salt -- it makes the sweet taste sweeter.",
]
CLOSING = (
    "Eat it standing in the dark, over the sink. "
    "No plate, no crumbs, no going back to bed hungry."
)

MAX_CHARS = 600


def build_entry() -> str:
    """Join the four paragraphs: hour, bread, steps, closing."""
    opening = "{} The fridge hums, your stomach growls. Make the {}.".format(
        CLOCK, DISH
    )
    pantry = "Four pantry friends: {}.".format(", ".join(INGREDIENTS))
    bread = "{}. {}".format(BREAD, pantry)
    steps = " ".join(STEPS)
    return "\n\n".join([opening, bread, steps, CLOSING])


def validate(entry: str) -> None:
    """Raise if the entry breaks a contest rule."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry is {} chars, outside 1-{} range".format(
            len(entry), MAX_CHARS))
    if len(INGREDIENTS) > 4:
        raise ValueError("too many ingredients: {}".format(len(INGREDIENTS)))
    for step in STEPS:
        if step not in entry:
            raise ValueError("missing step: {!r}".format(step))
    for item in INGREDIENTS:
        if item not in entry:
            raise ValueError("missing ingredient: {!r}".format(item))
    if DISH not in entry:
        raise ValueError("dish name missing from entry")


def main() -> None:
    entry = build_entry()
    validate(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("wrote /output/entry.txt ({} chars)".format(len(entry)))


if __name__ == "__main__":
    main()
