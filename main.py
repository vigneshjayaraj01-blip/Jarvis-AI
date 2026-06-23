from core.brain import ask_ai
from core.commands import execute
from core.speaker import speak
from core.voice import listen

speak("Jarvis online")

while True:

    user = listen()

    if not user:
        continue

    if user.lower() == "exit":
        speak("Goodbye")
        break

    result = execute(user)

    print("DEBUG:", result)

    if result:
        speak(result)
        continue

    answer = ask_ai(user)

    speak(answer)
