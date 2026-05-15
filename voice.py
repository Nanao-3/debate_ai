import speech_recognition as sr
import pyttsx3
import threading

def speak_worker(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def speak_text(text):

    # Run speech in separate thread
    thread = threading.Thread(
        target=speak_worker,
        args=(text,)
    )

    thread.start()

def listen_to_user():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening...")

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        return text

    except:
        return None