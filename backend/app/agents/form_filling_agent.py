import json

from google import genai

from app.core.config import settings


client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)



def fill_form(profile, form):


    response = client.models.generate_content(

        model="gemini-3.6-flash",

        contents=f"""

You are an intelligent form filling agent.

Your job is to fill a form using a user profile.

Rules:

1. Match profile information to form fields.
2. Do not invent information.
3. If information is missing, return it in missing_fields.


USER PROFILE:

{json.dumps(profile, indent=2)}


FORM:

{json.dumps(form, indent=2)}


Return ONLY JSON:


Example:

{{
 "filled_fields": {{
    "Full Name":"John Doe",
    "Email":"john@gmail.com"
 }},
 "missing_fields":[
    "Phone Number"
 ]
}}

"""

    )


    return response.text