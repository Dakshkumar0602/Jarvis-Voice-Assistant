import speech_recognition as sr 
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os 



# speak fnxn
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

#listen fnxn
def take_command():
    r = sr.Recognizer()
    r.energy_threshold = 800
    r.dynamic_energy_threshold = False

    with sr.Microphone(device_index=7) as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=2)

        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            print("No speech detected")
            return ""

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print("You said:", query)
        return query.lower()
    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""
    except sr.RequestError:
        print("Speech API error")
        return ""


def wish_me():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning!")
    elif hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")

    speak("I am Jarvis. How can I help you?")

def main():
    wish_me()

    while True:
        query = take_command()
        print("QUERY VALUE:", query)

        if "time" in query:
            time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {time}")

        elif "date" in query:
            date = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {date}")

        elif "wikipedia" in query:
            speak("Searching Wikipedia")
            query = query.replace("wikipedia", "")
            result = wikipedia.summary(query, sentences=2)
            speak(result)

        elif "open youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "exit" in query or "stop" in query:
            speak("Goodbye")
            break

if __name__ == "__main__":
    main() 
      
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
#source venv/bin/activate
#./venv/bin/python main.pyc