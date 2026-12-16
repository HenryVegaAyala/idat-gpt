import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODELO = "gpt-4o-mini"
PREGUNTA = "¿A qué hora cierran?"

# - temperatura
# - limite de tokens
# - etiqueta
CONFIGURACIONES = [
    (0.2, 150, "determinista"),
    (0.7, 150, "balanceada"),
    (1.0, 40, "creativa con límite corto")
]


def responder(texto, temperature, max_tokens):
    resp = client.chat.completions.create(
        model=MODELO,
        messages=[{"role": "user", "content": texto}],
        temperature=temperature,
        max_completion_tokens=max_tokens,
    )

    choice = resp.choices[0]

    return {
        "texto": choice.message.content,
        "finish_reason": choice.finish_reason,
        "tokens": resp.usage.completion_tokens,
    }

def main():
    for temp, limite, etiqueta in CONFIGURACIONES:
        print(f"\n[temperature={temp}, max_completion_tokens={limite} — {etiqueta}]")
        r = responder(PREGUNTA, temp, limite)
        print(r["texto"])
        print(f"(finish_reason={r['finish_reason']}, tokens={r['tokens']})")
        print("")

if __name__ == "__main__":
    main()