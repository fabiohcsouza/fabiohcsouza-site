# Deploy

CI builds the image on every push to `main` and, once the checks pass, publishes it as
`ghcr.io/fabiohcsouza/fabiohcsouza-site` (tags `latest` and `sha-` plus the 7-character commit). The VPS doesn't build
anything: it needs one folder with this repository's `docker/compose.yml` and a `.env` beside it. In
[Sencho](https://docs.sencho.io/features/editor) that folder is the stack; in a shell, run the commands below in it.

| Service | Site | Listens on |
| --- | --- | --- |
| `portfolio` | fabiohcsouza.dev | `127.0.0.1:8001` |
| `blog` | blog.fabiohcsouza.dev | `127.0.0.1:8002` |
| `portfolio-worker`, `blog-worker` | send the e-mails each site queued | none |
| `redis` | the mail queue | none |
| `admin` | messages and subscribers | `127.0.0.1:8004` |

Each site has its own SQLite database in a Docker volume. The Cloudflare Tunnel on the VPS is the way in to the sites;
the [admin](#admin) goes on it only behind Cloudflare Access. How the containers connect: [architecture](architecture.md#containers).

## 1. Cloudflare

- **Tunnel**, public hostnames: `fabiohcsouza.dev` and `www.fabiohcsouza.dev` to `http://localhost:8001`;
  `blog.fabiohcsouza.dev` to `http://localhost:8002`. The app redirects `www`.
- **Webhook**, `fabiohcsouza.dev/webhook`, for the WhatsApp bot (work-radar). The site has no handler for it. Add a
  route on the tunnel for `fabiohcsouza.dev` with path `^/webhook$`, above the site's, to a free port on the VPS
  (`8005` here; `8001` there is the portfolio). While the bot runs on my machine, forward that port to it with
  `ssh -N -R 8005:127.0.0.1:8001 <user>@<vps>`. Once it runs on the VPS, it listens on `8005` and the route stays.
- **Turnstile** (anti-bot on the forms): add a widget for both hostnames, *Managed* mode. Its two keys go in `.env`.
- **Rate limit** (Security > WAF): 100 requests in 10 s per IP, block for 10 s, on the three hostnames.
- **Web Analytics** (optional, no cookies): add the hostnames with manual setup; the snippet's token goes in `.env`.

## 2. E-mail

The sites send through the Stalwart server on the same VPS.

1. Create an account for the site in Stalwart, allowed to send as `contact@fabiohcsouza.dev`.
2. DNS on Cloudflare, all *DNS only* (grey cloud): `A email` to the VPS, `MX` to `email.fabiohcsouza.dev`,
   SPF `v=spf1 mx -all`, the DKIM record Stalwart shows, DMARC `v=DMARC1; p=quarantine; rua=mailto:<you>`.
3. Reverse DNS (PTR) of the VPS address = `email.fabiohcsouza.dev`, at the VPS provider.
4. Send a contact from the site to yourself: SPF, DKIM and DMARC say `pass` in the headers.

Contact messages only reach your own mailbox. Newsletter e-mails go to other people's providers: without step 2 and 3
right, Gmail and Outlook junk them. Check before the first `send-post --send`.

## 3. Settings

Copy the repository's `.env.example` to that folder as `.env` (in Sencho, paste it into the stack's `.env`), readable only
by you:

```bash
chmod 600 .env
```

It holds the development values. Fill in the production ones: `PORTFOLIO_URL` and `BLOG_URL` (https),
`CLIENT_IP_HEADER=cf-connecting-ip`, `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `EMAIL_FROM`,
`OWNER_EMAIL`, the Turnstile keys and, for the blog, `SECRET_KEY`
(`python -c "import secrets; print(secrets.token_urlsafe(32))"`; keep it: a new one breaks the links already sent).
`SMTP_HOST` is the mail server's DNS-only name: SMTP doesn't pass through the Cloudflare proxy. With something missing
or insecure the app doesn't start, and the log says why.

After the first CI run, make the image public once: GitHub > your profile > Packages > fabiohcsouza-site > Package
settings > Change visibility > Public. GitHub creates packages as private even for a public repository; once public,
the VPS pulls it without logging in.

## 4. Start

**Both sites**, with the admin: set `BLOG=true` in `.env`, then **Save & Deploy** in Sencho, or

```bash
docker compose up -d
```

`docker compose ps` shows `portfolio`, `blog` and `admin` as `healthy`; Redis and the workers just run.

**One site only**: name its services. It needs its worker and Redis, or no e-mail goes out. Without the blog, keep
`BLOG=false` in `.env`, so the portfolio doesn't link to it.

```bash
docker compose up -d portfolio portfolio-worker redis
```

```bash
docker compose up -d blog blog-worker redis
```

**Without the newsletter**: `NEWSLETTER=false` in `.env` hides the subscribe form; turn it on later and restart.

Then, on the real domain: the pages open in both languages, `/nope` shows the 404 page, and a contact (or a
newsletter subscription) reaches the inbox.

## Updates

Push to `main`. When CI is green, press **Update** in Sencho, or

```bash
docker compose pull && docker compose up -d
```

If `docker/compose.yml` changed, copy it first (in Sencho: paste it and choose **Save Only**). With one site, update from
the shell and name its services in both commands: **Update** starts the whole stack.

Each site brings its own database to the last migration when it starts. Before an update that has a new file in
`app/migrations/versions/`, take a [backup](#backup-and-restore).

Back to an earlier version: in the compose file, change `latest` to `sha-<7 characters>` in the `image:` lines and start
again. If a migration came in between, restore the backup too: the earlier version doesn't know the newer database.

## Mail queue

`redis` and the two workers together use about 370 MB of memory, nearly all of it the workers'
(Redis: 7 MB). What no worker took yet is the `lag` of the site's queue (`mail.portfolio` or `mail.blog`):

```bash
docker compose exec redis redis-cli xinfo groups mail.portfolio
```

The e-mails the mail server refused are tried again every 5 minutes for about an hour. They wait in `mail.<site>.retry`:

```bash
docker compose exec redis redis-cli --scan --pattern "mail.*.retry:data:*"
```

The workers' logs say why: `docker compose logs portfolio-worker`. The queue has no personal data
and needs no backup.

## Admin

A page to read, search and delete contact messages and subscribers. Dates are in São Paulo time, and the address of a
message opens an answer in your mail program. It has no login of its own: it listens on the VPS's `127.0.0.1` only, and
SSH or Cloudflare Access is the lock. It starts with the sites, once both are healthy.

### Through SSH

On your computer, then open http://localhost:8004:

```bash
ssh -N -L 8004:127.0.0.1:8004 <user>@<vps>
```

### On a domain, behind Cloudflare Access

In this order, so that the admin is never open to everyone. In the Cloudflare dashboard:

1. Zero Trust > Access controls > Applications > Create new application > Self-hosted and private: the public hostname
   (`admin.fabiohcsouza.dev`) and one *Allow* policy with your e-mail. Everyone else is refused.
2. In its advanced settings, cookies: `HttpOnly` on and `SameSite` *Lax*.
3. Networking > Tunnels > your tunnel > Routes > Add route > Published application: the same hostname to
   `http://localhost:8004`, with **Protect with Access** on. The tunnel then checks the login of every request itself, and
   refuses what did not come through Access.

The admin answers only to `localhost` and to `ADMIN_HOST`, in the compose file: change it there for another domain.

Check in a private window: the Cloudflare login must come before the admin.

Deleting a message in the admin doesn't delete the e-mail that went to your mailbox.

## Daily use

```bash
alias portfolio="docker compose exec portfolio python -m app"
```

```bash
alias blog="docker compose exec blog python -m app"
```

| Task | Command |
| --- | --- |
| Contact messages | `portfolio leads` |
| E-mail a post to the subscribers | `blog send-post <slug>` to see it, then with `--send` |
| A send stopped halfway | run the same `--send` again: it continues with whoever is missing |
| Subscribers | `blog subscribers` |
| Someone asks for their data, or to be deleted | `portfolio export <email>` and `blog export <email>`; `forget` deletes. See [privacy](privacy.md#routines) |
| Maintenance page | `MAINTENANCE=true` in `.env`, then `up -d` |
| Logs | `docker compose logs -f` |

## Backup and restore

What matters is two files, both `/data/app.sqlite`: in the volumes `fabiohcsouza-site_portfolio-data` (contact messages)
and `fabiohcsouza-site_blog-data` (subscribers). Everything else is in git.

SQLite writes in WAL mode, so a file copied while the app writes can be broken. Before the VPS backup runs, take a
consistent copy (the backup then picks up `backup.sqlite`):

```bash
docker compose exec -T portfolio python -c "import sqlite3; sqlite3.connect('/data/app.sqlite').backup(sqlite3.connect('/data/backup.sqlite'))"
```

```bash
docker compose exec -T blog python -c "import sqlite3; sqlite3.connect('/data/app.sqlite').backup(sqlite3.connect('/data/backup.sqlite'))"
```

To restore: stop the site, its worker and the admin, put the copy back as `app.sqlite` in its volume, start them.

Keep the copies for 30 days at most: the privacy page promises deletion, and an old copy keeps whoever was deleted
since. After a restore, run `purge` and repeat the `forget` requests made after the copy was taken.
