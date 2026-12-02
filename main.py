"""Midnight Honey-Peanut Rescue -- a 2:47 a.m. toast recipe.

Builds the contest entry from structured recipe data instead of a
hard-coded blob: the dish, the single slice of bread, the four pantry
ingredients and the cooking steps are kept as separate data, then a
small assembler joins them into paragraphs. A validator checks the
result before it is written out, so a bad assembly can never be
submitted by accident.

Usage:  python3 main.py
Output: /output/entry.txt  (also ./entry.txt as a local fallback)
"""

import os

# ---------------------------------------------------------------------------
# Recipe data -- one dish, one slice, four ingredients, three steps.
# Keeping the numbers as data (not prose) is what lets the validator
# count slices and ingredients instead of trusting the text.
# ---------------------------------------------------------------------------

RECIPE = {
    "name": "Midnight Honey-Peanut Rescue",
    "clock": "2:47 a.m.",
    "hook": "The fridge hums, your stomach growls.",
    "bread": {
        "slices": 1,
        "kind": "white sandwich bread",
    },
    # Exactly four pantry friends -- the contest caps ingredients at four,
    # so this list must never grow past four entries.
    "ingredients": [
        {"amount": "1 tablespoon", "item": "creamy peanut butter"},
        {"amount": "1 teaspoon", "item": "honey"},
        {"amount": "half", "item": "a banana"},
        {"amount": "a pinch", "item": "of flaky sea salt"},
    ],
    # Three steps, in the order they happen at the counter.
    "steps": [
        "Toast the bread golden at the edges, soft inside.",
        "Spread the peanut butter thick while the toast is hot, "
        "so it melts into the crumb.",
        "Lay thin banana slices in one row, drizzle the honey in a "
        "zigzag, finish with the salt -- it makes the sweet taste sweeter.",
    ],
    "closing": (
        "Eat it standing in the dark, over the sink. "
        "No plate, no crumbs, no going back to bed hungry."
    ),
}

# Contest limits for the entry text.
MIN_CHARS = 1
MAX_CHARS = 600
MAX_INGREDIENTS = 4


def format_ingredient(entry):
    """Render one ingredient as 'amount item', e.g. '1 teaspoon honey'."""
    return "{} {}".format(entry["amount"], entry["item"])


def opening_paragraph(recipe):
    """First paragraph: the hour, the hunger, and the dish name."""
    return "{} {} Make the {}.".format(
        recipe["clock"], recipe["hook"], recipe["name"]
    )


def bread_paragraph(recipe):
    """Second paragraph: the single slice plus the ingredient list."""
    bread = recipe["bread"]
    if bread["slices"] == 1:
        bread_text = "One slice of {}".format(bread["kind"])
    else:
        bread_text = "{} slices of {}".format(bread["slices"], bread["kind"])
    pantry = ", ".join(format_ingredient(i) for i in recipe["ingredients"])
    return "{}. Four pantry friends: {}.".format(bread_text, pantry)


def steps_paragraph(recipe):
    """Third paragraph: the cooking steps, in order, as sentences."""
    return " ".join(recipe["steps"])


def build_entry(recipe):
    """Assemble the four paragraphs, separated by a blank line each."""
    paragraphs = [
        opening_paragraph(recipe),
        bread_paragraph(recipe),
        steps_paragraph(recipe),
        recipe["closing"],
    ]
    return "\n\n".join(paragraphs)


def count_slices(recipe):
    """How many slices of bread the recipe uses (must be exactly 1)."""
    return recipe["bread"]["slices"]


def count_ingredients(recipe):
    """How many ingredients the recipe uses (must be at most 4)."""
    return len(recipe["ingredients"])


def validate(entry, recipe):
    """Raise ValueError if the assembled entry breaks a contest rule."""
    length = len(entry)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            "entry is {} chars, outside {}-{} range".format(
                length, MIN_CHARS, MAX_CHARS
            )
        )
    if count_slices(recipe) != 1:
        raise ValueError(
            "expected exactly 1 slice of bread, got {}".format(
                count_slices(recipe)
            )
        )
    if count_ingredients(recipe) > MAX_INGREDIENTS:
        raise ValueError(
            "too many ingredients: {} > {}".format(
                count_ingredients(recipe), MAX_INGREDIENTS
            )
        )
    # Every step must survive the assembly -- a dropped step means a
    # dropped instruction, and the recipe would stop making sense.
    for step in recipe["steps"]:
        if step not in entry:
            raise ValueError("missing step in entry: {!r}".format(step))
    # Every ingredient must appear in the text too, not just in the data:
    # an ingredient counted in the list but missing from the prose would
    # leave the reader guessing what to spread on the toast.
    for ingredient in recipe["ingredients"]:
        if ingredient["item"] not in entry:
            raise ValueError(
                "missing ingredient in entry: {!r}".format(ingredient["item"])
            )
    # The entry is four paragraphs: opening, bread, steps, closing.
    if len(entry.split("\n\n")) != 4:
        raise ValueError("entry must have exactly 4 paragraphs")
    # The dish name has to appear, otherwise the entry is anonymous.
    if recipe["name"] not in entry:
        raise ValueError("dish name missing from entry")


def write_entry(entry):
    """Write the entry to /output/entry.txt, falling back to ./entry.txt."""
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    return path


def main():
    entry = build_entry(RECIPE)
    validate(entry, RECIPE)
    path = write_entry(entry)
    print("wrote {} ({} chars)".format(path, len(entry)))
    print("slices: {}".format(count_slices(RECIPE)))
    print("ingredients: {}".format(count_ingredients(RECIPE)))
    print("steps: {}".format(len(RECIPE["steps"])))


if __name__ == "__main__":
    main()
