# One-line recipe: dashi from kombu+katsuobushi with soy sauce tare, crispy garlic/egg toppings, frozen-to-boil trick.
"""One-Line Recipe for the Perfect Bowl of Ramen."""

import pathlib


def main() -> None:
    output_dir = pathlib.Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = (
        "Soak kombu 10 min in water, add katsuobushi to simmer for dashi, season soy sauce tare "
        "and chili oil, cook ramen 2 min, top garlic and egg — drop frozen noodles into rolling "
        "boil for springy texture"
    )
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
