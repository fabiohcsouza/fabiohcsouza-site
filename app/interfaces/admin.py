"""The admin: contact messages and newsletter subscribers, to read and delete. Its own app and container, not a
route of the sites.

There is no login here: the container listens on the server's 127.0.0.1 only, reached through SSH or through a domain
behind Cloudflare Access, which asks for the login (docs/deploy.md). The host check stops a web page open in the same
browser from reading it through DNS rebinding; deletes are DELETE requests, which another origin cannot send, and no
site can show the admin in a frame to steal a click.
Run: `task admin`, or `uvicorn app.interfaces.admin:create_admin --factory`."""

from pydantic_settings import BaseSettings
from sqladmin import Admin
from sqlalchemy.orm import sessionmaker
from sqlmodel import Session
from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.responses import PlainTextResponse, RedirectResponse
from starlette.routing import Route

from ..infrastructure.config import LOCAL_DATABASE
from ..infrastructure.db import make_engine
from ..modules.contact.models import Lead
from ..modules.newsletter.models import Delivery, Subscriber
from ..wiring.admin import VIEWS


class AdminSettings(BaseSettings):
    """Only the two databases and its domain: the admin container gets none of the sites' secrets."""

    portfolio_database_url: str = LOCAL_DATABASE
    blog_database_url: str = LOCAL_DATABASE
    admin_host: str = "localhost"  # admin.example.com, once Cloudflare Access is in front of it


def healthz(_request) -> PlainTextResponse:  # noqa: ANN001
    return PlainTextResponse("ok")


def home(_request) -> RedirectResponse:  # noqa: ANN001
    return RedirectResponse("/admin/lead/list")


async def deny_framing(request, call_next):  # noqa: ANN001, ANN201
    response = await call_next(request)
    response.headers["X-Frame-Options"] = "DENY"
    return response


def create_admin(settings: AdminSettings | None = None) -> Starlette:
    settings = settings or AdminSettings()
    portfolio, blog = make_engine(settings.portfolio_database_url), make_engine(settings.blog_database_url)
    app = Starlette(routes=[Route("/healthz", healthz), Route("/", home)],
                    middleware=[Middleware(TrustedHostMiddleware, allowed_hosts=[settings.admin_host, "localhost", "127.0.0.1"]),
                                Middleware(BaseHTTPMiddleware, dispatch=deny_framing)])
    sessions = sessionmaker(class_=Session, binds={Lead: portfolio, Subscriber: blog, Delivery: blog})
    admin = Admin(app, session_maker=sessions, title="fabiohcsouza.dev")
    for view in VIEWS:
        admin.add_view(view)
    return app
