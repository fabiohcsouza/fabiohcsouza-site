"""The ASGI app: the sites in SITE (one per container in production; both in development), picked by the Host header.

    Guard (app.infrastructure.security) → Host routing → portfolio sub-app | blog sub-app
                                                ├─ /assets  static/assets, shared by both
                                                └─ the site's routers (app.wiring.sites)

Background: the daily data retention purge (app.interfaces.privacy) and the connection to the mail queue
(app.infrastructure.queue).
Run: `python -m app serve`, or `uvicorn app.interfaces.main:create_app --factory`."""

import asyncio
import contextlib
import logging
from collections.abc import AsyncGenerator

from fastapi import APIRouter, FastAPI
from fastapi.responses import PlainTextResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import Engine
from starlette.routing import Host

from .. import content
from ..infrastructure import mail
from ..infrastructure.config import LOG_FORMAT, STATIC, Settings, get_settings
from ..infrastructure.db import make_engine
from ..infrastructure.queue import MailQueue
from ..infrastructure.security import Guard
from ..modules.common import errors
from ..modules.common.web import templates
from ..wiring.sites import PAGES, SITES
from ..wiring.tasks import TASKS
from . import privacy

log = logging.getLogger("app")
DAY = 24 * 3600
health = APIRouter()


@health.get("/healthz", include_in_schema=False)
def healthz():
    return PlainTextResponse("ok")


async def daily_purge(engine: Engine, sites: tuple[str, ...]) -> None:
    while True:
        try:
            log.info("retention: %d rows removed", await asyncio.to_thread(privacy.purge, engine, sites))
        except Exception:
            log.exception("retention purge failed")
        await asyncio.sleep(DAY)


@contextlib.asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    queue: MailQueue = app.state.queue
    tasks = [asyncio.create_task(daily_purge(app.state.engine, app.state.settings.sites)), asyncio.create_task(queue.connect())]
    yield
    for task in tasks:
        task.cancel()
    await queue.broker.shutdown()


def site_app(name: str, settings: Settings, engine: Engine, queue: MailQueue) -> FastAPI:
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None, exception_handlers=errors.HANDLERS)
    app.state.settings, app.state.engine, app.state.site, app.state.pages = settings, engine, name, PAGES[name]
    app.state.queue = queue
    app.mount("/assets", StaticFiles(directory=STATIC / "assets", follow_symlink=False), name="assets")
    for router in SITES[name]:
        app.include_router(router)
    return app


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()
    logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)
    engine = make_engine(settings.database_url)
    content.get(settings, drafts=not settings.production)  # fail at start on broken content, not on the first visit
    templates.auto_reload = mail.TEMPLATES.auto_reload = not settings.production  # production: no stat per template

    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None, lifespan=lifespan)
    app.state.settings, app.state.engine = settings, engine
    app.state.queue = queue = MailQueue(settings, engine, TASKS)
    app.include_router(health)
    for name in settings.sites:
        app.router.routes.append(Host(settings.site_host(name), app=site_app(name, settings, engine, queue)))
    app.add_middleware(Guard, settings=settings)  # runs before the Host routing
    return app
