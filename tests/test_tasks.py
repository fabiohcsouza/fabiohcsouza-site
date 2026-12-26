"""The mail queue. tests/test_portfolio.py and test_blog.py cover the forms with the in-process broker."""

import logging

import pytest
from redis.exceptions import ConnectionError as RedisDown
from sqlmodel import Session
from taskiq.exceptions import TaskiqError
from taskiq_redis import RedisStreamBroker

from app.infrastructure import mail, queue
from app.infrastructure.db import make_engine, now
from app.modules.contact.models import Lead
from app.modules.newsletter.models import Subscriber
from app.wiring.tasks import TASKS

LEAD = {"subject": "Hi", "name": "Ana", "email": "ana@example.com", "message": "hello there"}


def _save(engine, row) -> int:
    with Session(engine) as s:
        s.add(row)
        s.commit()
        return row.id


@pytest.fixture
def outbox(monkeypatch) -> list[str]:
    sent = []

    async def fake(settings, to, subject, text, **kw):
        sent.append(subject)

    monkeypatch.setattr(mail, "send_email", fake)
    return sent


@pytest.fixture
def with_redis(settings, monkeypatch):
    monkeypatch.setattr(queue, "RECONNECT_SECONDS", 0)
    return settings.model_copy(update={"redis_url": "redis://localhost:6379/0", "site": "portfolio"})


async def test_rows_that_no_longer_need_an_e_mail_are_skipped(settings, outbox):
    engine = make_engine(settings.database_url)
    mails = queue.MailQueue(settings, engine, TASKS)
    confirmed = _save(engine, Subscriber(email="a@example.com", confirmed_at=now()))
    await mails.put("notify_owner", 99)  # deleted while it waited
    await mails.put("send_confirmation", 99)
    await mails.put("send_confirmation", confirmed)
    assert outbox == []
    await mails.put("notify_owner", _save(engine, Lead(**LEAD)))
    assert outbox == ["Contact: Hi"]


async def test_the_queue_holds_the_row_id_and_nothing_personal(with_redis, monkeypatch):
    kicked, down = [], [RedisDown()]  # the first try fails: Redis is restarting

    async def kick(self, message):
        if not down:
            kicked.append(message)
            return
        raise down.pop()

    monkeypatch.setattr(RedisStreamBroker, "kick", kick)
    engine = make_engine(with_redis.database_url)
    mails = queue.MailQueue(with_redis, engine, TASKS)
    assert not mails.ready.is_set()  # what is queued before Redis answers waits
    mails.ready.set()
    lead_id = _save(engine, Lead(**LEAD))
    await mails.put("notify_owner", lead_id)
    assert len(kicked) == 1 and mails.broker.formatter.loads(kicked[0].message).args == [lead_id]
    assert not [v for v in LEAD.values() if v.encode() in kicked[0].message]


async def test_a_task_nobody_listed_fails_at_once(settings):
    mails = queue.MailQueue(settings, make_engine(settings.database_url), TASKS)
    with pytest.raises(TaskiqError):  # not an endless "trying again"
        await mails.put("notify_ownr", 1)


async def test_the_site_waits_for_redis(with_redis, monkeypatch, caplog):
    answers = [RedisDown("redis://user:secret@host"), None]

    async def startup(self):
        if error := answers.pop(0):
            raise error

    monkeypatch.setattr(RedisStreamBroker, "startup", startup)
    mails = queue.MailQueue(with_redis, make_engine(with_redis.database_url), TASKS)
    with caplog.at_level(logging.WARNING):
        await mails.connect()
    assert mails.ready.is_set() and "ConnectionError" in caplog.text and "secret" not in caplog.text
