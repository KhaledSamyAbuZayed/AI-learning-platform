import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY is not loaded")

client = OpenAI(api_key=api_key)

def generate_response(prompt, lang="English"):
    system = "You are a helpful AI tutor."
    if lang == "Arabic":
        system = "أنت مساعد تعليمي ذكي وتجيب باللغة العربية فقط."

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt}
        ]
    )

    return response.output_text
