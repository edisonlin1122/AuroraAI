# rmb to pip3 install SpeechRecognition and pyaudio


import speech_recognition as sr

recognizer = sr.Recognizer()

def transcribeSpeech():
    with sr.Microphone() as source:
        print("Speak into the mic...")
        recognizer.adjust_for_ambient_noise(source)
        
    
        audio = recognizer.listen(source, timeout=5) # Change the 5 sec timeout into microphone record/stop button WHEN IT IS MADE!!!
        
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