from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.services.form_agent_service import fill_user_form
from app.core.security import get_current_user
from app.models.user import User



router = APIRouter(
    prefix="/agent",
    tags=["Agent"]
)



@router.post("/fill-form/{user_id}/{form_id}")
def fill_form_endpoint(
    user_id: int,
    form_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:
        if current_user.id != user_id:
            raise HTTPException(status_code=403, detail="Cannot fill a form for another user")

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
