## Assignment 3 • Organise the code into functions (8%)

**What you’re supposed to do**

Move the menu into show_menu(), the four actions into add_income(), add_expense(), list_transactions() and show_summary(), and the loop into main(). Document each function. Return the choice to main() and keep the same behaviour.

**How it works**

Trace choice = show_menu(). Without return, choice becomes None and no numbered branch matches.

**Try it** — From the extracted BudgetTracker folder run `python A3/main.py`.

Repeat A2. Explain which function runs for 3 and why the menu returns.

**Suggested commit sequence**

Extract show_menu → Separate action functions → Move loop into main

