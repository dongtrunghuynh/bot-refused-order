"""One synthetic dish and the 30-day rule. Demo data, not a real kitchen.

The full bot keeps this rule in a database view. It is Python here so
the demo needs no database.
"""
from datetime import date, timedelta

MAX_AGE_DAYS = 30

# allergen: (what was recorded, how many days ago someone checked it)
CHECKS = {
    "peanut": ("not_listed", 5),
    "tree_nut": ("not_listed", 45),
    "milk": ("contains", 5),
}


def effective_status(status: str, checked_on: date, today: date) -> str:
    """A check that is too old counts as 'unknown'."""
    fresh = today - checked_on < timedelta(days=MAX_AGE_DAYS)
    return status if fresh else "unknown"


def dish_details(today: date) -> dict:
    return {
        "name": "Demo Garden Salad",
        "allergens": {
            allergen: effective_status(
                status, today - timedelta(days=age), today
            )
            for allergen, (status, age) in CHECKS.items()
        },
    }
