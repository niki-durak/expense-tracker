from flask import Flask, render_template, request, redirect, url_for
import tracker
import storage

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    expenses = storage.get_expenses()
    t = tracker.total(expenses)
    if request.method == "POST":
        category = request.form["category"]
        amount = request.form["amount"]
        if len(category) != 0 and len(amount) != 0:
            storage.insert_expense(category, float(amount))
            return redirect("/")
    tbc = tracker.total_by_category(expenses)
    return render_template("tracker.html", items=expenses, total=t, total_by_category=tbc)

@app.route("/delete", methods=["POST"])
def delete():
    expenses = storage.get_expenses()
    id = int(request.form["expense_id"])
    storage.remove_expense(id)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)