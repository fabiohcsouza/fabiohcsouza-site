"""Reads and writes of the contact messages."""

from sqlmodel import Session, col, func, select

from .models import ContactIn, Lead


def save_lead(session: Session, form: ContactIn, lang: str) -> Lead:
    lead = Lead(lang=lang, **form.model_dump(include={"subject", "name", "email", "message"}), phone=form.phone or None)
    session.add(lead)
    session.commit()
    session.refresh(lead)
    return lead


def latest_leads(session: Session, n: int) -> list[Lead]:
    return list(session.exec(select(Lead).order_by(col(Lead.id).desc()).limit(n)))


def count_leads(session: Session) -> int:
    return session.exec(select(func.count()).select_from(Lead)).one()
