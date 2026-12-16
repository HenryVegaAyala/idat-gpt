import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def responder(texto, temperature):
    resp = client.chat.completions.create(
        # gpt-6.1-terra solo acepta temperature=1; gpt-4o-mini acepta de 0 a 2
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": texto}],
        temperature=temperature,
    )
    return resp.choices[0].message.content

pregunta_temperatura_baja = responder("Sugiere un nombre para una cafetería", temperature=0.2)
pregunta_temperatura_alta = responder("Sugiere un nombre para una cafetería", temperature=1.5)

print("Temperatura baja (0.2):", pregunta_temperatura_baja)
print("Temperatura alta (1.5):", pregunta_temperatura_alta)