from flask import Flask, render_template, request, redirect, url_for, session
import pickle
import numpy as np
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "securekey123"


model = pickle.load(open("anomaly_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))


if not os.path.exists("users.db"):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            mobile TEXT,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()


if not os.path.exists("transactions.db"):
    conn = sqlite3.connect("transactions.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE transactions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            v1 REAL,
            v2 REAL,
            v3 REAL,
            v4 REAL,
            prediction TEXT
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/signup", methods=["GET","POST"])
def signup():
    if request.method == "POST":
        name = request.form["name"]
        mobile = request.form["mobile"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        c = conn.cursor()
        try:
            c.execute("INSERT INTO users(name,mobile,password) VALUES(?,?,?)",
                      (name,mobile,password))
            conn.commit()
            conn.close()
            return redirect(url_for("login"))
        except:
            conn.close()
            return "User already exists"
    return render_template("signup.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        name = request.form["name"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE name=? AND password=?",(name,password))
        user = c.fetchone()
        conn.close()

        if user:
            session["user"] = name
            return redirect(url_for("detect"))
        return "Invalid Credentials"
    return render_template("login.html")

@app.route("/detect")
def detect():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("detect.html")

@app.route("/predict", methods=["POST"])
def predict():
    amount = float(request.form["amount"])
    v1 = float(request.form["v1"])
    v2 = float(request.form["v2"])
    v3 = float(request.form["v3"])
    v4 = float(request.form["v4"])

    data = scaler.transform([[amount,v1,v2,v3,v4]])
    prediction = model.predict(data)
    score = model.decision_function(data)[0]

    if prediction[0] == 1:
        status = "Normal"
        risk = "Normal"
    else:
        status = "Anomalous"
        if score < -0.6:
            risk = "High Risk"
        elif score < -0.3:
            risk = "Medium Risk"
        else:
            risk = "Low Risk"

    conn = sqlite3.connect("transactions.db")
    c = conn.cursor()
    c.execute("""
        INSERT INTO transactions(amount,v1,v2,v3,v4,prediction)
        VALUES(?,?,?,?,?,?)
    """,(amount,v1,v2,v3,v4,risk))
    conn.commit()
    conn.close()

    return render_template("result.html",
                           status=status,risk=risk,
                           amount=amount,v1=v1,v2=v2,v3=v3,v4=v4)


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    conn = sqlite3.connect("transactions.db")
    c = conn.cursor()

   
    c.execute("SELECT id, amount, prediction FROM transactions ORDER BY id ASC")
    rows = c.fetchall()

    conn.close()

    total = len(rows)
    anomalies = sum(1 for r in rows if r[2] != "Normal")
    rate = round((anomalies / total) * 100, 2) if total > 0 else 0

    amounts = [r[1] for r in rows]
    scores = [(-0.2 if r[2] == "Normal" else 0.2) for r in rows]

    
    latest_status = rows[-1][2] if rows else "No Transactions"

   
    previous_alerts = [r[2] for r in rows[:-1] if r[2] != "Normal"]

    return render_template(
        "dashboard.html",
        total=total,
        anomalies=anomalies,
        rate=rate,
        amounts=amounts,
        scores=scores,
        latest_status=latest_status,
        previous_alerts=previous_alerts
    )

@app.route("/records")
def records():
    conn = sqlite3.connect("transactions.db")
    c = conn.cursor()
    c.execute("SELECT * FROM transactions")
    data = c.fetchall()
    conn.close()
    return render_template("records.html", data=data)

@app.route("/logout")
def logout():
    session.pop("user",None)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run()

