from pathlib import Path

PANCAKE_LINE = (
    "Whisk 180g flour, 2 tsp baking powder, 1/2 tsp soda, 1 Tbsp sugar, "
    "1/2 tsp salt, 240ml buttermilk, 1 egg, 30g butter; rest 10 min, "
    "ladle unpressed on 180C pan, flip when bubbles hold."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(PANCAKE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
