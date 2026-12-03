import os
from pathlib import Path


ENTRY_TEXT = "Classic Soft Omelette (1 serving) — 3 eggs, 15g butter, 1 tbsp milk, 30g grated Gruyère, salt, pepper, chives. 1) Whisk eggs, milk, salt 30s until just combined; a little air here keeps it fluffy. 2) Melt butter in a 20cm nonstick pan on medium-low until foaming, ~1 min. 3) Pour in eggs; stir gently with a spatula 60-90s, shaking the pan, so soft curds form. 4) While top is still glossy and wet, add cheese, fold in thirds, slide onto a warm plate. Total ~4 min. Variations: A) Add 40g sautéed mushrooms and spinach before folding. B) Swap Gruyère for 2 tbsp crumbled feta and diced tomato. Tips: 1) Room-temperature eggs cook evenly. 2) Low heat and pulling while wet is why it stays golden, never rubbery. 3) Foaming, not browned, butter is your cue."


def main() -> None:
    """Write the fixed entry text to the output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
