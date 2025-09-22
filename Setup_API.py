from cryptography.fernet import Fernet
import os
import time

def load_key():
    if os.path.exists('secret.key') :
        with open('secret.key','rb') as file:
            key=file.read()
    else:
        key=Fernet.generate_key()
        with open('secret.key','wb') as file:
            file.write(key)
    return key

load_key()
def api_intialize():
    try:
        apikey=""
        f=Fernet(load_key()) 

        if not os.path.exists('apikey.dat') or os.path.getsize('apikey.dat') == 0:

            while True:
                apikey=input("Input API key: ")

                if not len(apikey)==0:
                    with open('apikey.dat','wb') as file:
                        file.write(f.encrypt(apikey.encode()))
                    break
                else:
                    print("Input field should not be empty.\n") 

            return apikey
        
        else:
            with open('apikey.dat','rb') as file:
                encrypted_code=file.read()
                apikey=f.decrypt(encrypted_code).decode()

            return apikey
        
    except Exception as e:
        print(f"Unexpected error occur: {e}")
 