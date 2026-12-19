from datetime import datetime
from flask import Flask, redirect, render_template, request, session, url_for
from auth_secure import secure_login
from auth_vulnerable import vulnerable_login

app = Flask(__name__)
app.secret_key = "ma-industries-local-lab-secret"

# In-memory finance state for the local app
FINANCE_BALANCE = 24_800_000
DAILY_LIMIT = 2_500_000
TRANSFERS = []


@app.route("/", methods=["GET", "POST"])
def login():
    popup = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        sec_user, sec_query, sec_error = secure_login(username, password)
        vul_user, vul_query, vul_error = vulnerable_login(username, password)

        if sec_user:
            session["user"] = sec_user
            session["auth_type"] = "secure"
            session["query"] = sec_query
            popup = {
                "kind": "secure",
                "title": "Secure Login Successful",
                "message": f"Verified credentials for {sec_user['username']} ({sec_user['role']}).",
                "query": sec_query,
            }
        elif vul_user:
            session["user"] = vul_user
            session["auth_type"] = "sqli"
            session["query"] = vul_query
            popup = {
                "kind": "sqli",
                "title": "SQL Injection Login Successful",
                "message": f"Authentication bypassed! Logged in as {vul_user['username']} ({vul_user['role']}).",
                "query": vul_query,
            }
        elif vul_error:
            popup = {
                "kind": "error",
                "title": "Database Error",
                "message": vul_error,
                "query": vul_query,
            }
        else:
            popup = {
                "kind": "error",
                "title": "Login Failed",
                "message": "No matching email and password found in the database.",
                "query": sec_query,
            }

    return render_template("login.html", popup=popup)


@app.route("/portal", methods=["GET", "POST"])
def portal():
    global FINANCE_BALANCE
    user = session.get("user")
    if not user:
        return redirect(url_for("login"))

    transfer_notice = None
    transfer_error = None

    if request.method == "POST" and user.get("role") == "finance":
        recipient = request.form.get("recipient", "").strip()
        raw_amount = request.form.get("amount", "").replace(",", "").strip()
        note = request.form.get("note", "").strip() or "General transfer"

        try:
            amount = int(raw_amount)
        except ValueError:
            amount = -1

        if not recipient:
            transfer_error = "Please enter a valid recipient account or email."
        elif amount <= 0:
            transfer_error = "Please enter a valid amount greater than 0."
        elif amount > DAILY_LIMIT:
            transfer_error = f"Amount exceeds the daily transfer limit of PKR {DAILY_LIMIT:,}."
        elif amount > FINANCE_BALANCE:
            transfer_error = f"Insufficient funds. Available balance is PKR {FINANCE_BALANCE:,}."
        else:
            FINANCE_BALANCE -= amount
            entry = {
                "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "recipient": recipient,
                "amount": amount,
                "note": note,
            }
            TRANSFERS.insert(0, entry)
            transfer_notice = entry

    return render_template(
        "login.html",
        portal_user=user,
        auth_type=session.get("auth_type", "secure"),
        ran_query=session.get("query", ""),
        transfer_notice=transfer_notice,
        transfer_error=transfer_error,
        finance_balance=FINANCE_BALANCE,
        daily_limit=DAILY_LIMIT,
        transfers=TRANSFERS,
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
