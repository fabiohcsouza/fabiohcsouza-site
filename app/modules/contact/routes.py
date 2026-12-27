"""POST /api/contact on the portfolio: the message is saved, then queued to be e-mailed to the owner (tasks.py)."""

from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, Request

from ..common.deps import SessionDep, Submit, Submitted, done, maintenance
from . import crud
from .models import ContactIn

router = APIRouter(prefix="/api", dependencies=[Depends(maintenance)])


@router.post("/contact")
def contact(request: Request, form: Annotated[Submitted[ContactIn], Depends(Submit(ContactIn, "contact"))],
            session: SessionDep, tasks: BackgroundTasks):
    if not form.data.is_bot:  # a bot gets the same answer; nothing is stored
        lead = crud.save_lead(session, form.data, request.state.lang)
        tasks.add_task(request.app.state.queue.put, "notify_owner", lead.id)
    return done(request, form, "/contact?sent=1")
