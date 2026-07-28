from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.database import Base, engine
from app.core.config import settings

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

try:
    from app.mcp_server import mcp_app
except ModuleNotFoundError:
    mcp_app = None


Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Run FastMCP's session manager within FastAPI's application lifespan."""
    if mcp_app:
        async with mcp_app.router.lifespan_context(mcp_app):
            yield
    else:
        yield

app = FastAPI(
    title="AI Form Agent",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[item.strip() for item in settings.FRONTEND_ORIGINS.split(",") if item.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(forms_router)
app.include_router(ai_router)
app.include_router(document_router)
app.include_router(form_agent_router)
app.include_router(conversation_router)
if mcp_app:
    # FastMCP's Streamable HTTP application already exposes its endpoint at
    # /mcp. Mounting at / would otherwise turn it into /mcp/mcp.
    app.mount("/", mcp_app)


@app.get("/")
def root():
    return {"message": "AI Form Agent API"}
