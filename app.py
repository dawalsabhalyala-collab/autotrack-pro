import csv
import io
import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, jsonify, Response, session, redirect, url_for

app = Flask(__name__, template_folder=".")
app.secret_key = "autotrack_pro_secret_key"
DB_NAME = "registrations.db"

ADMIN_USER = "admin"
ADMIN_PASS = "admin123"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS participants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reg_id TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT NOT NULL,
            category TEXT NOT NULL,
            organization TEXT,
            status TEXT DEFAULT 'Confirmed',
            created_at TEXT NOT NULL
        )
    """)
        conn.commit()
    conn.close()
init_db()

@app.route("/")
def user_page():

@app.route("/")
def user_page():
@app.route("/admin")
def admin_page():
    return render_template("admin.html", logged_in=session.get("admin", False))

@app.route("/api/login", methods=["POST"])
def login():
    data = request.json
    if data.get("username") == ADMIN_USER and data.get("password") == ADMIN_PASS:
        session["admin"] = True
        return jsonify({"message": "Login successful"})
    return jsonify({"error": "Invalid Username or Password!"}), 401

@app.route("/api/logout", methods=["POST"])
def logout():
    session.pop("admin", None)
    return jsonify({"message": "Logged out"})

@app.route("/api/register", methods=["POST"])
def register_participant():
    data = request.json
    full_name = data.get("full_name", "").strip()
    email = data.get("email", "").strip().lower()
    phone = data.get("phone", "").strip()
    category = data.get("category", "Student / Attendee").strip()
    organization = data.get("organization", "").strip() or "Independent"

    if not full_name or not email or not phone:
        return jsonify({"error": "Name, Email, and Phone are required!"}), 400

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM participants WHERE email = ? OR phone = ?", (email, phone))
    if cursor.fetchone():
        conn.close()
        return jsonify({"error": "Already Registered! This Email or Phone exists."}), 409

    cursor.execute("SELECT MAX(id) FROM participants")
    max_id = cursor.fetchone()[0] or 0
    reg_id = f"REG-{datetime.now().year}-{max_id + 1:03d}"
    created_at = datetime.now().strftime("%d %b %Y, %I:%M %p")

    cursor.execute("""
        INSERT INTO participants (reg_id, full_name, email, phone, category, organization, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, 'Confirmed', ?)
    """, (reg_id, full_name, email, phone, category, organization, created_at))

    conn.commit()
    conn.close()
    return jsonify({
        "message": "Registration Successful!",
        "reg_id": reg_id,
        "full_name": full_name,
        "category": category,
        "organization": organization
    }), 201

@app.route("/api/participants", methods=["GET"])
def get_participants():
    if not session.get("admin"):
        return jsonify({"error": "Unauthorized"}), 401
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM participants ORDER BY id DESC")
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(rows)

@app.route("/api/status/<int:pid>", methods=["PUT"])
def update_status(pid):
    if not session.get("admin"):
        return jsonify({"error": "Unauthorized"}), 401
    status = request.json.get("status", "Checked-In")
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("UPDATE participants SET status = ? WHERE id = ?", (status, pid))
    conn.commit()
    conn.close()
    return jsonify({"message": "Updated"})

@app.route("/api/delete/<int:pid>", methods=["DELETE"])
def delete_record(pid):
    if not session.get("admin"):
        return jsonify({"error": "Unauthorized"}), 401
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM participants WHERE id = ?", (pid,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Deleted"})

@app.route("/export")
def export_csv():
    if not session.get("admin"):
        return redirect(url_for("admin_page"))
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT reg_id, full_name, email, phone, category, organization, status, created_at FROM participants ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Reg ID", "Full Name", "Email", "Phone", "Category", "Organization", "Status", "Registered At"])
    writer.writerows(rows)

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=event_participants.csv"}
    )

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
import os
if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
