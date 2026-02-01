from typing import Iterable

# Animals that have exactly four legs
FOUR_LEGGED = {"lion", "deer", "elephant", "horse", "dog", "cat"}

def count_four_legged(animals: Iterable[str]) -> int:
    """
    Count how many animals have exactly four legs.
    Normalizes by trimming whitespace and lowercasing.
    Ignores non-string values.
    """
    if animals is None:
        raise TypeError("animals cannot be None")

    count = 0
    for animal in animals:
        if not isinstance(animal, str):
            continue

        normalized = animal.strip().lower()
        if normalized in FOUR_LEGGED:
            count += 1

    return count
