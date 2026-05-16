"""
Speech-to-text wrapper for TalkScript.
Supports Google Speech Recognition (online) and Whisper (offline).
"""
import speech_recognition as sr


def listen_for_command(recognizer, microphone, timeout=5):
    """Capture voice input and return recognized text."""
    with microphone as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        try:
            audio = recognizer.listen(source, timeout=timeout)
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.WaitTimeoutError:
            print("No speech detected.")
            return None
        except sr.UnknownValueError:
            print("Could not understand audio.")
            return None
        except sr.RequestError as e:
            print(f"API error: {e}")
            return None