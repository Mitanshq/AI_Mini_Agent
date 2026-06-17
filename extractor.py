import json

from google import genai

from config import API_KEY


client = genai.Client(
    api_key=API_KEY
)


def extract_information(text):

    prompt = f"""
Extract the following fields:

- name
- age
- city

Return ONLY valid JSON.

Do not use markdown.

Do not add explanations.

Text:
{text}
"""

    try:

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:

        return json.dumps(
            {
                "error": str(e)
            }
        )