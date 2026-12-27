# Architecture

A portfolio and a blog in one FastAPI app. The layout follows
[FastAPI-boilerplate](https://github.com/benavlabs/FastAPI-boilerplate) by Benav Labs
([its structure guide](https://benavlabs.github.io/FastAPI-boilerplate/user-guide/project-structure/)), cut to the size
of this site.

## Layers

| Folder in `app/` | May import |
| --- | --- |
| `interfaces/` | everything below |
| `wiring/` | `modules/` |
| `modules/<feature>/` | `modules/common/`, `content/`, `infrastructure/` |
| `modules/common/` | `content/`, `infrastructure/` |
| `content/` | `infrastructure/` |
| `infrastructure/` | nothing else in `app/` |

What each folder holds is in [Code](#code).

A feature never imports another one, and `infrastructure/` knows no feature. `tests/test_layers.py` fails when an import
breaks the table. `app/__main__.py` (the command line) sits on top of the layers, and `migrations/env.py` reads the tables
of all of them.

**A new feature:** a folder in `modules/` with only the files it needs, then its name in `wiring/`. If it has a table,
import its models in `migrations/env.py` and write the [migration](development.md#database).

Left out of the boilerplate, because the site has no use for it: user accounts, API keys, usage tiers, cache (the pages
are already in memory and answer with an ETag) and PostgreSQL. Added to it: `content/`, and templates, static files and
translations in folders of their own, since the features share them.

## Containers

```mermaid
flowchart TB
  visitor([visitor]) --> tunnel[Cloudflare Tunnel]
  owner([owner]) -->|SSH or Cloudflare Access| admin
  tunnel --> portfolio["portfolio :8001"] & blog["blog :8002"]

  portfolio --> pdata[(portfolio-data)]
  blog --> bdata[(blog-data)]
  admin["admin :8004"] --> pdata & bdata
  portfolio & blog -->|row id| redis[[redis]]

  pdata & redis --> pworker[portfolio-worker]
  bdata & redis --> bworker[blog-worker]
  pworker & bworker --> smtp[SMTP server]
```

All but `redis` run the same image; the command each one starts with decides what it is: a site, a worker (e-mail only, no
port) or the admin. A worker reads its own site's database, so each site has one. The queue is in
[Data and e-mail](#data-and-e-mail), the compose file in [Deploy](deploy.md).

## A request

```
visitor → Cloudflare → Tunnel → the site's container → Guard (infrastructure/security.py) → the site's FastAPI app
                                                                                          ├─ /assets   CSS, JS, fonts, icons
                                                                                          └─ routers   wiring/sites.py
```

| Site | Features (`app/modules/`) |
| --- | --- |
| portfolio | `portfolio` (pages, redirects), `contact` (`/api/contact`), `seo` (sitemap, robots, share images, /media) |
| blog | `blog` (pages, `/api/posts/<slug>/like`), `newsletter` (`/api/subscribe`, confirm, unsubscribe), `seo` (+ rss.xml, atom.xml) |

- One image, one container per site (`SITE=portfolio` or `blog`); in development one process serves both. The
  `Host` header picks the site.
- `/pt/…` is Portuguese: the Guard strips the prefix, so both languages share the routes.
- The Guard also checks the host, the origin of writes, the rate limit and the body size, and adds the security
  headers to every answer.
- Pages answer with an ETag (an unchanged page is a 304); `/assets` with a content hash in the URL is cached for a
  year.
- Once a day the app deletes old data (`interfaces/privacy.py`, see [rules](business-rules.md)).

## Code

```
app/
  __main__.py        the command line
  interfaces/
    main.py          create_app(): the Guard, one sub-app per site, /healthz, the daily purge
    admin.py         create_admin(): the admin (SQLAdmin), an app of its own, never served by the sites
    worker.py        worker_broker(): sends the queued e-mails, and queues again the ones that failed
    privacy.py       export, delete and purge personal data, across the features
  wiring/            sites.py (routers), tasks.py, admin.py (views)
  modules/           one folder per feature, whole
    common/          deps (settings, database, content, render_page, Submit: the gate every form post goes through),
                     pages (the page registry: route + sitemap + menu), forms (the rules of every field), web (Page, render),
                     schema (JSON-LD), errors (JSON under /api, the error page elsewhere), admin (read and delete only)
    contact/         routes, models (Lead, ContactIn), crud, tasks (notify_owner), admin
    newsletter/      routes, models (Subscriber, Delivery, SubscribeIn), crud, links (signed), tasks (send_confirmation), admin
    blog/            routes, models (PostLike), crud
    portfolio/       routes
    seo/             routes (sitemap, robots, feeds, media), og (share images)
  content/           reads content/ once (reloads in development): pages, projects.py, posts.py, markdown.py (with the ladder diagrams)
  infrastructure/    config (Settings), db (engine), queue (Taskiq), mail (SMTP), security (Guard, rate limits, Turnstile), i18n
  migrations/        the changes to the tables (Alembic), applied when the app starts
  templates/         layout/, ui/ (one component per file, `ui.<name>(…)`), portfolio/, blog/, labs/tools/ (the tools' forms), email/, error.html
  static/            CSS, JavaScript, fonts and icons, served at /assets
  locales/           pt_BR/LC_MESSAGES/messages.po
```

Routes are plain `def` functions at module level that take what they need from FastAPI dependencies.

Outside `app/`:

```text
content/             pages, projects and posts, one folder each, images in its assets/; site.yml
tests/               pytest, with sample posts in tests/sample/; tests/js/ has the tools' logic tests,
                     run by tests/test_labs.py through `node --test`
docker/              Dockerfile, compose.yml (production), compose.dev.yml
docs/                the documentation; docs/editorial/ is the backlog of posts to write
.env.example         every setting, with the development values
```

## Pages

A page is declared once on its site's router:

```python
router.add("/projects/{slug}", "portfolio/project.html", nav="/projects", context=_project, each=…, lastmod=…)
```

That gives the GET route, the sitemap entry with its hreflang links (and the image of a project's cover or a post), the
menu link (with `menu=`) and the test that opens every page in both languages. `tests/test_seo.py` audits all of them:
one h1, no skipped heading level, alt text, canonical, unique title and description, share image, valid JSON-LD and
internal links that resolve.

A new page is one such line in `app/modules/portfolio/routes.py` or `app/modules/blog/routes.py`, such as
`router.add("/uses", "portfolio/uses.html", menu=N_("Uses"))`, and its template, extending `layout/base.html`.

## Browser tools

A tool is a blog post with `tool: <slug>`: the post shows the tool under its header and runs it in the browser, and the
server only serves the files. The files and how to add one: [content](content.md#browser-tools).

## Images

An image in a content folder is served at `/media/<kind>/<slug>/<file>` with its width and height. `python -m app images` writes
a WebP copy and the 640 and 1280 px widths next to each PNG or JPEG (`app/content/markdown.py`, `sources`); pages
then use the WebP with a `srcset`. The copies are not in git: the Docker `prod` stage runs the command while building.
A project's cover and gallery are `Picture`s (`src`, size, `srcset`, alt per language).

Share images are drawn on request with Pillow (`app/modules/seo/og.py`), 1200×630, in the dark theme from the site's own
fonts: `/og.png` for the site (name and role; the blog: its name and tagline) and `/og/<kind>/<slug>.png` for each
project and post (`kind` is `projects` or `posts`: label, title, summary, domain, and a project's cover on the right), in
the language of the request. Each distinct card is cached in memory; the route answers with an ETag. A post's own
`image:` takes precedence in `og:image`.

## Templates and translation

Jinja2 with autoescape and `StrictUndefined` (a missing variable fails loudly). `p` builds every link, asset URL and
date; `c` is the content; `me` is `content/site.yml`. Interface strings are English in the code and Portuguese in the
`.po` (Babel); dates and month names come from CLDR. Strings used by JavaScript (`FS.t("…")`) reach the page in a
`<meta name="fs:strings">`, limited to the scripts that page loads (`i18n.js_dict`).

## Data and e-mail

SQLite in WAL mode, one file per site, its tables created and changed by migrations. E-mail goes over SMTP to the mail
server on the VPS. Newsletter posts go out with `send-post`, one message per subscriber, each recorded as it leaves, so a
second run continues where the first stopped.

The e-mails of the forms go through a queue (`app/infrastructure/queue.py`, Taskiq over Redis):

```text
form → row saved in SQLite → answer to the visitor
                           → mail.<site> → the site's worker → SMTP
                                ↑             │ failed
                                └─ 5 minutes ─ mail.<site>.retry     (12 tries, about an hour)
```

A queued message carries the row's id only; the worker reads the rest from the site's database. The site doesn't depend
on Redis: it starts and answers without it, and queues the message when it is back. `mail.<site>` is a Redis stream, so a
message counts as done only after its task ends. The worker also runs Taskiq's scheduler, which looks once a minute for the
retries whose time has come: that is why each site has one worker process, and no scheduler container.

After the last try the log says so, and the message is in `leads` and in the admin. An e-mail can go out twice if the
worker dies between sending it and telling Redis. If it dies in the middle of a task, another worker takes that task after
10 minutes, when the next message arrives. Without `REDIS_URL` the site's own process sends the e-mail, once.
