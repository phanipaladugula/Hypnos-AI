import pyttsx3 as py

engine = py.init()
def hypos(text,activated):
    if activated:
        engine.say(" ")
        engine.runAndWait()
        engine.say("Hypnos Activated !!")
        engine.runAndWait()
    else:
         if text!=None:
            engine.say("Say the assistant name to activate!!")
            engine.runAndWait()