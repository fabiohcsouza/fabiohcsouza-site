"""The e-mail that tells the owner about a contact message."""

import logging

from sqlmodel import Session

from ...infrastructure import mail
from ...infrastructure.config import Settings
from ...infrastructure.queue import Ctx
from .models import Lead

log = logging.getLogger("app.contact")


async def notify_owner(lead_id: int, ctx: Ctx) -> None:
    settings: Settings = ctx.state.settings
    with Session(ctx.state.engine) as s:
        lead = s.get(Lead, lead_id)
    if lead is None:  # deleted while it waited
        return
    try:
        await mail.send_email(settings, settings.owner_email, *mail.compose("lead", lead=lead), reply_to=lead.email)
    except mail.ProviderError as e:
        log.error("lead #%s is saved but its e-mail was not sent (%s): read it with `python -m app leads`", lead_id, e)
        raise
