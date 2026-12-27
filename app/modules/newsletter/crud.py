"""Reads and writes of the newsletter's tables."""

import hmac
from datetime import timedelta

from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, col, func, select

from ...infrastructure.config import Settings
from ...infrastructure.db import now
from . import links
from .models import Delivery, Subscriber

RESEND_AFTER = timedelta(minutes=10)  # a second subscribe of an unconfirmed address sends the link again after this


def subscribe(session: Session, email: str, lang: str) -> Subscriber | None:
    """The subscriber to e-mail a confirmation link to, or None: already confirmed, asked less than 10 minutes ago,
    or the same address saved by another request at this moment. The visitor gets the same answer either way."""
    sub = session.exec(select(Subscriber).where(Subscriber.email == email)).first()
    if sub and (sub.confirmed_at or sub.created_at > now(RESEND_AFTER)):
        return None
    if sub:  # never confirmed: maybe the first e-mail was lost; the 7 days start again
        sub.created_at = now()
    else:
        sub = Subscriber(email=email, lang=lang)
    session.add(sub)
    try:
        session.commit()
    except IntegrityError:  # a double submit: the other request saved the address and sends its link
        session.rollback()
        return None
    session.refresh(sub)
    return sub


def signed_subscriber(session: Session, settings: Settings, purpose: str, id: int, token: str) -> Subscriber | None:
    """The subscriber a newsletter link points to, if its signature matches."""
    sub = session.get(Subscriber, id) if id > 0 and len(token) == 32 else None
    return sub if sub and hmac.compare_digest(token, links.token(settings, purpose, sub)) else None


def confirm(session: Session, sub: Subscriber) -> None:
    sub.confirmed_at = sub.confirmed_at or now()
    session.add(sub)
    session.commit()


def unsubscribe(session: Session, sub: Subscriber) -> None:
    session.delete(sub)  # its deliveries go with it (ON DELETE CASCADE)
    session.commit()


def subscriber_counts(session: Session) -> tuple[int, int]:
    """(confirmed, unconfirmed)."""
    total = session.exec(select(func.count()).select_from(Subscriber)).one()
    confirmed = session.exec(select(func.count()).select_from(Subscriber).where(col(Subscriber.confirmed_at).is_not(None))).one()
    return confirmed, total - confirmed


def waiting_for(session: Session, slug: str) -> list[Subscriber]:
    """The confirmed subscribers who haven't got this post yet."""
    sent = select(Delivery.subscriber_id).where(Delivery.slug == slug)
    return list(session.exec(select(Subscriber).where(col(Subscriber.confirmed_at).is_not(None), col(Subscriber.id).not_in(sent))))


def record_delivery(session: Session, slug: str, sub: Subscriber) -> None:
    session.add(Delivery(slug=slug, subscriber_id=sub.id or 0))
    session.commit()
