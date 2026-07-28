from sqlalchemy.orm import Session

from app.repositories import user_repository
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)


def create_new_user(
    db: Session,
    email: str,
    password: str
):
    """
    Register a new user.
    """

    existing_user = user_repository.get_user_by_email(
        db,
        email
    )

    if existing_user:
        raise Exception("User already exists")

    hashed_password = hash_password(password)

    return user_repository.create_user(
        db=db,
        email=email,
        hashed_password=hashed_password
    )


def authenticate_user(
    db: Session,
    email: str,
    password: str
):
    """
    Verify a user's credentials and return a JWT token.
    """

    user = user_repository.get_user_by_email(
        db,
        email
    )

    if not user:
        raise Exception("Invalid email or password")

    if not verify_password(
        password,
        user.hashed_password
    ):
        raise Exception("Invalid email or password")

    access_token = create_access_token(
        {
            "sub": user.email
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id,
    }


def list_users(db: Session):
    """
    Return all users.
    """

    return user_repository.get_users(db)
