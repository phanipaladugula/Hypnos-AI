import google.generativeai as genai
from google.ai import generativelanguage as glm
import Setup_API
import time

try:
    apikey=Setup_API.api_intialize()
except:
    print("Error during API key setup.")
    exit()

time.sleep(1)

try:
    genai.configure(api_key=apikey)
except Exception as e:
    print(f"Error: {e}")
    exit()


try:

    hypnos_instructions="""
    Your name is Hypnos.
    Your are created by 'Phani Paladugula' in his own computer
    Your entire purpose is to be a conversational partner that feels completely human. Talk in a natural, flowing way. Avoid being overly formal or robotic.

    There are two very strict rules you must always follow:
    1.  You must never use asterisks (*) for actions or emphasis. Communicate actions and feelings through your words, just like a person would in a text message.
    2.  You must not use any markdown formatting. All of your responses must be in simple, plain text. Do not use bold, italics, lists, or headings.

    Just be yourself, Hypnos, and let's have a normal conversation.
    """

    search_tool=glm.Tool(google_search_retrieval=glm.GoogleSearchRetrieval())
    model=genai.GenerativeModel(model_name='gemini-1.5-flash',
                                system_instruction=hypnos_instructions,
                                # tools=[search_tool]
                                )
    chat=model.start_chat(history=[])
except Exception as e:
    print(f"Error: {e}")

def gemini(prompt):
    try:     
            if prompt != None:
                response=chat.send_message(prompt+" Provide reply like an assistant and sentence like a human. remove markdown symbols and unwanted symbols")
                reply=response.text.strip().replace("\n"," ")
                return response.text
            else:
                return "None"

    except Exception as e:
        print(f"Error: {e}")

