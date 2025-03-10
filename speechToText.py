# rmb to pip3 install SpeechRecognition and pyaudio

import speech_recognition as sr

recognizer = sr.Recognizer()
recognizer.energy_threshold = 300  # This value is minimum volume needed to detect speech, change if needed

def transcribeSpeech():
    with sr.Microphone() as source:
        print("Speak into the mic...")
        recognizer.adjust_for_ambient_noise(source, duration=2)  # this func listens for the duration to know what the background noise is and remove it
        
        audio = recognizer.listen(source, timeout=5)  # Change timeout when record/stop button is made!
        
    try:
        print("Turning to text...")
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Your speech was unclear.")
        return None
    except sr.RequestError:
        print("There's an issue connecting to the speech recognition service.")
        return None

def speechToText():
    print("Starting recording...")

    transcribeSpeech()

    print("Recording stopped.")

if __name__ == "__main__":
    speechToText()

