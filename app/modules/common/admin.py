"""What the admin allows on every table: read and delete."""

from sqladmin import ModelView


class ReadAndDelete(ModelView):
    can_create = can_edit = can_export = False
    page_size = 25
