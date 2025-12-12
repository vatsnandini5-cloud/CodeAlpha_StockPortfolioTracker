# CodeAlpha Internship  
## Task 2: Stock Portfolio Tracker

This project is completed as part of the **CodeAlpha Python Development Internship**.

The Stock Portfolio Tracker allows users to enter stock tickers and quantities, calculates total investment value using a hardcoded price dictionary, and optionally saves the summary into a CSV file.

---

## Features
- User inputs stock ticker and quantity.
- Hardcoded stock price dictionary.
- Automatic calculation of:
  - Per-stock value (price × quantity)
  - Total portfolio investment
- Handles unknown tickers by allowing manual price input.
- Option to save results to `portfolio.csv`.
- Simple console-based program (no GUI, no API).

---

## How to Run

### 1. Clone or download the repository
git clone https://github.com/vatsnandini5-cloud/CodeAlpha_StockPortfolioTracker

shell
Copy code

### 2. Run the script
python stock_tracker.py

yaml
Copy code

---

## Example Input/Output

### Input
Enter ticker (press Enter to stop): AAPL
Quantity: 2
Enter ticker (press Enter to stop): TSLA
Quantity: 1
Enter ticker (press Enter to stop):

shell
Copy code

### Output
AAPL | Qty: 2 | Price: 180.00 | Value: 360.00
TSLA | Qty: 1 | Price: 250.00 | Value: 250.00
TOTAL INVESTMENT: 610.00

yaml
Copy code

---

## CSV Output Example
Ticker,Quantity,Price,Value
AAPL,2,180,360
TSLA,1,250,250
, ,TOTAL,610

yaml
Copy code

---

## Technologies Used
- Python 3
- CSV file handling
- Dictionary data structure
- Input/output operations

---

## Internship Requirement Checklist
- [x] Task Completed
- [x] Code uploaded to GitHub
- [x] Video explanation ready for LinkedIn
- [x] Ready for submission in CodeAlpha form

---

Feel free to fork or improve this script.
