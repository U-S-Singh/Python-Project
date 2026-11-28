# Personal Expense & Budget Manager (PS No. 30)

Console project for **Programming Fundamentals and Logic Building Using Python**
Rungta International Skills University – School of Computer Science and Engineering

**Student:** [Uma Shankar Singh] | **REF No.:** [RU-26-02169] | **Guide:** [Ashutosh Banerjee]

## About
A beginner-friendly Python program that stores expenses in a CSV file, lets the user set a
monthly budget, shows category-wise spending and warns when the budget is almost used or exceeded.

**Concepts used:** Functions, Dictionaries, CSV, Pandas (`groupby()`), input validation.

## Features
1. **Set budget** – saves the monthly budget
2. **Add expense** – date (YYYY-MM-DD), category, amount → saved in `expenses.csv`
3. **Category summary** – spending per category
4. **Report** – total spent, remaining budget, percentage used
- Warning at **80%** of the budget, `Budget exceeded` above **100%**
- Invalid amount (not a positive number) and invalid date are rejected

## How to run
```bash
pip install -r requirements.txt
python expense_manager.py
```

## Run the test cases
```bash
python test_cases.py
```
Expected: `5/5 test cases passed`

## Sample (Test Case 4)
```
Budget: 5000 | Food 1500, Travel 1000, Food 1700
Food 3200 | Travel 1000
Total spent 4200 | Remaining 800
Warning: 84.00% of the budget used.
```

## Project files
| File | Description |
|---|---|
| `expense_manager.py` | Main program |
| `test_cases.py` | Runs the 4 test cases automatically |
| `docs/` | Project report (.docx), presentation (.pptx), screenshots and flowcharts |
| `expenses.csv`, `budget.txt` | Created automatically when the program runs |
