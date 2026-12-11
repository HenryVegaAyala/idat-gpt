import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Creamos variables constantes
MODELOS = ["gpt-6.1-terra", "gpt-6.1-sol"]
PREGUNTA = "¿Que es un token en 2 lineas?"

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def main():
    for modelo in MODELOS:
        response = client.responses.create(
            model=modelo,
            input=PREGUNTA
        )

        print(f"Modelo {modelo}: {response.output_text}")


if __name__ == "__main__":
    main()
