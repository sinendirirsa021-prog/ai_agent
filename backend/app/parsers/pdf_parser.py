from pypdf import PdfReader
from fastapi import UploadFile
from io import BytesIO



async def extract_text_from_pdf(
    file: UploadFile
):

    # read uploaded file bytes
    contents = await file.read()


    # convert bytes into file-like object
    pdf_file = BytesIO(contents)


    # open pdf
    reader = PdfReader(pdf_file)


    text = ""


    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"


    return text