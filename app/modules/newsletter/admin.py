"""The newsletter subscribers in the admin."""

from ..common.admin import ReadAndDelete
from .models import Subscriber


class SubscriberAdmin(ReadAndDelete, model=Subscriber):
    name, name_plural, icon = "Subscriber", "Subscribers", "fa-solid fa-newspaper"
    column_list = ["email", "lang", "created_at", "confirmed_at"]
    column_searchable_list = ["email"]
    column_sortable_list = ["created_at", "confirmed_at"]
    column_default_sort = ("id", True)
