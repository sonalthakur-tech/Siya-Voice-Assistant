import pyttsx3
import speech_recognition as sr
import webbrowser
import time
import pyjokes
import datetime
import os

# Speak function
def speechtx(x):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)   # female voice
    engine.setProperty('rate', 150)
    engine.say(x)
    engine.runAndWait()

# Speech to text
def sptext():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

        try:
            print("Recognizing...")
            data = recognizer.recognize_google(audio)
            print("You said:", data)
            return data
        except sr.UnknownValueError:
            return ""

# Main Program
if __name__ == "__main__":

    speechtx("Hello, I am Siya. Say hey siya to start.")

    while True:
        data = sptext().lower()

        if "hey siya" in data:
            speechtx("Yes Sonal, how can I help you?")
            break

    while True:
        data1 = sptext().lower()

        if "your name" in data1:
            speechtx("My name is Siya")

        elif "how old are you" in data1:
            speechtx("I am two years old")

        elif "time" in data1:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speechtx("The time is " + current_time)

        elif "youtube" in data1:
            speechtx("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "website" in data1 or "web" in data1 or "site" in data1:
            speechtx("Opening your website")
            webbrowser.open("https://sonalthakur-tech.github.io/")

        elif "joke" in data1:
            joke = pyjokes.get_joke()
            speechtx(joke)

        elif "play song" in data1:
            music_folder = "C:\\Users\\sonal\\Music"   # change if needed
            songs = os.listdir(music_folder)
            os.startfile(os.path.join(music_folder, songs[0]))

        elif "exit" in data1 or "stop" in data1:
            speechtx("Thank you Sonal, goodbye")
            break

        time.sleep(2)
