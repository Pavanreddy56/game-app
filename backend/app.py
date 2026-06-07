from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import mysql.connector
import time

app = Flask(__name__)
CORS(app)

# 🔥 Retry DB connection until MySQL is ready
def connect_db():
    while True:
        try:
            db = mysql.connector.connect(
                host="db",
                user="root",
                password="root",
                database="game"
            )
            print("✅ Connected to MySQL")
            return db
        except Exception as e:
            print("❌ MySQL not ready, retrying in 5 seconds...")
            time.sleep(5)

db = connect_db()

@app.route("/guess", methods=["POST"])
def guess():
    data = request.json
    user_number = int(data["number"])
    random_number = random.randint(1, 10)

    result = "Correct!" if user_number == random_number else "Wrong!"

    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO results (guess, result) VALUES (%s, %s)",
        (user_number, result)
    )
    db.commit()

    return jsonify({"message": f"{result} (Number was {random_number})"})

@app.route("/")
def home():
    return "Flask API Running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)