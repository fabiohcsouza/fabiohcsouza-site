"""The e-mail with the confirmation link of a new subscriber."""

import logging

from sqlmodel import Session

from ...infrastructure import mail
from ...infrastructure.config import Settings
from ...infrastructure.queue import Ctx
from .links import link
from .models import Subscriber

log = logging.getLogger("app.newsletter")


async def send_confirmation(subscriber_id: int, ctx: Ctx) -> None:
    settings: Settings = ctx.state.settings
    with Session(ctx.state.engine) as s:
        sub = s.get(Subscriber, subscriber_id)
    if sub is None or sub.confirmed_at:
        return
    confirm_url = link(settings, "/subscribe/confirm", "confirm", sub)
    if not settings.production:
        log.info("subscriber #%s: confirm at %s", sub.id, confirm_url)  # development: no mail server needed to try it
    subject, body = mail.compose("confirm", sub.lang, blog=settings.site_host("blog"), link=confirm_url)
    try:
        await mail.send_email(settings, sub.email, subject, body)
    except mail.ProviderError as e:
        log.error("subscriber #%s: confirmation not sent (%s)", sub.id, e)
        raise
