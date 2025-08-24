  
import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pyjokes
engine=pyttsx3.init()
engine.setProperty("rate",150) #speech speed
engine.setProperty("volume",1.0) #max volume
def speak(text):
    print(f"Bot:",text)
    engine.say(text)
    engine.runAndWait()
def listen():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio=r.listen(source)
        try:
            query=r.recognize_google(audio)
            print("You:",query)
            return query.lower()
        except sr.UnknownValueError:
            speak("Sorry,I didn't catch that.please repeat?")
            return ""
        except sr.RequestError:
            speak("Network error...")
            return ""
def respond(command):
    if 'time' in command:
        time=datetime.datetime.now().strftime('%I:%M %p')
        speak(f"The time is {time}")
    elif 'wikipedia' in command:
        speak("What should I search in Wikipedia?")
        topic=listen()
        if topic:
            result=wikipedia.summary(topic,sentence=2)
            speak(result) 
    elif 'joke' in command:
        joke=pyjokes.get_joke()
        speak(joke)    
    elif 'bye' in command or 'exit' in command:
        speak("Goodbye! Have a nice day.")
        exit()          
    else:
        speak("sorry,I don't understand that yet.")            
speak("Hi!Iam your voice assistant.How can I help you?")
while True:
    user_input=listen()
    if user_input:
        speak("You said:"+user_input)
        respond(user_input)     
