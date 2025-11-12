from flask import Flask, jsonify
from pymongo import MongoClient

app = Flask(__name__)

def get_db_connection():
    client = MongoClient("mongodb://mongo1:27017,mongo2:27017,mongo3:27017/")
    return client.test_database

@app.route('/')
def home():
    return "🚀 Aplicación Escalable con MongoDB!"

@app.route('/status')
def status():
    try:
        db = get_db_connection()
        db.command('ping')
        return jsonify({"status": "Conectado a MongoDB"})
    except Exception as e:
        return jsonify({"status": "Error", "message": str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
