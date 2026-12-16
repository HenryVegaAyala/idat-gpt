import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.chat.completions.create(
    model="gpt-6.1-terra",
    messages=[
        {"role": "system", "content": "Eres una bodega."},
        {"role": "user", "content": "¿Tienes arroz?"}
    ]
)

print(response.choices[0].message.content)

print("Detalles")
print("Entrada: ", response.usage.prompt_tokens)
print("Salida: ", response.usage.completion_tokens)
print("Total: ", response.usage.total_tokens)