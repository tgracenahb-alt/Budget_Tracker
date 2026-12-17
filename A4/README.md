## Assignment 4 • Store and summarise transactions (8%)

**What you’re supposed to do**

Create one list in main(). For options 1 and 2, collect date, positive amount, category and description. Set type from the menu choice. Append a dictionary, loop over entries for option 3 and calculate income, expenses and balance for option 4. Handle an empty list.

**How it works**

The list lives outside the loop so earlier records survive the next choice. Both amounts are positive. The type tells the summary which total to increase.

**Try it** — From the extracted BudgetTracker folder run `python A4/main.py`.

Try 3 and 4 before adding data. Add Rs 5000 allowance and Rs 1500 food. List both, then verify balance Rs 3500. Try abc, 0 and -1 at the amount prompt before a valid entry.

**Suggested commit sequence**

Validate fields → Store and list dictionaries → Calculate totals

Practice choices: use YYYY-MM-DD, nonempty text and positive rupee amounts below 10^15 with at most two decimal places. Records stay in memory until exit.

