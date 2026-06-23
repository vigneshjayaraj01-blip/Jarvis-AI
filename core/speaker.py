import pyttsx3

engine = pyttsx3.init()

def speak(text):
    print(f"\nJarvis: {text}\n")
    engine.say(text)
    engine.runAndWait()
