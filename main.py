"""Save the Oversalted Soup.

Writes one rescue plan for a full, far-too-salty pot of vegetable soup to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, default /output).

The plan is built on one cooking fact: dilution is the only way to truly
cut salt. Acid, sugar and fat only mask it, and a potato simmered in the
pot removes little salt unless it is thrown away. So the plan ladles a
measured share of the salty soup out (frozen as stock, not wasted),
replaces it with the same volume of unsalted staples, simmers briefly,
tastes, swaps a little more only if needed, and finishes with a small
measured mask of lemon, sugar and butter.
"""

import os

# Each step is (instruction, minutes it takes, time stated in the text?).
# The minutes add up to 19, inside the twenty minutes before guests arrive.
STEPS = [
    (
        "Kettle on. Ladle 1.5 litres from the 4-litre pot into a tub; "
        "freeze as salty stock, not waste.",
        2,
        False,
    ),
    (
        "Add 500ml boiling water, 400g unsalted tomatoes, 400g tin beans "
        "drained, rinsed, 2 potatoes and 2 carrots in 1cm dice, "
        "1 teaspoon dried herbs.",
        3,
        False,
    ),
    ("Simmer 10 minutes; 150g frozen peas in for the last 3.", 10, True),
    (
        "Taste cooled spoonful: still salty, swap 500ml soup for boiling "
        "water. Stir in 2 teaspoons lemon juice, 1/2 teaspoon sugar, "
        "25g butter.",
        2,
        False,
    ),
    ("Rest 2 minutes; serve with unsalted bread.", 2, True),
]

WHY_LINE = (
    "Why: only dilution cuts salt: salty soup out, unsalted food in, "
    "down over a third; lemon, sugar and fat soften the rest."
)

MAX_WORDS = 120
MAX_CHARS = 780


def build_plan():
    """Assemble the numbered steps and the closing why-line."""
    lines = []
    for number, (instruction, minutes, time_in_text) in enumerate(STEPS, start=1):
        if time_in_text:
            lines.append(f"{number}. {instruction}")
        else:
            lines.append(f"{number}. {instruction} ({minutes} minutes)")
    lines.append(WHY_LINE)
    return "\n".join(lines)


def check_plan(plan):
    """Fail loudly if the plan breaks the competition limits."""
    words = len(plan.split())
    chars = len(plan)
    assert 1 <= chars <= MAX_CHARS, f"entry is {chars} chars, gate is 1-{MAX_CHARS}"
    assert words <= MAX_WORDS, f"entry is {words} words, limit is {MAX_WORDS}"
    total_minutes = sum(minutes for _, minutes, _ in STEPS)
    assert total_minutes <= 20, f"plan takes {total_minutes} minutes, guests in 20"
    assert plan.splitlines()[-1].startswith("Why:"), "must end with the why-line"
    return words, chars


def main():
    plan = build_plan()
    words, chars = check_plan(plan)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(plan)
    print(f"wrote {entry_path}: {words} words, {chars} chars")


if __name__ == "__main__":
    main()
