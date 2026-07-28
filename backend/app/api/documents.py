from fastapi import APIRouter, UploadFile, File, Depends

from sqlalchemy.orm import Session

import json


from app.core.database import get_db

from app.services.document_service import extract_text_from_pdf

from app.services.profile_service import (
    extract_profile,
    save_extracted_profile
)
from app.core.security import get_current_user
from app.models.user import User



router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)



@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):


    # Extract text from CV

    cv_text = await extract_text_from_pdf(
        file
    )


    # Gemini extracts profile

    profile_response = extract_profile(
        cv_text
    )


    # Convert JSON string to dictionary

    profile_data = json.loads(
        profile_response
    )


    # Save profile

    saved_profile = save_extracted_profile(

        db=db,

        user_id=current_user.id,

        profile_data=profile_data

    )


    return {

        "message": "Document uploaded and profile saved successfully",

        "profile": {

            "id": saved_profile.id,

            "name": saved_profile.name,

            "email": saved_profile.email,

            "location": saved_profile.location

        }

    }
