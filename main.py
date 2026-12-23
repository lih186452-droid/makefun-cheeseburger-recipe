"""Check the burger recipe's character limit and write the contest entry as UTF-8."""

from pathlib import Path

MAX_RECIPE_CHARS = 160

recipe = "Toast bun golden. Salt thin 45g beef patty. Sear ~60s/side to 160°F. Melt American cheese. +2 dill pickle slices, 1tsp diced onion, 1tsp ketchup, ½ tsp mustard."
assert len(recipe) <= MAX_RECIPE_CHARS

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(recipe + "\n", encoding="utf-8")
