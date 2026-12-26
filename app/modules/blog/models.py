"""The table of the likes."""

from sqlmodel import Field, SQLModel


class PostLike(SQLModel, table=True):
    """The likes of a post: only the total, nothing about who liked it."""

    __tablename__ = "post_like"
    slug: str = Field(primary_key=True)
    count: int = 0
