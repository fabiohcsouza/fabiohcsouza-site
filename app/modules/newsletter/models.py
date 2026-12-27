"""The tables of the newsletter, and the input of the subscribe form."""

from sqlmodel import Field, SQLModel

from ...infrastructure.db import now
from ..common.forms import Email, Form


class Subscriber(SQLModel, table=True):
    """An address that asked for new posts. Only the address, its language and two dates."""

    id: int | None = Field(default=None, primary_key=True)
    email: str = Field(unique=True)
    lang: str = "en"
    created_at: str = Field(default_factory=now, index=True)
    confirmed_at: str | None = None


class Delivery(SQLModel, table=True):
    """A post e-mailed to a subscriber: send-post skips it next time (a failed run resumes, nobody gets it twice)."""

    slug: str = Field(primary_key=True)
    subscriber_id: int = Field(primary_key=True, foreign_key="subscriber.id", ondelete="CASCADE")
    sent_at: str = Field(default_factory=now)


class SubscribeIn(Form):
    email: Email
