import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

cliente = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

PREGUNTA = "Explica qué es un token."


def pedir(max_tokens):
    return cliente.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": PREGUNTA}],
        max_completion_tokens=max_tokens,
    )


LIMITES = [20, 100, 300]

for limite in LIMITES:
    print(f"\n[max_completion_tokens = {limite}]")
    response = pedir(limite)
    print(response.choices[0].message.content)
    print(f"finish_reason : {response.choices[0].finish_reason}")
    print(f"tokens salida : {response.usage.completion_tokens}")
    print(f"tokens total  : {response.usage.total_tokens}")
    print("")
