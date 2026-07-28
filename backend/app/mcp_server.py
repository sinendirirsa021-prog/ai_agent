"""Authenticated MCP tools for external LLM clients.

The outer MCP SDK implements JSON-RPC and Streamable HTTP session lifecycle.
Tool calls are scoped to a normal application access token; no database query is
exposed directly.
"""
from typing import Any

from mcp.server.fastmcp import FastMCP

from app.core.database import SessionLocal
from app.core.security import get_user_from_token
from app.repositories.form_session_repository import get_session
from app.services import form_service
from app.services.ai_service import generate_form
from app.services.conversation_service import answer_missing_field
from app.services.form_agent_service import fill_user_form

mcp = FastMCP("AI Form Agent", stateless_http=False)


def _user_id(access_token: str) -> int:
    db = SessionLocal()
    try:
        return get_user_from_token(db, access_token).id
    finally:
        db.close()


def _form_data(form: Any) -> dict[str, Any]:
    return {
        "id": form.id, "title": form.title, "description": form.description,
        "fields": [
            {"id": field.id, "label": field.label, "field_type": field.field_type, "required": field.required}
            for field in form.fields
        ],
    }


@mcp.tool()
def list_forms(access_token: str) -> list[dict[str, Any]]:
    """List forms available to an authenticated user."""
    _user_id(access_token)
    db = SessionLocal()
    try:
        return [_form_data(form) for form in form_service.get_all_forms(db)]
    finally:
        db.close()


@mcp.tool()
def create_form(access_token: str, title: str, description: str, fields: list[dict[str, Any]]) -> dict[str, Any]:
    """Create a form from fields containing label, field_type, and required."""
    _user_id(access_token)
    db = SessionLocal()
    try:
        return _form_data(form_service.create_new_form(db, title, description, fields))
    finally:
        db.close()


@mcp.tool()
def generate_form_from_prompt(access_token: str, prompt: str) -> dict[str, Any]:
    """Generate a form through the configured AI provider and save it."""
    _user_id(access_token)
    db = SessionLocal()
    try:
        return _form_data(form_service.create_ai_form(db, generate_form(prompt)))
    finally:
        db.close()


@mcp.tool()
def start_form_fill(access_token: str, form_id: int) -> dict[str, Any]:
    """Prefill a form from the authenticated user's profile."""
    user_id = _user_id(access_token)
    db = SessionLocal()
    try:
        return fill_user_form(db, user_id, form_id)
    finally:
        db.close()


@mcp.tool()
def answer_form_question(access_token: str, session_id: int, answer: str) -> dict[str, Any]:
    """Answer the next missing field in the caller's form session."""
    user_id = _user_id(access_token)
    db = SessionLocal()
    try:
        session = get_session(db, session_id)
        if not session or session.user_id != user_id:
            raise ValueError("Form session not found")
        return answer_missing_field(db, session_id, answer)
    finally:
        db.close()


mcp_app = mcp.streamable_http_app()
