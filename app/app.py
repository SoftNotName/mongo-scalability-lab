from flask import Flask, jsonify
from pymongo import MongoClient

app = Flask(__name__)

def get_db():
    return MongoClient(
        "mongodb://mongo1:27017,mongo2:27017,mongo3:27017/?replicaSet=rs0"
    ).testdb

@app.route("/")
def home():
    return "Aplicación Escalable con MongoDB!"

@app.route("/status")
def status():
    try:
        db = get_db()
        db.command("ping")
        return jsonify({"status": "OK", "db": "Conectado"})
    except Exception as e:
        return jsonify({"status": "ERROR", "message": str(e)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
