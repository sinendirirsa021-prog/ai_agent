from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.form import FormCreate, FormResponse
from app.services import form_service
from app.core.security import get_current_user
from app.models.user import User


router = APIRouter(
    prefix="/forms",
    tags=["Forms"]
)


@router.post(
    "/",
    response_model=FormResponse
)
def create_form(
    form: FormCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:
        return form_service.create_new_form(
            db=db,
            title=form.title,
            description=form.description,
            fields=form.fields
        )

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get(
    "/",
    response_model=list[FormResponse]
)
def get_forms(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return form_service.get_all_forms(db)


@router.get(
    "/{form_id}",
    response_model=FormResponse
)
def get_form(
    form_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:
        return form_service.get_single_form(
            db,
            form_id
        )

    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.delete(
    "/{form_id}"
)
def delete_form(
    form_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:
        return form_service.remove_form(
            db,
            form_id
        )

    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )
