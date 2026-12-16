import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def responder(texto, temperature, max_tokens):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": texto}, ],
        temperature=temperature,
        max_completion_tokens=max_tokens
    )

    return response.choices[0].message.content


temperaturas = [0.2, 0.7, 1.0]

for temperatura in temperaturas:
    respuesta = responder("Escribe un poema sobre la inteligencia artificial.", temperatura, 300)
    print(f"Temperatura: {temperatura}")
    print(f"Respuesta: {respuesta}")
    print("--------------------------------------------------")