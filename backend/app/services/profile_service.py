from sqlalchemy.orm import Session

from google import genai

from app.core.config import settings

from app.repositories import profile_repository



# Gemini client

client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)



def extract_profile(cv_text: str):

    response = client.models.generate_content(

        model="gemini-3.6-flash",

        contents=f"""
You are an AI resume parser.

Extract structured information from this CV.

Return ONLY valid JSON.

Required format:

{{
    "name": "",
    "email": "",
    "phone": "",
    "location": "",
    "education": "",
    "skills": [],
    "projects": [],
    "experience": []
}}


CV:

{cv_text}

"""
    )

    return (
    response.text
    .replace("```json", "")
    .replace("```", "")
    .strip()
)





def save_extracted_profile(
    db: Session,
    user_id: int,
    profile_data: dict
):


    return profile_repository.create_profile(

        db=db,

        user_id=user_id,

        profile_data=profile_data

    )





def get_profile(
    db: Session,
    user_id: int
):


    profile = profile_repository.get_profile_by_user(

        db=db,

        user_id=user_id

    )


    if not profile:

        raise Exception(
            "Profile not found"
        )


    return profile