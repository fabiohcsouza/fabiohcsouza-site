"""The contact messages in the admin."""

from markupsafe import Markup

from ..common.admin import ReadAndDelete
from .models import Lead


def message(lead: Lead, _column) -> Markup:  # noqa: ANN001
    """The text with its line breaks; `format` escapes it."""
    return Markup('<div style="white-space: pre-wrap">{}</div>').format(lead.message)


class LeadAdmin(ReadAndDelete, model=Lead):
    name, name_plural, icon = "Message", "Messages", "fa-solid fa-envelope"
    column_list = ["created_at", "name", "email", "subject"]
    column_details_list = ["created_at", "name", "email", "phone", "lang", "subject", "message"]
    column_formatters_detail = {"message": message}
    column_searchable_list = ["name", "email", "subject", "message"]
    column_sortable_list = ["created_at"]
    column_default_sort = ("id", True)
