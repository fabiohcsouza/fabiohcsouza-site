"""The blog's newsletter: new posts by e-mail, double opt-in. Posts go out by hand: `python -m app send-post <slug>`.

    POST /api/subscribe     saves the address and queues the e-mail with a confirmation link (tasks.py)
    /subscribe/confirm      a button; only the POST confirms (mail scanners open every link with a GET)
    /unsubscribe            a button; the POST deletes the address. Mail clients POST here too (RFC 8058 one-click),
                            so the Origin check skips it: the signed link is the guard (links.py)

Answers never tell whether an address is subscribed."""

from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, Request
from sqlmodel import Session

from ..common.deps import EngineDep, SettingsDep, Submit, Submitted, done, maintenance, newsletter_on, render_page
from . import crud
from .models import SubscribeIn

api = APIRouter(prefix="/api", dependencies=[Depends(maintenance)])
router = APIRouter(dependencies=[Depends(maintenance)])  # the pages the e-mails link to: not in the sitemap


@api.post("/subscribe", dependencies=[Depends(newsletter_on)])
def subscribe(request: Request, form: Annotated[Submitted[SubscribeIn], Depends(Submit(SubscribeIn, "subscribe"))],
              engine: EngineDep, tasks: BackgroundTasks):
    if not form.data.is_bot:
        with Session(engine) as s:
            if sub := crud.subscribe(s, form.data.email, request.state.lang):
                tasks.add_task(request.app.state.queue.put, "send_confirmation", sub.id)
    return done(request, form, "/subscribe?sent=1")


def _page(request: Request, state: str, status: int = 200, **context):
    return render_page(request, "blog/newsletter.html", status, nav="/subscribe", state=state, **context)


@router.get("/subscribe/confirm")
def confirm_page(request: Request, settings: SettingsDep, engine: EngineDep, id: int = 0, t: str = ""):
    with Session(engine) as s:
        sub = crud.signed_subscriber(s, settings, "confirm", id, t)
    return _page(request, "confirm", id=id, t=t) if sub else _page(request, "invalid", 400)


@router.post("/subscribe/confirm")
def confirm(request: Request, settings: SettingsDep, engine: EngineDep, id: int = 0, t: str = ""):
    with Session(engine) as s:
        if (sub := crud.signed_subscriber(s, settings, "confirm", id, t)) is None:
            return _page(request, "invalid", 400)
        crud.confirm(s, sub)
    return _page(request, "confirmed")


@router.get("/unsubscribe")
def unsubscribe_page(request: Request, settings: SettingsDep, engine: EngineDep, id: int = 0, t: str = ""):
    with Session(engine) as s:
        sub = crud.signed_subscriber(s, settings, "unsubscribe", id, t)
    return _page(request, "unsubscribe", id=id, t=t) if sub else _page(request, "invalid", 400)


@router.post("/unsubscribe")
def unsubscribe(request: Request, settings: SettingsDep, engine: EngineDep, id: int = 0, t: str = ""):
    with Session(engine) as s:
        if (sub := crud.signed_subscriber(s, settings, "unsubscribe", id, t)) is None:
            return _page(request, "invalid", 400)
        crud.unsubscribe(s, sub)
    return _page(request, "unsubscribed")
