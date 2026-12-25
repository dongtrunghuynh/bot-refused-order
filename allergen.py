"""Allergen wording. Code writes these sentences, never the AI.

Allergens with the same result share one sentence. Anything that
is not a known status gets the "ask staff" line and sets
handoff = True. The bot never says a dish is "safe".
"""
LABELS = {
    "peanut": "peanuts", "tree_nut": "tree nuts", "milk": "milk",
    "egg": "egg", "soy": "soy", "gluten": "gluten", "fish": "fish",
    "crustacean": "crustaceans", "mollusc": "molluscs",
    "sesame": "sesame", "lupin": "lupin", "sulphites": "sulphites",
}

LINES = {
    "contains": "{dish} contains {a}.",
    "may_contain": (
        "{dish} may contain {a} (cross-contact is possible)."
    ),
    "not_listed": (
        "Our records do not list {a} in {dish}. "
        "Please confirm with staff before ordering."
    ),
    "unknown": "We can't confirm {a} for {dish}. Please ask staff.",
}
JOINERS = {
    "contains": "and", "may_contain": "or",
    "not_listed": "or", "unknown": "or",
}
KNOWN = ("contains", "may_contain", "not_listed")


def join_labels(labels: list[str], word: str) -> str:
    """['a'] -> 'a'   ['a', 'b', 'c'] -> 'a, b or c'"""
    if len(labels) == 1:
        return labels[0]
    return f"{', '.join(labels[:-1])} {word} {labels[-1]}"


def allergen_answer(details: dict, asked: list[str]) -> dict:
    """One fixed sentence for each result, not for each allergen.

    Returns {"text": str, "handoff": bool}. handoff is True when
    any allergen is unknown or not one of the 12 we track.
    """
    groups: dict[str, list[str]] = {}  # status -> labels
    handoff = False
    for key in dict.fromkeys(asked):  # drops repeats, keeps order
        status = details["allergens"].get(key, "unknown")
        if status not in KNOWN:
            status = "unknown"
            handoff = True
        label = LABELS.get(key, key.replace("_", " "))
        groups.setdefault(status, []).append(label)

    lines = [
        LINES[status].format(
            dish=details["name"],
            a=join_labels(labels, JOINERS[status]),
        )
        for status, labels in groups.items()
    ]
    if not lines:
        lines.append("Which allergen should I check? Staff can help.")
        handoff = True
    return {"text": " ".join(lines), "handoff": handoff}


