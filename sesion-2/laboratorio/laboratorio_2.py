import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def responder(texto, max_tokens=300, top_p=1.0):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": texto}],
        max_completion_tokens=max_tokens,
        top_p=top_p,
    )
    return resp.choices[0].message.content


valores_p = [0.1, 0.5, 1.0]

for p in valores_p:
    print(f"\n[top_p = {p}]")
    respuesta = responder("Un nombre para una cafetería", max_tokens=300, top_p=p)
    print(f"Respuesta: {respuesta}")
    print("")
