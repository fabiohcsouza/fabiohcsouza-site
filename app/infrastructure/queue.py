"""The mail queue (Taskiq over Redis): the broker, and the site's end of it.

    form → row saved in SQLite → MailQueue.put → Redis → the worker (app.interfaces.worker) → SMTP

A message in the queue carries the row's id only, never a name, an address or a text. Each site has its own database, so
it has its own queue and worker. When the mail server fails, the task waits in Redis and runs again.
Without REDIS_URL (development, tests) the task runs in the site's process, once."""

import asyncio
import logging
from collections.abc import Callable, Mapping
from typing import Annotated

from redis.exceptions import RedisError
from sqlalchemy import Engine
from taskiq import AsyncBroker, Context, InMemoryBroker, SmartRetryMiddleware, TaskiqDepends, TaskiqScheduler
from taskiq.exceptions import TaskiqError
from taskiq.kicker import AsyncKicker
from taskiq.serializers import JSONSerializer
from taskiq_redis import ListRedisScheduleSource, RedisStreamBroker

from .config import Settings

log = logging.getLogger("app.queue")
ATTEMPTS = 12
RETRY_SECONDS = 300
RECONNECT_SECONDS = 5
CONNECTION = (RedisError, OSError)  # what fails while Redis is away
KEPT = 10_000  # entries in the stream: Redis keeps the delivered ones until newer ones push them out

Ctx = Annotated[Context, TaskiqDepends()]  # a task's settings and engine: ctx.state


def make_broker(settings: Settings, engine: Engine, tasks: Mapping[str, Callable]) -> AsyncBroker:
    if settings.redis_url:
        queue = f"mail.{settings.site or 'all'}"
        # JSON: the default is pickle, which runs whatever code it finds in Redis
        retries = ListRedisScheduleSource(settings.redis_url, prefix=f"{queue}.retry", serializer=JSONSerializer())
        broker: AsyncBroker = RedisStreamBroker(  # a stream, not a list: a message leaves the queue once its task ends
            settings.redis_url, queue_name=queue, consumer_group_name="workers", consumer_id="0", maxlen=KEPT,
            socket_connect_timeout=RECONNECT_SECONDS,
        ).with_middlewares(SmartRetryMiddleware(default_retry_count=ATTEMPTS, default_retry_label=True,
                                                default_delay=RETRY_SECONDS, schedule_source=retries))
        broker.state.scheduler = TaskiqScheduler(broker, [retries])  # the worker runs it: it queues what waited long enough
    else:
        broker = InMemoryBroker(await_inplace=True)
    broker.state.settings, broker.state.engine = settings, engine
    for name, task in tasks.items():  # not task.__name__: registering a function renames it
        broker.register_task(task, task_name=name)
    return broker


class MailQueue:
    """The site's end of the queue. The site starts and answers without Redis; what it queues meanwhile waits here."""

    def __init__(self, settings: Settings, engine: Engine, tasks: Mapping[str, Callable]) -> None:
        self.broker = make_broker(settings, engine, tasks)
        self.ready = asyncio.Event()
        if not settings.redis_url:
            self.ready.set()

    async def connect(self) -> None:
        while not self.ready.is_set():
            try:
                await self.broker.startup()
                self.ready.set()
            except CONNECTION as e:
                log.warning("Redis is not reachable (%s), trying again", type(e).__name__)
                await asyncio.sleep(RECONNECT_SECONDS)

    async def put(self, task: str, row_id: int | None) -> None:
        """Runs after the answer (a background task), so the visitor never waits for Redis nor sees it fail.
        shortcut: what waits here is lost if the site stops first (the row stays); an outbox table would close that."""
        await self.ready.wait()
        while True:
            try:
                await AsyncKicker(task_name=task, broker=self.broker, labels={}).kiq(row_id)
                return
            except TaskiqError as e:
                if not isinstance(e.__cause__, CONNECTION):  # a task that wiring/tasks.py does not name, for example
                    raise
                log.warning("%s #%s is not queued yet (%s), trying again", task, row_id, type(e.__cause__).__name__)
                await asyncio.sleep(RECONNECT_SECONDS)
