from flask import Flask, jsonify, render_template
import random
import datetime
import sqlite3

app = Flask(__name__)
DB_NAME = "plant_data.db"

# ---------- DATABASE SETUP ----------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS plant_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            generation INTEGER,
            plf REAL,
            fuel_rate REAL
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ---------- ROUTES ----------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/plant-data")
def plant_data():
    generation = random.randint(17500, 20000)
    capacity = 2100
    fuel = random.randint(7100, 7800)

    max_possible = capacity * 24
    plf = round((generation / max_possible) * 100, 2)
    fuel_rate = round((fuel * 1000) / generation, 2)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Store in DB
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO plant_history (timestamp, generation, plf, fuel_rate)
        VALUES (?, ?, ?, ?)
    """, (timestamp, generation, plf, fuel_rate))
    conn.commit()
    conn.close()

    return jsonify({
        "generation": generation,
        "plf": plf,
        "fuel_rate": fuel_rate,
        "timestamp": timestamp
    })

@app.route("/api/history")
def history():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT timestamp, generation FROM plant_history
        ORDER BY id DESC LIMIT 20
    """)
    rows = cursor.fetchall()
    conn.close()

    data = [{"timestamp": r[0], "generation": r[1]} for r in reversed(rows)]
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
