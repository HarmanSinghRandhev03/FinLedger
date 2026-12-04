# FinLedger

A command-line personal finance management application built in Python. FinLedger tracks both incoming funds and outgoing expenses with persistent JSON storage, automated timestamping, and unified CSV report generation for external data analysis.

---

## Key Features

* **Expense & Income Tracking:** Record transactions with custom labels, monetary amounts, and input validation.
* **Automated Timestamping:** Automatically logs exact transaction dates and times using Python's `datetime` module.
* **Persistent JSON Storage:** Organizes and appends historical financial records cleanly inside a dedicated `My_Finance/` directory (`spendings.json` and `recieved.json`), loading past sessions automatically on startup.
* **Unified CSV Reporting:** Consolidates separate income and expense logs into a single structured dataset (`finance_report.csv`) tagged by transaction type (`Income` vs. `Expense`), ready for analysis in Excel, SQL, or Power BI.

---

## Project Structure

```text
FinLedger/
├── main.py                  # Core CLI application and data pipeline logic
├── README.md                # Project documentation
└── My_Finance/              # Auto-generated directory for persistent data
    ├── spendings.json       # Historical expense records
    ├── recieved.json        # Historical income records
    └── finance_report.csv   # Consolidated CSV export
```

---

## Tech Stack

* **Language:** Python 3.x
* **Standard Libraries:** `json`, `csv`, `os`, `datetime`, `sys`

---

## Getting Started

### Prerequisites
Ensure you have **Python 3.x** installed on your system. No external third-party packages are required.

### Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/HarmanSinghRandhev03/FinLedger.git
   cd FinLedger
   ```

2. **Run the application:**
   ```bash
   python main.py
   ```

3. **Follow the interactive menu:**
   * `1` — Add a spent amount (Expense)
   * `2` — View recorded expenses
   * `3` — Add a received amount (Income)
   * `4` — View recorded incomes
   * `5` — Export unified financial report to CSV
   * `6` — Exit the application

---

## Roadmap

* **Monthly Financial Summary & Net Balance:** Calculate total monthly expenses and total monthly income for any selected month, displaying the remaining net balance and profit/loss status.
* **Object-Oriented Refactoring:** Restructure the procedural codebase into modular classes and objects for cleaner scalability.
* **SQL Database Integration:** Migrate persistent storage from local JSON files to a relational SQL database for structured querying.
* **Web Interface:** Build a browser-based frontend to visualize transactions, monthly summaries, and financial trends interactively.
