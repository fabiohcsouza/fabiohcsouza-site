"""The routers of each site. The first of each list is its Pages router: the sitemap's list (app.modules.seo)."""

from fastapi import APIRouter

from ..modules.blog import routes as blog
from ..modules.common.pages import Pages
from ..modules.contact import routes as contact
from ..modules.newsletter import routes as newsletter
from ..modules.portfolio import routes as portfolio
from ..modules.seo import routes as seo

SITES: dict[str, list[APIRouter]] = {
    "portfolio": [portfolio.router, seo.router, contact.router],
    "blog": [blog.router, blog.api, seo.router, seo.feed, newsletter.router, newsletter.api],
}
PAGES: dict[str, Pages] = {"portfolio": portfolio.router, "blog": blog.router}
