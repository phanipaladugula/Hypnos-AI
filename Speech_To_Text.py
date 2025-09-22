import speech_recognition as sr
def text():
    try:
        r=sr.Recognizer()
    except Exception as e:
        print(f"Error: {e}")

    try:
        with sr.Microphone() as source:
            print("listening..")
            audio=r.listen(source)
            text=r.recognize_google(audio)
            return (text)
    except Exception as e:
        print(f"Error: {e}")

