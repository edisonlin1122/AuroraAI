import sqlite3
import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template
import time
import subprocess
import sys


load_dotenv()

def get_db_connection():
    conn = sqlite3.connect("aurora_memory.db")
    conn.row_factory = sqlite3.Row
    return conn

with get_db_connection() as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS chat_memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT,
            ai_response TEXT
        )
    """)
    conn.commit()

def save_memory(user_message, ai_response):
    with get_db_connection() as conn:
        conn.execute("INSERT INTO chat_memory (user_message, ai_response) VALUES (?, ?)", (user_message, ai_response))
        conn.commit()

def get_last_conversations(limit=20):
    with get_db_connection() as conn:
        cursor = conn.execute("SELECT user_message, ai_response FROM chat_memory ORDER BY id DESC LIMIT ?", (limit,))
        return cursor.fetchall()

#############################################################################################  

# Flask Web Application
app = Flask(__name__, template_folder="Website/templates", static_folder="Website/static")

@app.route("/")
def intro():
    return render_template("Intro.html")

@app.route("/home")
def home():
    return render_template("Home.html")

@app.route("/about")
def about():
    return render_template("About.html")

@app.route("/contact")
def contact():
    return render_template("Contact.html")

@app.route("/setting")
def setting():
    return render_template("Setting.html")

@app.route("/delete_audio", methods=["POST"])
def delete_audio():
    file_path = "Website/static/aurora_audio.mp3"
    if os.path.exists(file_path):
        os.remove(file_path)
        return jsonify({"status": "delete"}), 200
    return jsonify({"error": "file not found"}), 404 

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    response = chat_with_ai(user_message)
    audio_filename = text_to_speech(response)
    return jsonify({"response": response, "audio_url": f"/static/{audio_filename}"})

@app.route("/launch_pong", methods=["POST"])
def launch_pong():
    try:
        python_executable = sys.executable
        subprocess.Popen([python_executable, "pong.py"])
        return jsonify({"status": "Pong launched!"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)