# Personal Finance Dashboard

## Description

Personal Finance Dashboard is a command-line application for tracking
bank accounts, recording transactions, and generating monthly income
and expense reports. It's built for individuals who want a simple,
local, no-account-required way to see where their money is going
without handing financial data to a third-party service. The
application solves the problem of scattered, unreconciled personal
finance tracking by giving you a single place to log transactions
against real account types — checking, savings, and credit — and
see accurate monthly summaries generated from that data.

## Architecture

The application is built around four core domain classes:

- **`Account`** — the base class for a financial account (name, type,
  balance), with `CreditAccount` and `SavingsAccount` as specialized
  subclasses (credit accounts permit a negative balance up to a
  credit limit; savings accounts accrue interest).
- **`Transaction`** — an immutable record of a single monetary
  movement: amount, date, category, the account it belongs to, and
  an optional description.
- **`Category`** — an immutable, hashable classification (e.g.
  "Groceries", "Salary") tagged as income or expense.
- **`Dashboard`** — the controller that owns all three collections,
  drives the interactive CLI menu, and coordinates loading/saving.

Data persists to disk as `data/accounts.json`, `data/categories.json`,
and `data/transactions.csv`. All custom errors inherit from a single
`DashboardError` base class (`ValidationError`, `AccountError`,
`FileLoadError`, `FileSaveError`), so the CLI loop can catch failures
broadly without crashing.

## Setup

1. Clone the repository:

git clone https://github.com/<your-username>/personal-finance-dashboard.git
cd personal-finance-dashboard

2. Create and activate a virtual environment:

python -m venv venv
source venv/bin/activate # on Windows: venv\Scripts\activate

3. Install dependencies:

pip install -r requirements.txt

4. Run the application:

python main.py

## Usage

On launch, the Dashboard presents a menu:
Add Account
Deposit
Withdraw
Add Transaction
Add Category
View Summary
Monthly Report
Exit

Start by adding at least one account and a few categories (e.g.
"Salary" as income, "Groceries" and "Rent" as expense), then log
transactions against them. Use **Monthly Report** to see income,
expenses, and net totals broken down by calendar month. Data is
saved automatically when you choose **Exit**, and reloaded
automatically the next time you launch the app.

## Project Structure

personal-finance-dashboard/
├── main.py Entry point; launches Dashboard.run()
├── requirements.txt Pinned direct/transitive dependencies
├── utils.py Standalone function/decorator practice module (not used by the app)
├── transaction_utils.py Standalone higher-order-function practice module (not used by the app)
├── dashboard_functions.py Standalone decorator-stacking practice module (not used by the app)
├── dashboard/
│ ├── init.py Package public interface and exports
│ ├── exceptions.py DashboardError hierarchy (ValidationError, AccountError, FileLoadError, FileSaveError)
│ ├── base_account.py BaseAccount(ABC) — the required interface for all account types
│ ├── account.py Account — base account class
│ ├── credit_account.py CreditAccount — permits negative balance up to a credit limit
│ ├── savings_account.py SavingsAccount — accrues interest
│ ├── transaction.py Transaction — immutable transaction record
│ ├── category.py Category — frozen dataclass for income/expense classification
│ ├── validators.py Boundary validators for CLI input and file loading
│ ├── persistence.py CSV/JSON load/save functions
│ ├── logging_config.py get_logger() factory (rotating file + console handlers)
│ └── dashboard.py Dashboard — controller class and CLI loop
├── tests/
│ ├── init.py
│ ├── test_account.py
│ ├── test_credit_account.py
│ ├── test_transaction.py
│ ├── test_category.py
│ └── test_dashboard.py
├── scripts/ Dev tools (profiling, benchmarks) — not part of the shipped app
│ ├── profile_before.txt
│ └── profile_after.txt
└── data/ Created at runtime; holds accounts.json, categories.json, transactions.csv

## License / Intended Use

This project was built as a portfolio and coursework project for
educational purposes. Feel free to fork, adapt, or extend it for
your own learning.
Merge Instructions (no code changes — process only)
git checkout feature/final-assembly
git add scripts/assembly_log.txt scripts/refactor_log.txt README.md
git commit -m "docs: add assembly log, refactor log, and README"
git push origin feature/final-assembly

Open a pull request on GitHub from feature/final-assembly into main. Suggested PR description:

This PR contains the final assembly and polish pass for the Personal Finance Dashboard. It includes the full verification sequence (py_compile, unit tests, flake8) documented in scripts/assembly_log.txt, a code review pass across the dashboard/ package documented in scripts/refactor_log.txt, and a complete project README covering description, architecture, setup, usage, structure, and license. All 21 unit tests pass and flake8 reports zero errors on both dashboard/ and tests/. This closes out the 22-lesson build of the Personal Finance Dashboard.

After merging, verify on GitHub that main shows the rendered README, the full dashboard/ package, tests/, and scripts/profile_before.txt/profile_after.txt.
