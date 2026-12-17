# Expense Tracker

A Python app for tracking everyday spending in Indian rupees. Log a purchase, check your total, or see how much you spent in each category. SQLite saves your records locally so you can close the app and pick up where you left off.

## Quick start

Install Python 3 and open a terminal in the folder containing `expenset.py`. The terminal app uses the Python standard library, so there are no packages to install with pip.

```bash
python expenset.py
```

On Windows, try `py expenset.py` if the `python` command is unavailable.

## Try it with sample expenses

Choose **Add Expense** from the menu and enter each row separately. Type the amount as a number without the ₹ symbol. The app records today's date automatically.

| Amount (₹) | Category | Description |
| ---: | --- | --- |
| 60 | Food | Breakfast |
| 40 | Travel | Auto fare |
| 120 | Food | Lunch |

With an empty database, **Show Total** should now show ₹220. **Category Summary** should show ₹180 for Food and ₹40 for Travel. Use consistent spelling and capitalisation so entries like `Food` and `food` stay together.

To correct a purchase, choose **View Expenses** and find its ID. Use that ID with **Edit Expense** to update the amount, category and description. **Delete Expense** removes the selected record, so double-check the ID first.

## Monthly reports

Choose **Monthly Report** and enter a month in `MM-YYYY` format. For example, `09-2026` selects September 2026. The report matches the month and year against dates stored as `DD-MM-YYYY`. Older entries without a date still count toward the overall total but are skipped in monthly reports.

## Local data and privacy

The app uses `expenses.db`. When the database path is relative, SQLite looks in the folder where you launch the program. If the list unexpectedly appears empty, check which folder you opened before entering your purchases again.

Keep personal records out of Git by adding these patterns to `.gitignore` before staging files.

```gitignore
expenses.db
expenses.db-*
expenses_export.csv
__pycache__/
```

These rules apply to untracked files. They do not remove data from existing commits.
