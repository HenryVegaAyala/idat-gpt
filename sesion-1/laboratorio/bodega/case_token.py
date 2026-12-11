import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Creamos variables constantes
MODELO = "gpt-6.1-terra"
PREGUNTA = "¿Tienen azúcar?"
TONOS = ["formal", "amigable", "breve"]

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def main():
    for estilo in TONOS:
        response = client.responses.create(
            model=MODELO,
            instructions=f"Eres una bodega, Tono {estilo}.",
            input=PREGUNTA
        )

        print(f"Tono {estilo}: {response.output_text}")


if __name__ == "__main__":
    main()
