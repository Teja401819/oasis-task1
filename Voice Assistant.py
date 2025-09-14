import datetime
import pyjokes
import pyttsx3
import speech_recognition as sr
import wikipedia

# Initialize TTS engine
assistant = pyttsx3.init()
assistant.setProperty("rate", 160)   # speech speed
assistant.setProperty("volume", 0.9) # volume level

def speak(message):
    """Make the assistant talk"""
    print(f"Assistant: {message}")
    assistant.say(message)
    assistant.runAndWait()

def take_command():
    """Listen to microphone and return recognized speech"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as mic:
        print("Listening...")
        audio = recognizer.listen(mic)
        try:
            command = recognizer.recognize_google(audio, language="en-in")
            print(f"You: {command}")
            return command.lower()
        except sr.UnknownValueError:
            speak("I couldn't understand that. Please say it again.")
            return ""
        except sr.RequestError:
            speak("There seems to be a network issue.")
            return ""

def handle_command(command):
    """Respond based on command"""
    if "time" in command:
        now = datetime.datetime.now().strftime("%H:%M %p")
        speak(f"The current time is {now}")

    elif "date" in command:
        today = datetime.date.today().strftime("%B %d, %Y")
        speak(f"Today's date is {today}")

    elif "wikipedia" in command:
        speak("Tell me the topic.")
        topic = take_command()
        if topic:
            try:
                info = wikipedia.summary(topic, sentences=2)
                speak(info)
            except:
                speak("I couldn't fetch details, try another topic.")

    elif "joke" in command:
        joke = pyjokes.get_joke()
        speak(joke)

    elif "exit" in command or "quit" in command or "bye" in command:
        speak("Goodbye Have Nice Day")
        exit()

    else:
        speak("I'm not trained to answer that yet.")

# Main loop
if __name__ == "__main__":
    speak("Hello! I'm your personal voice assistant. What can I do for you?")
    while True:
        query = take_command()
        if query:
            handle_command(query)
