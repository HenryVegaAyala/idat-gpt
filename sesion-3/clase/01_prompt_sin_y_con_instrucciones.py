# Ejemplo: Asistente con y sin instrucciones

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODELO = "gpt-6.1-terra"

SIN_INSTRUCCIONES = "Eres un asistente de restaurante."

CON_INSTRUCCIONES = (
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

PREGUNTAS = [
    "¿Cuánto cuesta el ceviche?",  # ¿conoce los precios reales?
    "¿Qué me recomiendas para almorzar?",  # ¿recomienda platos que sí existen?
    "¿Quién ganó el último mundial?",  # ¿respeta la restricción?
]


def preguntar(instrucciones, pregunta):
    response = client.chat.completions.create(
        model=MODELO,
        messages=[
            {"role": "system", "content": instrucciones},
            {"role": "user", "content": pregunta},
        ]
    )

    return response.choices[0].message.content


for numero, consulta in enumerate(PREGUNTAS, start=1):
    print(f"Pregunta {numero}: {consulta}")
    print("❌ SIN instrucciones:")
    print(preguntar(SIN_INSTRUCCIONES, consulta))
    print("✅ CON instrucciones:")
    print(preguntar(CON_INSTRUCCIONES, consulta))
    print("")
