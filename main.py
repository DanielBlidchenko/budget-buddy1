from flask import Flask, render_template, request, session, redirect, url_for
from models import BudgetManager, IncomeEntry, ExpenseEntry

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = "class-notes-secret"

@app.template_filter("money")
def money(val):
    try:
        return f"${float(val):,.2f}"
    except:
        return val

def load_mgr():
    data = session.get("sesh_budget", {"incomes": [], "expenses": []})
    mgr = BudgetManager()
    for i in data["incomes"]:
        mgr.add_income(IncomeEntry(i.get("description",""), i.get("amount",0)))
    for e in data["expenses"]:
        mgr.add_expense(ExpenseEntry(e.get("description",""), e.get("amount",0)))
    return mgr

def save_mgr(mgr: BudgetManager):
    session["sesh_budget"] = {
        "incomes": [{"description": i.description, "amount": i.amount} for i in mgr.incomes],
        "expenses": [{"description": e.description, "amount": e.amount} for e in mgr.expenses]
    }

@app.route("/", methods=["GET", "POST"])
def index():
    mgr = load_mgr()
    if request.method == "POST":
        kind = request.form['kind']
        desc = request.form['description'].strip()
        amt = float(request.form['amount'])
        if amt < 0: amt = abs(amt)
        if kind == "income":
            mgr.add_income(IncomeEntry(desc, amt))
        elif kind == "expense":
            mgr.add_expense(ExpenseEntry(desc, amt))
        save_mgr(mgr)
        return redirect(url_for("summary"))
    return render_template("index.html")

@app.route("/summary")
def summary():
    mgr = load_mgr()
    total_income = mgr.get_total_income()
    total_expense = mgr.get_total_expense()
    net = mgr.get_net_total()
    status = "Under Budget" if net >= 0 else "Over Budget"
    return render_template("summary.html",
                           incomes=mgr.incomes,
                           expenses=mgr.expenses,
                           total_income=total_income,
                           total_expense=total_expense,
                           net=net,
                           status=status)

@app.route("/reset", methods=["POST"])
def reset():
    session.pop("sesh_budget", None)
    session.clear()
    return redirect(url_for("index"))

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)
