import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODELO = "gpt-4o-mini"
SISTEMA = "Eres un creador de nombres de marca."
CANTIDAD_DEFAULT = 5


def construir_prompt(rubro, estilo, cantidad):
    return (
        f"Dame {cantidad} nombres para un negocio de {rubro}, "
        f"estilo {estilo}. Lista numerada, "
        "máximo 2 palabras por nombre."
    )


def generar(rubro, estilo, cantidad):
    prompt = construir_prompt(rubro, estilo, cantidad)

    respuesta = client.chat.completions.create(
        model=MODELO,
        messages=[
            {"role": "system", "content": SISTEMA},
            {"role": "user", "content": prompt},
        ],
        temperature=2,
    )

    return respuesta.choices[0].message.content


def main():
    rubro = input("Ingrese el rubro del negocio: ")
    estilo = input("Ingrese el estilo del negocio: ")

    print(generar(rubro, estilo, CANTIDAD_DEFAULT))


if __name__ == "__main__":
    main()
