"""The table of the contact messages, and the input of the form."""

from typing import Annotated

from pydantic import field_validator
from sqlmodel import Field, SQLModel

from ...infrastructure.db import now
from ..common.forms import Email, Form, line, paragraph


class Lead(SQLModel, table=True):
    """A message from the contact form."""

    id: int | None = Field(default=None, primary_key=True)
    created_at: str = Field(default_factory=now, index=True)
    lang: str = "en"
    subject: str
    name: str
    email: str
    phone: str | None = None
    message: str


class ContactIn(Form):
    subject: Annotated[str, line(3, 120)]
    name: Annotated[str, line(2, 80)]
    email: Email
    phone: Annotated[str, line(0, 30)] = ""
    message: Annotated[str, paragraph(10, 5000)]

    @field_validator("phone")
    @classmethod
    def _phone(cls, v: str) -> str:
        if v and sum(c.isdigit() for c in v) < 8:
            raise ValueError("phone needs 8+ digits")
        if v and not all(c.isdigit() or c in " +()-." for c in v):
            raise ValueError("invalid phone")
        return v
