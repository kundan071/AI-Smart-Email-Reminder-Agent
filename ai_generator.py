import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_email_message(name, event_type, message):

    prompt = f"""
Generate a professional reminder.

Name: {name}
Event Type: {event_type}
Reminder: {message}

Rules:
- Friendly
- Professional
- Maximum 4 lines
- Do not write subject
- Do not write Regards
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text.strip()

    except Exception as e:

        print("Gemini unavailable. Using default reminder.")
        print(e)

        return f"""
Hi {name},

This is a reminder regarding your {event_type}.

{message}

Have a great day!
"""