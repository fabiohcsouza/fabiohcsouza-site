"""The admin app and the database migrations."""

import sqlite3

import pytest
from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
from sqlmodel import Session, SQLModel, select
from starlette.testclient import TestClient

from app.infrastructure.db import connect, make_engine
from app.interfaces.admin import AdminSettings, create_admin
from app.modules.contact.models import Lead
from app.modules.newsletter.models import Delivery, Subscriber


@pytest.fixture
def urls(tmp_path) -> dict[str, str]:
    """Two databases, as in production: the messages in one, the subscribers in the other."""
    urls = {f"{site}_database_url": f"sqlite:///{tmp_path / site}.sqlite" for site in ("portfolio", "blog")}
    with Session(make_engine(urls["portfolio_database_url"])) as s:
        s.add(Lead(subject="Trunk", name="Ana", email="ana@example.com", message="<script>alert(1)</script>"))
        s.commit()
    with Session(make_engine(urls["blog_database_url"])) as s:
        s.add(Subscriber(id=1, email="bia@example.com"))
        s.commit()
        s.add(Delivery(slug="a-post", subscriber_id=1))
        s.commit()
    return urls


@pytest.fixture
def admin(urls) -> TestClient:
    return TestClient(create_admin(AdminSettings(**urls)), base_url="http://localhost:8004")


def test_admin_reads_each_table_from_its_own_database(admin):
    assert "ana@example.com" in admin.get("/").text
    assert "bia@example.com" in admin.get("/admin/subscriber/list").text
    details = admin.get("/admin/lead/details/1").text
    assert "&lt;script&gt;alert(1)" in details and "<script>alert(1)" not in details


def test_admin_shows_dates_in_the_owners_time_and_a_link_to_answer(admin, urls):
    with Session(connect(urls["portfolio_database_url"])) as s:
        s.add(Lead(created_at="2026-12-27T01:30:00Z", subject="Preço & prazo?", name="Eva", email="eva+site@example.com", message="Oi"))
        s.commit()
    for page in ("list", "details/2"):
        text = admin.get(f"/admin/lead/{page}").text
        assert "26/12/2026 22:30" in text
        assert 'href="mailto:eva%2Bsite@example.com?subject=Re%3A%20Pre%C3%A7o%20%26%20prazo%3F"' in text
    assert "&lt;script&gt;alert(1)" in (messages := admin.get("/admin/lead/list").text) and "<script>alert(1)" not in messages
    assert admin.get("/admin/subscriber/details/1").status_code == 200  # not confirmed: no date to show


def test_admin_deletes_a_subscriber_with_its_deliveries(admin, urls):
    assert admin.delete("/admin/subscriber/delete?pks=1").status_code == 200
    with Session(connect(urls["blog_database_url"])) as s:
        assert not s.exec(select(Subscriber)).all() and not s.exec(select(Delivery)).all()


@pytest.mark.parametrize("path", ["lead/create", "lead/edit/1", "lead/export/csv", "subscriber/create", "subscriber/edit/1"])
def test_admin_only_reads_and_deletes(admin, path):
    assert admin.get(f"/admin/{path}").status_code == 403


def test_admin_answers_only_on_localhost_by_default(admin):
    assert admin.get("/admin/lead/list", headers={"host": "evil.example"}).status_code == 400
    assert admin.get("/healthz", headers={"host": "127.0.0.1:8000"}).status_code == 200


def test_admin_answers_on_its_domain_and_never_in_a_frame(urls):
    admin = TestClient(create_admin(AdminSettings(**urls, admin_host="admin.example.com")), base_url="https://admin.example.com")
    page = admin.get("/admin/lead/list")
    assert "ana@example.com" in page.text and "http://admin.example.com" not in page.text
    assert page.headers["x-frame-options"] == "DENY"
    assert admin.get("/admin/lead/list", headers={"host": "evil.example"}).status_code == 400


def test_the_sites_do_not_serve_the_admin(portfolio, blog):
    assert portfolio.get("/admin/").status_code == blog.get("/admin/").status_code == 404


def test_migrations_match_the_models(tmp_path):
    """A change in a models.py without its migration fails here: `task migration "what changed"`."""
    with make_engine(f"sqlite:///{tmp_path / 'new.sqlite'}").connect() as c:
        assert compare_metadata(MigrationContext.configure(c), SQLModel.metadata) == []
        assert c.exec_driver_sql("PRAGMA foreign_keys").scalar() == 1  # the migrations turn them off while they run


def test_a_database_from_before_alembic_keeps_its_rows(tmp_path):
    path = tmp_path / "old.sqlite"
    old = connect(f"sqlite:///{path}")
    SQLModel.metadata.create_all(old)
    with Session(old) as s:
        s.add(Subscriber(id=1, email="bia@example.com"))
        s.commit()
    for _ in range(2):  # the second start has nothing to do
        make_engine(f"sqlite:///{path}")
    db = sqlite3.connect(path)
    assert db.execute("SELECT email FROM subscriber").fetchall() == [("bia@example.com",)]
    assert db.execute("SELECT version_num FROM alembic_version").fetchall() == [("0001",)]
