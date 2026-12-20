import sqlite3
from flask import Flask, jsonify, render_template

app = Flask(__name__)
DB = "bike.db"

def query(sql, args=()):
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    rows = [dict(r) for r in conn.execute(sql, args)]
    conn.close()
    return rows

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/latest")
def latest():
    return jsonify(query("""
        SELECT s.station_id, s.name, s.lat, s.lon, s.rack_cnt, p.bikes, p.shared, p.ts
        FROM stations s JOIN snapshots p ON s.station_id = p.station_id
        WHERE p.ts = (SELECT MAX(ts) FROM snapshots)
    """))

if __name__ == "__main__":
    app.run(debug=True, port=5001)