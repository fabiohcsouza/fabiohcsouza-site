"""The newsletter subscribers in the admin."""

from ..common.admin import ReadAndDelete, when
from .models import Subscriber


class SubscriberAdmin(ReadAndDelete, model=Subscriber):
    name, name_plural, icon = "Subscriber", "Subscribers", "fa-solid fa-newspaper"
    column_list = ["email", "lang", "created_at", "confirmed_at"]
    column_formatters = column_formatters_detail = {"created_at": when, "confirmed_at": when}
    column_searchable_list = ["email"]
    column_sortable_list = ["created_at", "confirmed_at"]
    column_default_sort = ("id", True)
