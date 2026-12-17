## Assignment 6 • Use inheritance and filter transactions (9%)

**What you’re supposed to do**

Create Income and Expense subclasses. Use super().__init__() to set shared fields. Create the correct subclass for each entry. Add a filter by type, handle bad input, test every path and explain inheritance in README.md.

**How it works**

Income and Expense are kinds of Transaction. Each sets its own type so the caller cannot accidentally label income as an expense. Filtering builds a temporary list and leaves the totals unchanged.

**Try it** — From the extracted BudgetTracker folder run `python A6/main.py`.

Repeat A5. Choose 5 and try income, expense and an invalid type separately. Check for no matches with income only and an expense filter. Check 4 again to confirm totals are unchanged.

**Suggested commit sequence**

Create subclasses → Add type filter → Test edge cases and document inheritance

Practice choices: use YYYY-MM-DD, nonempty text and positive rupee amounts below 10^15 with at most two decimal places. Records stay in memory until exit.

