import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
import tempfile

recognizer = sr.Recognizer()

def listen():

    print("\nListening...")

    fs = 44100
    duration = 5

    recording = sd.rec(
        int(duration * fs),
        samplerate=fs,
        channels=1,
        dtype='int16'
    )

    sd.wait()

    with tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    ) as temp:

        write(temp.name, fs, recording)

        with sr.AudioFile(temp.name) as source:
            audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio)

        print(f"\nYou: {text}")

        return text

    except Exception as e:
        print("Recognition Error:", e)
        return ""
