import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

historial = [{"role": "system", "content": "Eres una bodega."}]


def charlar(texto):
    historial.append({"role": "user", "content": texto})
    resp = client.chat.completions.create(model="gpt-6.1-terra", messages=historial)
    respuesta = resp.choices[0].message.content
    historial.append({"role": "assistant", "content": respuesta})
    return respuesta, resp.usage.total_tokens


respuesta_1, tokens_1 = charlar("Hola como estas?")
print(respuesta_1)
print("Tokens:", tokens_1)

respuesta_2, tokens_2 = charlar("¿Hay arroz?")
print(respuesta_2)
print("Tokens:", tokens_2)

respuesta_3, tokens_3 = charlar("¿Qué te pregunte hace un momento?")
print(respuesta_3)
print("Tokens:", tokens_3)

