# Architecture

A portfolio and a blog in one FastAPI app. The layout follows
[FastAPI-boilerplate](https://github.com/benavlabs/FastAPI-boilerplate) by Benav Labs
([its structure guide](https://benavlabs.github.io/FastAPI-boilerplate/user-guide/project-structure/)), cut to the size
of this site.

## Layers

| Folder in `app/` | Holds | May import |
| --- | --- | --- |
| `interfaces/` | what starts: the sites, the admin, the worker; and the operations on a person's data across the features | everything below |
| `wiring/` | the lists that name each feature: the routers of each site, the tasks, the admin's views | `modules/` |
| `modules/<feature>/` | one feature, whole: its routes, tables, queries, tasks and admin view | `modules/common/`, `content/`, `infrastructure/` |
| `modules/common/` | what the features share: dependencies, the page registry, form rules, rendering | `content/`, `infrastructure/` |
| `content/` | reads the Markdown of the repository's `content/` | `infrastructure/` |
| `infrastructure/` | settings, database, mail queue, SMTP, security, languages | nothing else in `app/` |

A feature never imports another one, and `infrastructure/` knows no feature. `tests/test_layers.py` fails when an import
breaks the table. `app/__main__.py` (the command line) sits on top of the layers, and `migrations/env.py` reads the tables
of all of them.

**A new feature:** a folder in `modules/` with only the files it needs, then its name in `wiring/`. If it has a table,
import its models in `migrations/env.py` and write the [migration](development.md#database).

Left out of the boilerplate, because the site has no use for it: user accounts, API keys, usage tiers, cache (the pages
are already in memory and answer with an ETag) and PostgreSQL. Added to it: `content/`, and templates, static files and
translations in folders of their own, since the features share them.

## A request

```
visitor → Cloudflare → Tunnel → the site's container → Guard (infrastructure/security.py) → the site's FastAPI app
                                                                                          ├─ /assets   CSS, JS, fonts, icons
                                                                                          └─ routers   wiring/sites.py
```

| Site | Features (`app/modules/`) |
| --- | --- |
| portfolio | `portfolio` (pages, redirects, the old `/labs` addresses), `contact` (`/api/contact`), `seo` (sitemap, robots, share images, /media) |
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
  modules/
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

Outside `app/`: `content/` (the sources), `tests/` (pytest; `tests/js/` holds the tools' logic tests, run by
`tests/test_labs.py` through `node --test`) and `docs/`.

## Pages

A page is declared once on its site's router:

```python
router.add("/projects/{slug}", "portfolio/project.html", nav="/projects", context=_project, each=…, lastmod=…)
```

That gives the GET route, the sitemap entry with its hreflang links (and the image of a project's cover or a post), the
menu link (with `menu=`) and the test that opens every page in both languages. `tests/test_seo.py` audits all of them: one h1, no skipped heading level, alt text, canonical, unique title and description, share
image, valid JSON-LD and internal links that resolve.

## Browser tools

A tool (the series `sip-tools` on the blog) is a post that names it with `tool: <slug>`; the post shows the tool under its
header and its documentation as the body. Four files carry the slug:

| File | What |
| --- | --- |
| `content/posts/sip-tools/<slug>/<slug>.md`, `.pt.md` | the post: `tool: <slug>`, `part:`, and the documentation |
| `app/templates/labs/tools/<slug>.html` | its form and result markup, included by `blog/post.html` |
| `app/static/assets/js/labs/<slug>.js` | its logic and its binding to the form; loaded on that post only (`page_js`) |
| `tests/js/<slug>.test.js` | its logic tests (the script exports its pure functions for them) |

`css/labs/kit.css` is the shared kit; a tool adds `css/labs/<slug>.css` only when the kit is not enough. A post naming
a tool without its form or script stops the app at start. The tool runs in the browser; the server only serves the
page and the files. The portfolio's old `/labs` and `/labs/<slug>` redirect to the blog's series post and tool post
while that post is published, and answer 404 before.

## Images

An image in a content folder is served at `/media/<kind>/<slug>/<file>` with its width and height. `python -m app images` writes
a WebP copy and the 640 and 1280 px widths next to each PNG or JPEG (`app/content/markdown.py`, `sources`); pages
then use the WebP with a `srcset`. The copies are not in git: the Docker `prod` stage runs the command while building.
A project's cover and gallery are `Picture`s (`src`, size, `srcset`, alt per language).

Share images are drawn on request with Pillow (`app/modules/seo/og.py`): `/og.png` for the site and `/og/<kind>/<slug>.png`
(1200×630; `kind` is `projects` or `posts`) in the language of the request, with the project's cover when it
has one. Each distinct card is cached in memory; the route answers with an ETag. A post's own `image:` takes
precedence in `og:image`.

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
