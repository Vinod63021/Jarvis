import pyttsx3

def speak(text):

    print("ENTERED SPEAK FUNCTION")

    print(f"Jarvis: {text}")

    engine = pyttsx3.init()

    engine.setProperty("rate", 170)

    engine.say(str(text))

    engine.runAndWait()

    engine.stop()

    print("DONE SPEAKING")