# TODO

What may come later: pieces left out on purpose (with why and where they go back), the plan for observability and
what is still to do.

## Needs the owner

Content only the owner can supply or confirm; the redesign leaves these open.

Screenshots (1440×900, light theme, fictitious data only):

- store-pos: the sale screen with sample data. ponto: a terminal running `adjust --dry-run` on made-up data.
- dotfiles: the theme picker and the launcher with a neutral wallpaper.
- icmpx: a traceroute and an MTR against a lab path.
- lohanapaz: new desktop and mobile captures.

To confirm:

- Education, certifications and jobs between 2018 and 2020 have no source and are left out of About.
- Whether the third-party faces and the channel label in the lohanapaz images are cleared.
- Labs: the Ie/Bpl values for G.726, GSM-FR, iLBC and G.729 without VAD, the sentence about G.729 patents, the
  "how I use it" texts and the practical notes of the SIP table, and the Portuguese terms (post-dial delay, caller
  and callee, trunk).

## To do

- Check each published Labs tool against its RFC or standard once more: `sip-uri-parser` (default WebSocket ports,
  `sips:` with `transport=udp`) and `sip-response-codes` (the 505 row of RFC 3398).
- Write the posts in [docs/editorial](docs/editorial/README.md).

## Webhook for new contacts

**What it was:** besides the e-mail, each contact was POSTed to a URL (n8n → WhatsApp, for example).

**Why it is out:** not used yet, and it would need a URL and a signing secret of its own.

**Where it goes:** `app/infrastructure/mail.py` (a `POST` with `httpx`, signed with HMAC-SHA256), with `WEBHOOK_URL` and
`WEBHOOK_SECRET` (32+ characters) in `config.py`, and a task of its own in `modules/contact/tasks.py`, so a failure
doesn't stop the e-mail. The receiver checks the signature and drops ids already seen; the privacy page names it.

## Outbox

**What there is:** the e-mails of the forms go through Redis with retries (`app/infrastructure/queue.py`).

**What it would add:** the row is saved first and queued a moment later, and the queue keeps trying while Redis is
away. Only if the site stops before that is the e-mail never sent; the message is still in the database.

**When to add it:** if the webhook above becomes important. A table `outbox(id, task, row_id, created_at)` written in the
route's transaction, and a loop that queues its rows and deletes them.

## Observability

Not built yet. The plan:

- **Logs:** the app already writes to the container's output. Collect with Grafana Alloy or Promtail into Loki.
- **Metrics:** `node_exporter`, `cAdvisor` and a `blackbox_exporter` probe on `/healthz` need no code. For
  application metrics, `prometheus-client` and a `/metrics` route on the outer app (next to `/healthz`), on a port
  the tunnel doesn't publish.
- **Google Analytics:** would need a consent notice, CSP exceptions and a new privacy page; Cloudflare Web Analytics,
  already wired in, needs none of that.
