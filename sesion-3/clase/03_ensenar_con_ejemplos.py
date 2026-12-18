import os
from email import message

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

INSTRUCCIONES = "Clasifica opiniones de clientes del restaurante La Esquina."

EJEMPLOS = [
    {"role": "user", "content": "El lomo saltado estuvo buenazo, vuelvo seguro."},
    {"role": "assistant", "content": "POSITIVA"},
    {"role": "user", "content": "Esperé 50 minutos y la comida no llegó."},
    {"role": "assistant", "content": "NEGATIVA"},
    {"role": "user", "content": "Pedí un ceviche, no fue de mi agrado."},
    {"role": "assistant", "content": "NEUTRA"}
]

OPINIONES = [
    "Todo delicioso y el mozo muy atento. ¡10 de 10!",
    "Me trajeron el plato equivocado y nadie se disculpó.",
    "Fui el martes al mediodía con mi hermano.",
]


def clasificar(opinion, usar_ejemplos):
    mensajes = [{"role": "system", "content": INSTRUCCIONES}]

    if usar_ejemplos:
        mensajes += EJEMPLOS

    mensajes.append({"role": "user", "content": opinion})

    respuesta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=mensajes,
        temperature=0 # No va a tener creatividad, va a responder lo mismo para la misma opinión
    )

    return respuesta.choices[0].message.content.strip()


for opinion in OPINIONES:
    print("=" * 70)
    print("OPINIÓN:", opinion)
    print("  SIN ejemplos ->", clasificar(opinion, usar_ejemplos=False))
    print("  CON ejemplos ->", clasificar(opinion, usar_ejemplos=True))