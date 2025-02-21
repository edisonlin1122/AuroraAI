import sqlite3
import os
from dotenv import load_dotenv
from openai import OpenAI
from flask import Flask, request, jsonify, render_template
import time

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing! Check your .env file.")

client = OpenAI(api_key=OPENAI_API_KEY)

###########################################################################################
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

def text_to_speech(text):
    file_path = "Website/static/aurora_test.mp3"

    try: 
        response = client.audio.speech.create(
            model="tts-1",
            voice="sage",
            input=text
        )

        with open(file_path, "wb") as audio_file:
            audio_file.write(response.content)

        time.sleep(1)
        
        if os.path.exists(file_path):
            print(f"TTS File Created: {file_path}")
        else:
            print("TTS Failed! OpenAI did not return audio.")

        return "aurora_test.mp3"
        
    except Exception as e:
        print(f"TTS Error: {e}")
        return None

############################################################################################    

#I change this part for the Flask app and the website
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

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    if not user_message:
        return jsonify({"error": "No message provided"}), 400
    response = chat_with_ai(user_message)
    audio_filename = text_to_speech(response)
    return jsonify({"response": response, "audio_url": f"/static/{audio_filename}"})

if __name__ == "__main__":
    app.run(debug=True)
