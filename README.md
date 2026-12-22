# BlockFinance — Blockchain in Finance Project

A beginner-friendly Python Flask project that demonstrates how a blockchain-style ledger can record financial transactions and verify ledger integrity.

## Features
- Add sender, receiver, amount, and transaction reference.
- Store transaction history in SQLite.
- Create a linked block for each new transaction.
- Calculate SHA-256 hashes and link each block to the previous block.
- Verify the chain for unexpected changes.
- Responsive dashboard and blockchain explorer.

## Requirements
- Python 3.9+
- pip

## Run on Windows
1. Extract the ZIP file.
2. Open a terminal in the extracted `blockchain_finance_project` folder.
3. Create a virtual environment (recommended):
   `python -m venv venv`
4. Activate it:
   `venv\\Scripts\\activate`
5. Install dependencies:
   `pip install -r requirements.txt`
6. Start the application:
   `python app.py`
7. Open `http://127.0.0.1:5000` in your browser.

## Run on macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```
Then visit `http://127.0.0.1:5000`.

## Project structure
```text
blockchain_finance_project/
├── app.py
├── blockchain.py
├── database.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## How it works
1. A user submits a transaction through the dashboard.
2. The transaction is saved in the SQLite database.
3. A block is created containing the transaction and timestamp.
4. The block stores the previous block's hash.
5. SHA-256 generates a hash for the new block.
6. The Verify Blockchain action checks each block's hash and previous-hash link.

## Important limitations
This is an academic demonstration, not a production financial platform. The in-memory chain resets when the server restarts, while transaction records remain in SQLite. It has no wallet integration, consensus network, digital signatures, banking integration, or real-money transfer functionality. Do not enter real personal or banking information.
