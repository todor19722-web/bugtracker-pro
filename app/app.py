import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__, template_folder="../templates")


# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect("bugs.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bugs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            priority TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


init_db()


# ---------------- HOME ----------------
@app.route("/")
def home():
    conn = sqlite3.connect("bugs.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM bugs")
    bugs = cursor.fetchall()
    conn.close()

    return render_template("index.html", bugs=bugs)


# ---------------- ADD BUG ----------------
@app.route("/add-bug", methods=["POST"])
def add_bug():
    title = request.form.get("title")
    priority = request.form.get("priority")

    if title:
        conn = sqlite3.connect("bugs.db")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO bugs (title, priority) VALUES (?, ?)",
            (title, priority)
        )
        conn.commit()
        conn.close()

    return redirect(url_for("home"))


# ---------------- DELETE BUG ----------------
@app.route("/delete/<int:bug_id>")
def delete_bug(bug_id):
    conn = sqlite3.connect("bugs.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM bugs WHERE id = ?", (bug_id,))
    conn.commit()
    conn.close()

    return redirect(url_for("home"))


# ---------------- EDIT BUG ----------------
@app.route("/edit/<int:bug_id>", methods=["GET", "POST"])
def edit_bug(bug_id):
    conn = sqlite3.connect("bugs.db")
    cursor = conn.cursor()

    if request.method == "POST":
        title = request.form.get("title")
        priority = request.form.get("priority")

        cursor.execute("""
            UPDATE bugs
            SET title = ?, priority = ?
            WHERE id = ?
        """, (title, priority, bug_id))

        conn.commit()
        conn.close()
        return redirect(url_for("home"))

    cursor.execute("SELECT * FROM bugs WHERE id = ?", (bug_id,))
    bug = cursor.fetchone()
    conn.close()

    return render_template("edit.html", bug=bug)


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)