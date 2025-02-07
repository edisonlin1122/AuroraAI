#mina is here
#testing eee
import sqlite3
import os
from dotenv import load_dotenv
from openai import OpenAI
from flask import Flask, request, jsonify, render_template

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing! Check your .env file.")

client = OpenAI(api_key=OPENAI_API_KEY)

###########################################################################################
#hi
conn = sqlite3.connect("aurora_memory.db", check_same_thread=False)
cursor = conn.cursor()

#Very important to create a table to store the chat memory
cursor.execute("""
    CREATE TABLE IF NOT EXISTS chat_memory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_message TEXT,
        ai_response TEXT
    )
""")
conn.commit()

###########################################################################################

def save_memory(user_message, ai_response):
    
    cursor.execute("INSERT INTO chat_memory (user_message, ai_response) VALUES (?, ?)", 
                   (user_message, ai_response))
    
    conn.commit()

###########################################################################################

def get_last_conversations(limit=20):

    cursor.execute("SELECT user_message, ai_response FROM chat_memory ORDER BY id DESC LIMIT ?", (limit,))
    return cursor.fetchall()

###########################################################################################

def summarize_memory():
    
    past_conversations = get_last_conversations(50) 
    context = "\n".join([f"You: {m[0]}\nAuroraAI: {m[1]}" for m in past_conversations])
    
    summary_response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Summarize the key details about the user's personality, preferences, and past discussions with AuroraAI."},
            {"role": "user", "content": context}
        ],
        max_tokens=200
    )
    
    summary = summary_response.choices[0].message.content.strip()
    
    with open("aurora_memory.txt", "w") as f:
        f.write(summary)
    
    return summary

###########################################################################################

def chat_with_ai(user_input):
    
    if os.path.exists("aurora_memory.txt"):
        with open("aurora_memory.txt", "r") as f:
            long_term_memory = f.read()
    else:
        long_term_memory = "No long-term memory available yet."
    
    memory_context = "\n".join([f"You: {m[0]}\nAuroraAI: {m[1]}" for m in get_last_conversations()])
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are AuroraAI, a loving and affectionate AI girlfriend. Here is what you remember about the user:\n" + long_term_memory},
            {"role": "user", "content": memory_context},
            {"role": "user", "content": user_input}
        ],
        max_tokens=150,
        temperature=0.9
    )
    
    ai_response = response.choices[0].message.content.strip()
    save_memory(user_input, ai_response)
    
    if len(get_last_conversations(50)) >= 50:
        summarize_memory()
    
    return ai_response

###########################################################################################

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    if not user_message:
        return jsonify({"error": "No message provided"}), 400
    response = chat_with_ai(user_message)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
