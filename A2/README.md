## Assignment 2 • Make the menu interactive (8%)

**What you’re supposed to do**

Read a choice with input(). Trim spaces with strip(). Use if, elif and else. Show a coming-soon message for 1–4, repeat after invalid input and exit on 0.

**How it works**

input() returns text, so compare with "1". The welcome goes before the loop so it appears once.

**Try it** — From the extracted BudgetTracker folder run `python A2/main.py`.

Try 9, a blank line, then  2  with spaces. Expect two errors and the expense message. Try 1, 3, 4 and 0.

**Suggested commit sequence**

Read menu choice → Handle each choice → Repeat menu and validate input

