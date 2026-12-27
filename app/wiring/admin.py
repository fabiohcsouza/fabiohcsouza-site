"""The admin's views, in menu order."""

from sqladmin import ModelView

from ..modules.contact.admin import LeadAdmin
from ..modules.newsletter.admin import SubscriberAdmin

VIEWS: tuple[type[ModelView], ...] = (LeadAdmin, SubscriberAdmin)
