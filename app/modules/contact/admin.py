"""The contact messages in the admin."""

from urllib.parse import quote

from markupsafe import Markup

from ..common.admin import ReadAndDelete, when
from .models import Lead


def reply(lead: Lead, _column) -> Markup:  # noqa: ANN001
    """The address as a link that opens an answer with the subject filled in."""
    return Markup('<a href="mailto:{}?subject={}">{}</a>').format(quote(lead.email, safe="@"), quote(f"Re: {lead.subject}"), lead.email)


def preview(lead: Lead, _column) -> Markup:  # noqa: ANN001
    """The start of the text, on one line; `format` escapes it."""
    return Markup('<div class="text-truncate" style="max-width: 16rem">{}</div>').format(lead.message)


def message(lead: Lead, _column) -> Markup:  # noqa: ANN001
    """The text with its line breaks; `format` escapes it."""
    return Markup('<div style="white-space: pre-wrap">{}</div>').format(lead.message)


class LeadAdmin(ReadAndDelete, model=Lead):
    name, name_plural, icon = "Message", "Messages", "fa-solid fa-envelope"
    column_list = ["created_at", "name", "email", "subject", "message"]
    column_details_list = ["created_at", "name", "email", "phone", "lang", "subject", "message"]
    column_formatters = {"created_at": when, "email": reply, "message": preview}
    column_formatters_detail = {"created_at": when, "email": reply, "message": message}
    column_searchable_list = ["name", "email", "subject", "message"]
    column_sortable_list = ["created_at"]
    column_default_sort = ("id", True)
