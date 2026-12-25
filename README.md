# allergen-refusal-bot

Why a restaurant ordering bot will not confirm a dish. Demo data only: this is a teaching example, not a real allergen check.

## Run it (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe bot.py
.\.venv\Scripts\python.exe -m pytest -q
```

Mac and Linux: use `.venv/bin/python`.

## What to look for

`menu.py` says the salad's tree nut check found nothing, but it is 45 days old. A check 30 days old or more counts as unknown, so the bot says it cannot confirm and flags a staff hand-off.
