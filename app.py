from flask import Flask, render_template, request, redirect, url_for, flash
from blockchain import Blockchain
from database import init_db, add_transaction, get_transactions

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
chain = Blockchain()

@app.route("/")
def index():
    transactions = get_transactions()
    return render_template("index.html", transactions=transactions,
                           blocks=chain.chain, valid=chain.is_valid())

@app.route("/add", methods=["POST"])
def add():
    sender = request.form.get("sender", "").strip()
    receiver = request.form.get("receiver", "").strip()
    amount_text = request.form.get("amount", "").strip()
    reference = request.form.get("reference", "").strip()

    try:
        amount = float(amount_text)
        if not sender or not receiver or amount <= 0:
            raise ValueError
    except ValueError:
        flash("Enter valid sender, receiver, and a positive amount.", "error")
        return redirect(url_for("index"))

    record = add_transaction(sender, receiver, amount, reference)
    chain.add_block(record)
    flash("Transaction recorded and added to the demo blockchain.", "success")
    return redirect(url_for("index"))

@app.route("/verify")
def verify():
    flash("Blockchain integrity: " + ("VALID" if chain.is_valid() else "INVALID"),
          "success" if chain.is_valid() else "error")
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
