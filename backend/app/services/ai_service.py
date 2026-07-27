import json

from google import genai

from app.core.config import settings


client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)


def generate_form(prompt: str):
    """
    Generate a dynamic form using Gemini AI.
    Returns a Python dictionary.
    """

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=f"""
You are an expert form designer.

Create a dynamic form based on this request:

{prompt}

Rules:
- Return ONLY JSON.
- Do not include markdown.
- Do not include explanations.
- Every field must have:
    label
    field_type
    required

JSON format:

{{
    "title": "Form title",
    "description": "Form description",
    "fields": [
        {{
            "label": "Full Name",
            "field_type": "text",
            "required": true
        }},
        {{
            "label": "Email",
            "field_type": "email",
            "required": true
        }}
    ]
}}
"""
    )


    try:
        form_data = json.loads(response.text)

    except json.JSONDecodeError:
        raise Exception(
            "Gemini returned invalid JSON"
        )


    # Validation

    if "title" not in form_data:
        raise Exception(
            "Generated form missing title"
        )


    if "fields" not in form_data:
        raise Exception(
            "Generated form missing fields"
        )


    for field in form_data["fields"]:

        required_keys = [
            "label",
            "field_type",
            "required"
        ]

        for key in required_keys:

            if key not in field:
                raise Exception(
                    f"Field missing {key}"
                )


    return form_data