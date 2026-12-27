"""The admin: contact messages and newsletter subscribers, to read and delete. Its own app and container, not a
route of the sites.

There is no login: the container listens on the server's 127.0.0.1 only and is reached through SSH (docs/deploy.md).
Never point the Cloudflare Tunnel at it. The host check stops a web page open in the same browser from reading it
through DNS rebinding; deletes are DELETE requests, which another origin cannot send.
Run: `task admin`, or `uvicorn app.interfaces.admin:create_admin --factory`."""

from pydantic_settings import BaseSettings
from sqladmin import Admin
from sqlalchemy.orm import sessionmaker
from sqlmodel import Session
from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.responses import PlainTextResponse, RedirectResponse
from starlette.routing import Route

from ..infrastructure.config import LOCAL_DATABASE
from ..infrastructure.db import make_engine
from ..modules.contact.models import Lead
from ..modules.newsletter.models import Delivery, Subscriber
from ..wiring.admin import VIEWS


class AdminSettings(BaseSettings):
    """Only the two databases: the admin container gets none of the sites' secrets."""

    portfolio_database_url: str = LOCAL_DATABASE
    blog_database_url: str = LOCAL_DATABASE


def healthz(_request) -> PlainTextResponse:  # noqa: ANN001
    return PlainTextResponse("ok")


def home(_request) -> RedirectResponse:  # noqa: ANN001
    return RedirectResponse("/admin/lead/list")


def create_admin(settings: AdminSettings | None = None) -> Starlette:
    settings = settings or AdminSettings()
    portfolio, blog = make_engine(settings.portfolio_database_url), make_engine(settings.blog_database_url)
    app = Starlette(routes=[Route("/healthz", healthz), Route("/", home)],
                    middleware=[Middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1"])])
    sessions = sessionmaker(class_=Session, binds={Lead: portfolio, Subscriber: blog, Delivery: blog})
    admin = Admin(app, session_maker=sessions, title="fabiohcsouza.dev")
    for view in VIEWS:
        admin.add_view(view)
    return app
