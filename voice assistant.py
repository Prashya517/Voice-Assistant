import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os

listener = sr.Recognizer()
engine = pyttsx3.init()
engine.setProperty("rate", 170)  
engine.setProperty("volume", 1)  

def talk(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

def take_command():
    """Listen to microphone and return command as text"""
    try:
        with sr.Microphone() as source:
            print("🎤 Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            print(f"👉 You said: {command}")
            return command
    except:
        return ""

def run_assistant():
    talk("Hello! I am your Python assistant. How can I help you?")
    
    while True:
        command = take_command()

        if "time" in command:
            time = datetime.datetime.now().strftime("%I:%M %p")
            talk(f"The time is {time}")

        elif "open youtube" in command:
            talk("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "open google" in command:
            talk("Opening Google")
            webbrowser.open("https://google.com")

        elif "search" in command:
            query = command.replace("search", "").strip()
            if query:
                talk(f"Searching for {query}")
                webbrowser.open(f"https://www.google.com/search?q={query}")
            else:
                talk("Please say what to search for.")

        elif "play music" in command:
            music_dir = "C:/Users/Public/Music"  
            songs = os.listdir(music_dir)
            if songs:
                talk("Playing music")
                os.startfile(os.path.join(music_dir, songs[0]))
            else:
                talk("No music files found.")

        elif "stop" in command or "exit" in command or "quit" in command:
            talk("Goodbye! Have a nice day.")
            break

        else:
            talk("Sorry, I did not understand that. Please try again.")

run_assistant()
