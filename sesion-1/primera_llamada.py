from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.responses.create(
    model="gpt-6.1-terra",
    input="Explica qué es un token en una frase."
)

print(response.output_text)
