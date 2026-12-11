# pantry.py
from supplier import fetch_stock


def can_bake(recipe: dict[str, int]) -> bool:
    stock = fetch_stock()
    return all(stock.get(item, 0) >= need for item, need in recipe.items())
