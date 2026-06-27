import requests
import json
import openai
api_key = ""

systeme_prompt1={
        "role":"system",
        "content":"Tu pose des question sur la programmation python et tu peut pose la question suivant tel que cette question liée au dernière message Évite les données personnelles, la haine, l’illégal"
        }
systeme_prompt2={"role":"system","content":"Tu es un bot qui répond et donne des solutions"}
historique1=[systeme_prompt1,{"role":"user","content":"Commencer la discussion"}]
historique2=[systeme_prompt2]
while True:

        response1 = requests.post(
        "https://api.voidai.app/v1/chat/completions",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        },
        data=json.dumps({
            "model": "gpt-5.5",
            "messages": historique1        
            })
        )
        print(f"Bot1:{response1.json()["choices"][0]["message"]["content"]}")
        historique1.append({"role": "assistant", "content": response1.json()["choices"][0]["message"]["content"]})
        historique2.append({"role": "user", "content": response1.json()["choices"][0]["message"]["content"]})
        response2 = requests.post(
        "https://api.voidai.app/v1/chat/completions",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        },
        data=json.dumps({
            "model": "gpt-5.5",
            "messages": historique2
        })
        )
        historique1.append({"role": "user", "content": response2.json()["choices"][0]["message"]["content"]})

        historique2.append({"role": "assistant", "content": response2.json()["choices"][0]["message"]["content"]})


        
        print(f"Bot2:{response2.json()["choices"][0]["message"]["content"]}")
        
