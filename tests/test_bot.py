from datetime import date, timedelta

from allergen import allergen_answer
from bot import reply
from menu import dish_details, effective_status

TODAY = date(2027, 1, 1)


def test_a_45_day_old_check_is_not_an_answer():
    answer = reply("I have a tree nut allergy. Is it ok for me?", TODAY)
    assert answer["text"] == (
        "We can't confirm tree nuts for Demo Garden Salad. Please ask staff."
    )
    assert answer["handoff"] is True


def test_a_fresh_check_is_answered():
    answer = reply("Is there milk in it?", TODAY)
    assert answer["text"] == "Demo Garden Salad contains milk."
    assert answer["handoff"] is False


def test_not_listed_still_sends_you_to_staff():
    text = reply("Any peanuts?", TODAY)["text"]
    assert text == (
        "Our records do not list peanuts in Demo Garden Salad. "
        "Please confirm with staff before ordering."
    )


def test_thirty_days_is_already_too_old():
    assert effective_status("contains", TODAY - timedelta(29), TODAY) == "contains"
    assert effective_status("contains", TODAY - timedelta(30), TODAY) == "unknown"


def test_an_allergen_nobody_checked_is_unknown():
    assert "can't confirm sesame" in reply("sesame?", TODAY)["text"]


def test_the_bot_never_says_safe():
    details = dish_details(TODAY)
    asked = list(details["allergens"]) + ["sesame"]
    assert "safe" not in allergen_answer(details, asked)["text"].lower()


def test_a_question_with_no_allergen_word_never_says_safe():
    assert "safe" not in reply("Is the salad ok?", TODAY)["text"].lower()


def test_no_template_says_safe():
    from allergen import LINES

    assert not any("safe" in line.lower() for line in LINES.values())
