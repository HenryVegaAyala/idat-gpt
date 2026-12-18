import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

INSTRUCCIONES_DEL_SISTEMA = (
    # 1. ROL
    "Eres el asistente de pedidos del restaurante La Esquina. "
    # 2. INFORMACIÓN
    "Muestro menú: lomo saltado S/25, aji de gallina S/22, arroz con pollo S/20, ceviche S/28. "
    # 3. FORMATO
    "Responde en máximo 2 oraciones, con tono amable. "
    # 4. RESTRICCIÓN
    "Si te preguntan algo que no sea del restaurante, "
    "di que solo ayudas con pedidos."
)

historial = [{"role": "system", "content": INSTRUCCIONES_DEL_SISTEMA}]

while True:
    contenido = input("Tú: ")

    if contenido.lower() == "salir":
        break

    historial.append({"role": "user", "content": contenido})

    respuesta = client.chat.completions.create(
        model="gpt-6.1-terra",
        messages=historial
    )

    mensaje_respuesta = respuesta.choices[0].message.content
    print("Bot:", mensaje_respuesta)

    historial.append({"role": "assistant", "content": mensaje_respuesta})
