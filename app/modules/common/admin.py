"""What the admin allows on every table (read and delete), and how it shows a date."""

from datetime import datetime
from zoneinfo import ZoneInfo

from sqladmin import ModelView

OWNER_TIME = ZoneInfo("America/Sao_Paulo")


def when(row, column: str) -> str:  # noqa: ANN001
    """The time in the owner's zone: the database keeps UTC."""
    value = getattr(row, column)
    return datetime.fromisoformat(value).astimezone(OWNER_TIME).strftime("%d/%m/%Y %H:%M") if value else ""


class ReadAndDelete(ModelView):
    can_create = can_edit = can_export = False
    page_size = 25
