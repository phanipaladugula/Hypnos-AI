import Gemini_Model
import Text_To_Speech
import Speech_To_Text
import Setup_API
import Activate
def main():
    Setup_API.api_intialize()
    name=[]
    count=0
    while True:
        input_text=Speech_To_Text.text()

        name.append(input_text)
        value="activate hypnos"
        print(name)
        if value in name:
            if count == 0:
             Activate.hypos(input_text,True)
            count=1
            print(f"You: {input_text}")
            if  input_text in ['quit','exit','good bye']:
                Text_To_Speech.last()
                break
            gemini_reply=Gemini_Model.gemini(input_text)
            print(f"AI: {gemini_reply}")
            Text_To_Speech.speech(gemini_reply)
        else:
            if count == 0:
             Activate.hypos(input_text,False)
if __name__ == "__main__":
    main()