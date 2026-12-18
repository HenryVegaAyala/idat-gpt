import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------------------------------------------------------------
# 1. DATOS: el menú vive en nuestro código, NO en el prompt
# ---------------------------------------------------------------
MENU = {
    "lomo saltado": 25,
    "ají de gallina": 22,
    "arroz con pollo": 20,
    "ceviche": 28,
}

# ---------------------------------------------------------------
# 2. FUNCIONES: lo que nuestro programa sabe hacer
# ---------------------------------------------------------------
def consultar_menu():
    return MENU


def calcular_total(plato, cantidad):
    if plato not in MENU:
        return {"error": f"'{plato}' no está en el menú"}
    return {"plato": plato, "cantidad": cantidad, "total": MENU[plato] * cantidad}


def ejecutar(nombre_accion, args):
    match nombre_accion:
        case "consultar_menu":
            return consultar_menu()
        case "calcular_total":
            return calcular_total(args["plato"], args["cantidad"])
        case _:
            raise ValueError(f"Acción no reconocida: {nombre_accion}")


# ---------------------------------------------------------------
# 3. TOOLS: le describimos al modelo qué funciones puede pedir
#    (el modelo NO las ejecuta, solo nos dice cuál usar y con qué datos)
# ---------------------------------------------------------------
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "consultar_menu",
            "description": "Devuelve los platos del restaurante con sus precios en soles.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_total",
            "description": "Calcula cuánto cuesta pedir cierta cantidad de un plato.",
            "parameters": {
                "type": "object",
                "properties": {
                    "plato": {"type": "string", "description": "Nombre del plato, ej: ceviche"},
                    "cantidad": {"type": "integer", "description": "Cuántos platos quiere"},
                },
                "required": ["plato", "cantidad"],
            },
        },
    },
]

INSTRUCCIONES_DEL_SISTEMA = (
    "Eres el asistente de pedidos del restaurante La Esquina. "
    "Usa las herramientas para consultar el menú y calcular precios; nunca inventes precios. "
    "Responde en máximo 2 oraciones, con tono amable. "
    "Si te preguntan algo que no sea del restaurante, di que solo ayudas con pedidos."
)


# ---------------------------------------------------------------
# 4. CHAT: el bucle de conversación
# ---------------------------------------------------------------
def main():
    historial = [{"role": "system", "content": INSTRUCCIONES_DEL_SISTEMA}]

    while True:
        contenido = input("Tú: ")
        if contenido.lower() == "salir":
            break

        historial.append({"role": "user", "content": contenido})

        # Paso A: le preguntamos al modelo (y le mostramos las tools)
        respuesta = client.chat.completions.create(
            model="gpt-6.1-terra",
            messages=historial,
            tools=TOOLS,
            reasoning_effort="none",  # necesario para usar tools en chat.completions
        )
        mensaje = respuesta.choices[0].message

        # Paso B: ¿el modelo pidió usar alguna tool?
        while mensaje.tool_calls:
            historial.append(mensaje)  # guardamos su pedido

            for llamada in mensaje.tool_calls:
                nombre = llamada.function.name
                args = json.loads(llamada.function.arguments)
                print(f"   [tool] {nombre}({args})")  # para ver qué pasa por dentro

                resultado = ejecutar(nombre, args)  # NOSOTROS ejecutamos la función

                # le devolvemos el resultado al modelo
                historial.append({
                    "role": "tool",
                    "tool_call_id": llamada.id,
                    "content": json.dumps(resultado, ensure_ascii=False),
                })

            # Paso C: el modelo lee los resultados y responde (o pide otra tool)
            respuesta = client.chat.completions.create(
                model="gpt-6.1-terra",
                messages=historial,
                tools=TOOLS,
            reasoning_effort="none",  # necesario para usar tools en chat.completions
            )
            mensaje = respuesta.choices[0].message

        # Paso D: respuesta final en texto
        print("Bot:", mensaje.content)
        historial.append({"role": "assistant", "content": mensaje.content})


if __name__ == "__main__":
    main()
