from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

# Create DB table
def init_db():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT,
        age TEXT
    )
    """)
    conn.commit()
    conn.close()

init_db()

# Home
@app.route("/")
def home():
    return render_template("home.html")

# Predict
@app.route("/predict")
def predict():
    return render_template("predict.html")

# Result
@app.route("/result")
def result():
    return render_template("result.html")

# Register
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        cur = conn.cursor()

        cur.execute("INSERT INTO users(name,email,password,age) VALUES(?,?,?,?)",
                    (name,email,password,"22"))

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")

# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        cur = conn.cursor()

        cur.execute("SELECT * FROM users WHERE email=? AND password=?",
                    (email,password))

        user = cur.fetchone()
        conn.close()

        if user:
            session["user_id"] = user[0]
            return redirect("/profile")

    return render_template("login.html")

# Profile
@app.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect("/login")

    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM users WHERE id=?",
                (session["user_id"],))

    user = cur.fetchone()
    conn.close()

    return render_template("profile.html", user=user)

# Edit Profile
@app.route("/edit_profile", methods=["GET", "POST"])
def edit_profile():
    if "user_id" not in session:
        return redirect("/login")

    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]

        cur.execute("UPDATE users SET name=?, age=? WHERE id=?",
                    (name, age, session["user_id"]))
        conn.commit()
        conn.close()

        return redirect("/profile")

    cur.execute("SELECT * FROM users WHERE id=?",
                (session["user_id"],))
    user = cur.fetchone()
    conn.close()

    return render_template("edit_profile.html", user=user)

# Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)