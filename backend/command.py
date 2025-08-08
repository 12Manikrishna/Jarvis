import pyttsx3
import eel
import speech_recognition as sr
def speak(text):
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices') 
    engine.setProperty('voice', voices[0].id)
    engine.say(text)
    engine.runAndWait()
# speak("Hello, I am your assistant. How can I help you today?")
@eel.expose
def takecommand():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        eel.DisplayMessage("Listening...")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source,15,10)
    try:
        print("Recognizing...")
        eel.DisplayMessage("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        eel.DisplayMessage(query)
        speak(query)
        eel.ShowHood()
    except Exception as e: 
        print("Sorry, I did not understand that. Please try again.")
        return "None"
    return query.lower()
# text1 = takecommand()
# speak(text1)