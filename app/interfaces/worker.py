"""The worker: sends the queued e-mails of one site, and queues again the ones whose wait is over.

Run: `task worker`, or `taskiq worker app.interfaces.worker:worker_broker --workers 1`. One worker process per site:
each one runs a scheduler, and two would queue the same retry twice."""

import asyncio
import logging

from taskiq import AsyncBroker, TaskiqEvents, TaskiqState
from taskiq.api import run_scheduler_task

from ..infrastructure.config import LOG_FORMAT, get_settings
from ..infrastructure.db import connect
from ..infrastructure.queue import make_broker
from ..wiring.tasks import TASKS


async def start_scheduler(state: TaskiqState) -> None:
    state.scheduling = asyncio.create_task(run_scheduler_task(state.scheduler))  # kept: a task nobody holds can vanish


def worker_broker() -> AsyncBroker:
    """The site applies the migrations, not the worker."""
    logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)  # taskiq sets up logging in its parent process only
    settings = get_settings()
    if not settings.redis_url:
        raise SystemExit("the worker needs REDIS_URL: without it the site sends the e-mails itself")
    broker = make_broker(settings, connect(settings.database_url), TASKS)
    broker.add_event_handler(TaskiqEvents.WORKER_STARTUP, start_scheduler)
    return broker
