"""Write the iced matcha latte recipe to /output/entry.txt."""

from pathlib import Path

RECIPE = """Perfect Iced Matcha Latte
4g ceremonial matcha
60g water at 75°C
180g cold whole milk
10g honey
120g ice
1. Sift matcha into a bowl, add water, whisk fast in an M motion 20-30 seconds until frothy and smooth.
2. Stir honey into milk in a tall glass; add ice.
3. Pour matcha slowly over the ice to layer it on top. Stir before drinking.
Tip: Use 75°C water, never boiling, to avoid bitterness; 1:15 matcha-to-water makes a strong, smooth concentrate.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 500, "entry must be 1-500 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
