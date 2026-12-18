import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODELO = "gpt-6.1-terra"
MENU = {"lomo saltado": 25, "ají de gallina": 22, "ceviche": 28}


def consultar_menu():
    return MENU


FUNCIONES = {"consultar_menu": consultar_menu}

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "consultar_menu",
            "description": "Devuelve los platos disponibles y sus precios en soles",
            "parameters": {"type": "object", "properties": {}},
        },
    }
]

PREGUNTA = "hola, ¿qué platos tienen y cuál es el más barato?"

messages = [
    {"role": "system", "content": "Eres el asistente de La Esquina. Responde corto."},
    {"role": "user", "content": PREGUNTA},
]

respuesta = client.chat.completions.create(
    model=MODELO,
    messages=messages,
    tools=TOOLS,
    reasoning_effort="none",
)

mensaje = respuesta.choices[0].message

if not mensaje.tool_calls:
    print("La IA respondió directo:", mensaje.content)
else:
    messages.append(mensaje)

    for pedido_ia in mensaje.tool_calls:
        print(f"Paso 1: La IA no responde todavía. Pide ejecutar: {pedido_ia.function.name}({pedido_ia.function.arguments})")

        funcion = FUNCIONES[pedido_ia.function.name]
        resultado = funcion()
        print(f"Paso 2: Python ejecuta la función y obtiene: {resultado}")

        messages.append({
            "role": "tool",
            "tool_call_id": pedido_ia.id,
            "content": json.dumps(resultado, ensure_ascii=False),
        })

    respuesta = client.chat.completions.create(
        model=MODELO,
        messages=messages,
        tools=TOOLS,
        reasoning_effort="none",
    )

    print("Paso 3: La IA responde con la información obtenida:", respuesta.choices[0].message.content)