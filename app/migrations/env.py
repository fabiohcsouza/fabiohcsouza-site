"""Alembic's entry point: app.infrastructure.db runs it when the app starts; the `alembic` command, when writing a migration."""

from alembic import context
from sqlalchemy import Connection
from sqlmodel import SQLModel

from app.infrastructure import security  # noqa: F401 (this and the models below register the tables in SQLModel.metadata)
from app.infrastructure.config import get_settings
from app.infrastructure.db import connect
from app.modules.blog import models as blog  # noqa: F401
from app.modules.contact import models as contact  # noqa: F401
from app.modules.newsletter import models as newsletter  # noqa: F401


def run(connection: Connection) -> None:
    # SQLite changes a column by recreating the table (batch mode); with foreign keys on, dropping the old
    # `subscriber` would delete every delivery with it. The pragma does nothing inside a transaction: commit first.
    connection.exec_driver_sql("PRAGMA foreign_keys=OFF")
    connection.commit()
    context.configure(connection=connection, target_metadata=SQLModel.metadata, render_as_batch=True)
    try:
        with context.begin_transaction():
            context.run_migrations()
        connection.commit()
    finally:
        connection.rollback()
        connection.exec_driver_sql("PRAGMA foreign_keys=ON")
        connection.commit()


if (connection := context.config.attributes.get("connection")) is not None:
    run(connection)
else:
    with connect(get_settings().database_url).connect() as connection:
        run(connection)
