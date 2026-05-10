import speech_recognition as sr
import pyttsx3
from googletrans import Translator # Google Translate AРІ
# Initialize text-to-speech engine
def speak(text, language="en"):
    engine = pyttsx3.init()
    engine.setProperty('rate',150)# Speed of speech
    voices = engine.getProperty('voices')
    # Set voice for English or other language if supported by pyttsx3
    if language == "en":
        engine.setProperty('voice',voices [0].id)#Default English voice
    else:
        engine.setProperty('voice', voices[1].id) # Fallback to another voice if available
    engine.say(text)
    engine.runAndWait()
# Speech-to-Text: Recognize spoken language (English)
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print(" Please speak now in English...")
        audio = recognizer.listen(source)audio recognizer.listen(source)
    try:
        print(" Recognizing speech...")
        text = recognizer.recognize_google(audio, language="en-US") # Use English for speech recognition
        print(f" You said: [text]")
        return text
    except sr.UnknownValueError:
        print(" Could not understand the audio.")
    except sr. RequestError as e:
        print(f" API Error: (e)")
    return
#Translate text using Google Translate API
def translate_text(text, target_language="es"): # Default target language is Spanish (es)
    translator = Translator()
    translation = translator.translate (text, dest=target_language)
    print(f" Translated text: (translation.text}")
    return translation.text
#Display language options to the user