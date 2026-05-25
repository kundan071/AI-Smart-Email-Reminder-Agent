import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_email_message(name, event_type, message):
    prompt = f"""
Generate a short and friendly email message.

Name: {name}
Event Type: {event_type}
Message: {message}

Rules:
- Keep it professional and simple
- 3 to 5 lines only
- Do not add subject
- Do not add regards
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text