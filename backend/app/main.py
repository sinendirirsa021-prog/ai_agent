from fastapi import FastAPI

from app.core.database import Base, engine

# import ALL models
from app.models.user import User
from app.models.profile import Profile
from app.models.form import Form, FormField
from app.models.form_session import FormSession

from app.api.auth import router as auth_router
from app.api.users import router as users_router
from app.api.forms import router as forms_router
from app.api.ai import router as ai_router
from app.api.documents import router as document_router
from app.api.form_agent import router as form_agent_router
from app.api.conversation import router as conversation_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Form Agent"
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(forms_router)
app.include_router(ai_router)
app.include_router(document_router)
app.include_router(form_agent_router)
app.include_router(conversation_router)


@app.get("/")
def root():
    return {"message": "AI Form Agent API"}