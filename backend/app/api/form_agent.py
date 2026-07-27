from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.services.form_agent_service import fill_user_form



router = APIRouter(
    prefix="/agent",
    tags=["Agent"]
)



@router.post("/fill-form/{user_id}/{form_id}")
def fill_form_endpoint(
    user_id: int,
    form_id: int,
    db: Session = Depends(get_db)
):

    try:

        result = fill_user_form(
            db,
            user_id,
            form_id
        )


        return {

            "message": "Form filled successfully",

            "result": result

        }


    except Exception as e:

        print("ERROR:", e)

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )