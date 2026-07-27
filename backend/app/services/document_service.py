import os

from app.parsers.pdf_parser import extract_text_from_pdf
from app.services.profile_service import extract_profile


UPLOAD_DIR = "uploads"


os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)



def process_document(file):

    file_path = f"{UPLOAD_DIR}/{file.filename}"


    with open(
        file_path,
        "wb"
    ) as buffer:

        buffer.write(
            file.file.read()
        )


    text = extract_text_from_pdf(
        file_path
    )


    profile = extract_profile(
        text
    )


    return {

        "filename": file.filename,

        "content": text,

        "profile": profile

    }