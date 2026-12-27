"""The personal data of every feature at once (LGPD): what is kept about an address, deleting it, and the retention
rules. Used by the command line and, once a day, by the sites."""

import time
from datetime import timedelta

from sqlalchemy import Engine
from sqlmodel import Session, col, delete, select

from ..infrastructure.db import now
from ..infrastructure.security import RateLimit
from ..modules.contact.models import Lead
from ..modules.newsletter.models import Delivery, Subscriber

KEEP_LEADS = timedelta(days=730)  # contact messages: 2 years
KEEP_UNCONFIRMED = timedelta(days=7)  # newsletter addresses never confirmed


# ---- a person's own data: `python -m app export|forget <email>`

def person(session: Session, email: str) -> dict[str, list[dict]]:
    """Everything kept about an address: its contact messages and its newsletter subscription."""
    email = email.strip().lower()
    leads = session.exec(select(Lead).where(Lead.email == email)).all()
    subs = session.exec(select(Subscriber).where(Subscriber.email == email)).all()
    sent = session.exec(select(Delivery).where(col(Delivery.subscriber_id).in_([s.id for s in subs]))).all()
    return {"contact": [x.model_dump() for x in leads], "newsletter": [x.model_dump() for x in subs],
            "posts_sent": [x.model_dump() for x in sent]}


def forget(session: Session, email: str) -> int:
    """Deletes everything kept about an address; returns how many rows went (deliveries go with the subscriber)."""
    email = email.strip().lower()
    n = session.exec(delete(Lead).where(col(Lead.email) == email)).rowcount  # type: ignore[call-overload]
    n += session.exec(delete(Subscriber).where(col(Subscriber.email) == email)).rowcount  # type: ignore[call-overload]
    session.commit()
    return n


# ---- data retention: at start, once a day, and with `python -m app purge`

def purge(engine: Engine, sites: tuple[str, ...]) -> int:
    """Old contact messages (portfolio), unconfirmed addresses (blog) and expired rate-limit counters. Returns how
    many rows went."""
    with Session(engine) as s:
        n = 0
        if "portfolio" in sites:
            n += s.exec(delete(Lead).where(col(Lead.created_at) < now(KEEP_LEADS))).rowcount  # type: ignore[call-overload]
        if "blog" in sites:
            old = col(Subscriber.confirmed_at).is_(None) & (col(Subscriber.created_at) < now(KEEP_UNCONFIRMED))
            n += s.exec(delete(Subscriber).where(old)).rowcount  # type: ignore[call-overload]
        n += s.exec(delete(RateLimit).where(col(RateLimit.window_end) <= time.time())).rowcount  # type: ignore[call-overload]
        s.commit()
    return n
