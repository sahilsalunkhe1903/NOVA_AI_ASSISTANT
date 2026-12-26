import speech_recognition as sr
import sounddevice as sd
import scipy.io.wavfile as wav
import numpy as np
import tempfile
import os


def listen():

    print("NOVA: I am listening...")

    duration = 5
    sample_rate = 16000

    try:
        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16"
        )

        sd.wait()

        print("NOVA: Processing your voice...")

        with tempfile.NamedTemporaryFile(
            suffix=".wav", delete=False
        ) as audio_file:

            audio_path = audio_file.name

        wav.write(audio_path, sample_rate, recording)

        recognizer = sr.Recognizer()

        with sr.AudioFile(audio_path) as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(
            audio, language="en-IN"
        )

        print("You said:", text)

        return text

    except sr.UnknownValueError:
        print("NOVA: Sorry, I could not understand.")
        return ""

    except sr.RequestError:
        print("NOVA: Internet connection problem.")
        return ""

    except Exception as error:
        print("NOVA Error:", error)
        return ""

    finally:
        if "audio_path" in locals() and os.path.exists(audio_path):
            os.remove(audio_path)
