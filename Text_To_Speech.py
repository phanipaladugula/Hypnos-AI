import pyttsx3 as py

engine=py.init()
engine.setProperty('rate',190)

def last():
    engine.say("   Have a great day!!")
    engine.runAndWait()
def speech(text):
        try:
            engine.say(" ")
            engine.runAndWait()
            engine.say(text)
            engine.runAndWait()
        except:
            print('error')
