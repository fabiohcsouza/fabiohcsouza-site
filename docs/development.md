# Development

```bash
uv sync
```

```bash
uv run task dev
```

http://portfolio.localhost:8000 and http://blog.localhost:8000, Portuguese under `/pt/`; one process serves both
sites. For another port, run `PORT=8141 PORTFOLIO_URL=http://portfolio.localhost:8141
BLOG_URL=http://blog.localhost:8141 BLOG=true uv run python -m app serve` (the URLs must match the port, or the host
check answers 421). `BLOG=true` makes the portfolio link to the blog and list its latest posts
on the home; `.env.example` has it off. Settings are optional: to change one, put that line in a `.env` (`.env.example` lists them all). Without `SMTP_HOST` nothing is sent and
the log shows only the subject (and the newsletter's confirm link). The local database is `.local/app.sqlite`; delete it to start over.

With Docker, `docker compose -f docker/compose.dev.yml up --build` builds the `dev` target, mounts the code and
reloads on changes, on the same addresses.

## Mail queue

Without `REDIS_URL` the site's process handles the e-mails, and there is nothing else to run. To see the queue work,
start Redis, then the site and the worker, each in its own terminal:

```bash
docker compose -f docker/compose.dev.yml up -d redis
```

```bash
REDIS_URL=redis://localhost:6379/0 uv run task dev
```

```bash
REDIS_URL=redis://localhost:6379/0 uv run task worker
```

Send a message with the contact form: the worker's terminal shows the task. Stop the worker, send another one, and see it wait
(`lag` is how many no worker took yet; in development the queue is `mail.all`):

```bash
docker compose -f docker/compose.dev.yml exec redis redis-cli xinfo groups mail.all
```

A new task is a function in the feature's `tasks.py`, named in `app/wiring/tasks.py` and queued with
`queue.put("name", row_id)`.

## Tests and checks

```bash
uv run task check
```

That is Ruff, ty, Bandit, djLint and pytest, the same as CI; each one also runs alone (`uv run task test`, `lint`,
`types`, `sec`, `templates`).

The logic of the browser tools is JavaScript, tested with Node's own runner: `tests/test_labs.py` runs
`node --test tests/js/*.test.js` as one pytest test. The tests use `node:test`, so a current Node.js must be installed; without it
that test is skipped (the CI runner ships with Node). To run only those: `node --test tests/js/`.

The tests read `content/` plus the sample posts in `tests/sample/posts/`. CI runs `task check` and `pip-audit`, then
builds and publishes the image.

## Database

The tables are in the `models.py` of each feature (the rate limits' one is in `app/infrastructure/security.py`) and reach the database through migrations (Alembic, in `app/migrations/`), applied
when the app starts. To change a table: edit the model, then

```bash
uv run task migration "add company to lead"
```

It compares the models with the local database, which has to be up to date (start the app once). Read the file it
writes in `app/migrations/versions/` before committing: a renamed column comes out as a drop and an add, which loses
the data. A test fails when the models and the migrations differ.

`uv run task admin` opens the [admin](deploy.md#admin) of the local database at http://localhost:8004.

## Translations

1. Write the string in English where it is used: `{{ _("Posts") }}` in templates, `N_("Projects")` or
   `i18n.t("…", lang)` in Python, `FS.t("Sending…")` in JavaScript (a page only receives the strings of the scripts it
   loads). A string cannot contain a literal `%`.
2. `uv run python -m app i18n` updates `app/locales/pt_BR/LC_MESSAGES/messages.po`.
3. Fill in the empty `msgstr` lines and restart the server: the catalog is read at start. A test fails while a string has
   no translation.

## Adding things

- A page: one `router.add` and a template, see [architecture](architecture.md#pages).
- A browser tool: a post, three files and a test, see [content](content.md#browser-tools).
- Images and their WebP copies: see [content](content.md#images).

## When something is off

| Symptom | Cause |
| --- | --- |
| The app doesn't start | a broken front matter or, in production, an insecure setting |
| 421 "unknown host" | the address doesn't match `PORTFOLIO_URL` / `BLOG_URL`, or `SITE` serves the other site |
| 403 "forbidden origin" | a form posted from another origin |
| "Too many tries" on a form | 5 posts per 10 minutes per IP |
| A string in English on a Portuguese page | missing from the `.po`: run `i18n` and translate |
| No blog links on the portfolio | `BLOG=false` |

