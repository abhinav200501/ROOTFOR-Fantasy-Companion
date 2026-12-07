from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL

def get_client():
    if not GROQ_API_KEY:
        return None
    return Groq(api_key=GROQ_API_KEY)

def chat(messages):
    client = get_client()
    if client is None:
        return "Add GROQ_API_KEY to your .env file to enable AI explanations."
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        temperature=0.3,
    )
    return response.choices[0].message.content
