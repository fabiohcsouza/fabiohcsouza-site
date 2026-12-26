"""The signed links of the newsletter's e-mails: HMAC over purpose, id and address with SECRET_KEY. They stop working
once the address is gone."""

import hashlib
import hmac

from ...infrastructure import i18n
from ...infrastructure.config import Settings
from .models import Subscriber


def token(settings: Settings, purpose: str, sub: Subscriber) -> str:
    message = f"{purpose}:{sub.id}:{sub.email}".encode()
    return hmac.new(settings.secret_key.encode(), message, hashlib.sha256).hexdigest()[:32]


def link(settings: Settings, path: str, purpose: str, sub: Subscriber) -> str:
    return f"{settings.blog_url}{i18n.prefix(sub.lang)}{path}?id={sub.id}&t={token(settings, purpose, sub)}"
