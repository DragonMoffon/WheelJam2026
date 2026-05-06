from pathlib import Path
from dataclasses import asdict
import json

from .brewing import Ingredient


def load_ingredients(path: Path | str) -> tuple[Ingredient, ...]:
    with open(path) as fp:
        data = json.load(fp)
    return tuple((Ingredient(**ingredient) for ingredient in data))


def dump_ingredients(ingredients: tuple[Ingredient, ...], path: Path | str):
    with open(path, "wt") as fp:
        json.dump(tuple(asdict(ingredient) for ingredient in ingredients), fp, indent=2)


def load_shop(self):
    pass


def dump_shop(self):
    pass
