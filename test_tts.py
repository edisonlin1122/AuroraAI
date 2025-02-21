import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def test_tts():
    file_path = "aurora_test.mp3"

    try:
        response = client.audio.speech.create(
            model="tts-1",
            voice="sage",
            input="Hello, my name is Aurora. I am a virtual assistant created by OpenAI.",
        )
    
        with open(file_path, "wb") as audio_file:
            audio_file.write(response.content)
    
        if os.path.exists(file_path):
            print(f"Test TTS File Created: {file_path}")
        else:
            print("Test TTS Failed! OpenAI did not return audio.")

    except Exception as e:
        print(f"TTS Error: {e}")

test_tts()
