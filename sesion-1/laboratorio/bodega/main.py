import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Definamos los constantes
MODELO = "gpt-6.1-terra"
INSTRUCCIONES = (
    "Eres el asistente de una bodega. Cerramos a las "
    "9 p.m. Responde de forma amable y breve."
)
PREGUNTA = "¿A qué hora cierran?"

# Creamos el cliente de OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# Funcion principal
def main():
    response = client.responses.create(
        model=MODELO,
        instructions=INSTRUCCIONES,
        input=PREGUNTA,
    )

    print(f"Respuesta del asistente: {response.output_text}")

    print("\n--- metadatos ---")
    print(f"Modelo usado : {response.model}")
    print(f"Tokens de entrada : {response.usage.input_tokens}")
    print(f"Tokens de salida : {response.usage.output_tokens}")
    print(f"Tokens totales : {response.usage.total_tokens}")


if __name__ == "__main__":
    main()
