import pyttsx3
import speech_recognition as sr
mic=sr.Recognizer()
with sr.Microphone() as source:
    print("kuch bolo.." \
    "")
    voice=mic.listen(source)
    text=mic.recognize_google(voice)
    print(text)
sp=pyttsx3.init()
sp.say(text)
sp.runAndWait()
