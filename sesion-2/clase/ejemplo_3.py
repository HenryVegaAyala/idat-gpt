import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def responder(texto, temperature, max_tokens=300):
    resp = client.chat.completions.create(
        model="gpt-6.1-terra",
        messages=[{"role": "user", "content": texto}],
        temperature=temperature,
        max_completion_tokens=max_tokens
    )
    return resp


pregunta_1 = input("Pregunta 1: ")
respuesta_1 = responder(pregunta_1, 1, 300)
print("Respuesta 1:", respuesta_1.choices[0].message.content)
print("Usage entrada:", respuesta_1.usage.prompt_tokens)
print("Usage salida:", respuesta_1.usage.completion_tokens)

pregunta_2 = input("Pregunta 2: ")
respuesta_2 = responder(pregunta_2, 1, 600)
print("Respuesta 2:", respuesta_2.choices[0].message.content)
print("Usage entrada:", respuesta_2.usage.prompt_tokens)
print("Usage salida:", respuesta_2.usage.completion_tokens)
