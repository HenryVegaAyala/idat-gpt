import os
import time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Creamos variables constantes
MODELOS = ["gpt-6.1-terra", "gpt-6-luna"]
PREGUNTA = "¿Que es un token en 2 lineas?"

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def main():
    resumen = []

    for modelo in MODELOS:
        t0 = time.time()
        response = client.responses.create(model=modelo, input=PREGUNTA)
        segundos = round(time.time() - t0, 2)

        texto = response.output_text
        print(f"Modelo: {modelo} ha demorado: ({segundos}s)")
        print(texto)
        print("\n")

        resumen.append(
            {
                "modelo": modelo,
                "segundos": segundos,
                "tokens_in": response.usage.input_tokens,
                "tokens_out": response.usage.output_tokens,
                "caracteres": len(texto),
            }
        )

    print("Resumen:\n")
    for res in resumen:
        print(f"Modelo: {res['modelo']}")
        print(f"segundos: {res['segundos']}")
        print(f"Tokens de entrada: {res['tokens_in']}")
        print(f"Tokens de salida: {res['tokens_out']}")
        print(f"Cantidad de caracteres: {res['caracteres']}")
        print("")


if __name__ == "__main__":
    main()
