import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Creamos variables constantes
MODELO = "gpt-6-luna"
PREGUNTA = "Explica qué es un token."
PRECIO_ENTRADA_POR_1K = 0.0005
PRECIO_SALIDA_POR_1K = 0.0015

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def main():
    response = client.responses.create(model=MODELO, input=PREGUNTA)

    print(f"Respuesta: {response.output_text}")

    token_in = response.usage.input_tokens
    token_out = response.usage.output_tokens
    token_total = response.usage.total_tokens

    print(f"Uso de tokens: {token_total}")
    print(f"entrada: {token_in:.6f}")
    print(f"salida: {token_out:.6f}")
    print(f"total: {token_total:.6f}")

    costo_in = token_in / 1000 * PRECIO_ENTRADA_POR_1K
    costo_out = token_out / 1000 * PRECIO_SALIDA_POR_1K
    costo_total = costo_in + costo_out

    print("")
    print(f"Costo estimado (USD):")
    print(f"Entrada: ${costo_in:.6f}")
    print(f"Salida : ${costo_out:.6f}")
    print(f"Total  : ${costo_total:.6f}")

if __name__ == "__main__":
    main()