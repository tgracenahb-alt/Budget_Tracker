## Assignment 5 • Move from dictionaries to classes (9%)

**What you’re supposed to do**

Define Transaction with date, amount, category, description and type. Give BudgetTracker its own list and methods add_transaction(), list_transactions() and show_summary(). Pass objects to the tracker. Preserve validation and menu behaviour.

**How it works**

Compare item["amount"] in A4 with item.amount in A5. Each tracker owns its own list because __init__ runs for each new instance.

**Try it** — From the extracted BudgetTracker folder run `python A5/main.py`.

Repeat A4. Add another expense of Rs 4000. Verify balance Rs -500. Explain why the expense amount itself stays positive.

**Suggested commit sequence**

Create Transaction → Move operations to BudgetTracker → Connect menu to objects

Practice choices: use YYYY-MM-DD, nonempty text and positive rupee amounts below 10^15 with at most two decimal places. Records stay in memory until exit.

