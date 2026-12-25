"""Ask about the salad. No AI writes the answer: code does.

Run: python bot.py
     python bot.py "Is there milk in the salad?"
"""
import sys
from datetime import date

from allergen import allergen_answer
from allergen_words import allergens_mentioned
from menu import dish_details


def reply(message: str, today: date) -> dict:
    asked = allergens_mentioned(message)
    return allergen_answer(dish_details(today), asked)


if __name__ == "__main__":
    said = " ".join(sys.argv[1:]) or (
        "I have a tree nut allergy. Is the Garden Salad ok for me?"
    )
    answer = reply(said, date.today())
    print(f"you> {said}")
    print(f"bot> {answer['text']}")
    if answer["handoff"]:
        print("     [staff hand-off flagged]")
