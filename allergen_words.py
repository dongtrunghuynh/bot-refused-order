"""Which allergens does a customer's message mention? No AI.

A table: the words people type -> our 12 allergen codes.
An extra answer is fine. A missed allergen is not.
"""
import re

# Each word may end in "s" or "es". "butter", "cheese" and "cream"
# are left out: people type them when they are just ordering.
WORDS: dict[str, tuple[str, ...]] = {
    "peanut": ("peanut", "groundnut"),
    "tree_nut": (
        "tree[ -]?nut", "almond", "cashew", "walnut", "pecan",
        "pistachio", "hazelnut", "macadamia",
    ),
    "milk": ("milk", "dairy", "lactose"),
    "egg": ("egg", "mayo", "mayonnaise"),
    "soy": ("soy", "soya", "tofu", "edamame"),
    "gluten": ("gluten", "coeliac", "celiac", "wheat"),
    "fish": ("fish", "salmon", "tuna", "anchovy", "anchovies"),
    "crustacean": ("crustacean", "prawn", "shrimp", "crab"),
    "mollusc": (
        "mollusc", "mollusk", "oyster", "mussel", "squid", "scallop",
    ),
    "sesame": ("sesame", "tahini"),
    "lupin": ("lupin",),
    "sulphites": ("sulphite", "sulfite"),
}

# One word that means several allergens.
GROUPS: dict[str, tuple[str, ...]] = {
    # "nut" alone. Not the end of "tree nut", which is tree nuts only.
    r"(?<!tree )(?<!tree-)nut": ("peanut", "tree_nut"),
    "shellfish": ("crustacean", "mollusc"),
    "seafood": ("fish", "crustacean", "mollusc"),
}


def _pattern(fragments) -> re.Pattern:
    words = "|".join(fragments)
    return re.compile(rf"\b(?:{words})(?:s|es)?\b", re.IGNORECASE)


_PATTERNS = [(_pattern(w), (key,)) for key, w in WORDS.items()]
_PATTERNS += [(_pattern((w,)), keys) for w, keys in GROUPS.items()]


def allergens_mentioned(text: str) -> list[str]:
    """Allergen codes in the text: no repeats, in table order."""
    found = {
        key
        for pattern, keys in _PATTERNS
        if pattern.search(text)
        for key in keys
    }
    return [key for key in WORDS if key in found]


