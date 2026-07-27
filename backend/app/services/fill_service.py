import json

from app.services.ai_service import client


def fill_form(
    profile: dict,
    form: dict
):
    prompt = f"""
You are an AI form filling assistant.

PROFILE
{json.dumps(profile, indent=2)}

FORM
{json.dumps(form, indent=2)}

Fill the form using ONLY the profile information.

Return ONLY valid JSON in this format:

{{
    "filled_fields": {{
        "Field Name": "Value"
    }},
    "missing_fields": [
        "Field Name"
    ]
}}

Do not explain anything.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    text = response.text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "").replace("```", "").strip()

    elif text.startswith("```"):
        text = text.replace("```", "").strip()

    return json.loads(text)