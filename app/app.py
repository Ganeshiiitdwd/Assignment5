# app/app.py
from flask import Flask, jsonify
import os
import pymysql

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "db")
DB_USER = os.environ.get("DB_USER", "user")
DB_PASS = os.environ.get("DB_PASS", "password")
DB_NAME = os.environ.get("DB_NAME", "sampledb")
DB_PORT = int(os.environ.get("DB_PORT", 3306))

def get_db_connection():
    conn = pymysql.connect(host=DB_HOST,
                           user=DB_USER,
                           password=DB_PASS,
                           database=DB_NAME,
                           port=DB_PORT,
                           cursorclass=pymysql.cursors.DictCursor)
    return conn

@app.route("/")
def index():
    try:
        conn = get_db_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) as cnt FROM people;")
            row = cur.fetchone()
        conn.close()
        return jsonify({"status": "ok", "people_count": row["cnt"]})
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
