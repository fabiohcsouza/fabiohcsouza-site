"""The background tasks: the site queues them by name, the worker runs them."""

from ..modules.contact.tasks import notify_owner
from ..modules.newsletter.tasks import send_confirmation

TASKS = {"notify_owner": notify_owner, "send_confirmation": send_confirmation}
