# Privacy (LGPD)

The register of what the sites do with personal data, the routines that keep it true, and what to do in an incident.
The visitors' version is the privacy page (`content/pages/privacy/`): change both together. This is not legal advice;
the legal bases and the transfer abroad are worth one review by a lawyer.

The controller is Fabio Souza, a natural person: under ANPD Resolution 2/2022 (small processing agents) no data
protection officer is required, only a channel, which is contact@fabiohcsouza.dev. No sensitive data, nothing aimed at
minors, no automated decisions.

## Register

Updated on 2026-12-30.

| Activity | Data | Legal basis | Where | Kept |
| --- | --- | --- | --- | --- |
| Contact | subject, name, e-mail, phone (optional), message, language | legitimate interest in answering; or steps before a contract the person asked about | SQLite (portfolio) and the owner's mailbox, on the Contabo VPS (Germany) | 2 years |
| Newsletter | e-mail, language, subscribed and confirmed dates, posts sent | consent (double opt-in; `confirmed_at` is the record) | SQLite (blog), Contabo VPS | until unsubscribed; 7 days if never confirmed |
| WhatsApp bots (work-radar) | the owner's number (configuration), messages sent and received, conversation history, notes | legitimate interest in answering the message sent | the bot's own SQLite on the owner's server; Meta; Google Gemini, or OpenRouter and Anthropic through it (United States) | history until a deletion is asked; the last 500 previews; message ids 7 days |
| Abuse protection | IP | legitimate interest (keeping the site up) | SQLite counters and process memory; Cloudflare | about a day in SQLite; two minutes in memory |
| Bot check (Turnstile) | IP, browser signals | legitimate interest | Cloudflare (United States) | Cloudflare's policy |
| Visit counts (Web Analytics) | page views, no cookie, no identifier | legitimate interest | Cloudflare (United States) | Cloudflare's policy |
| Browser tools (blog posts) | what is typed or pasted into a tool | none: processed in the browser, never sent | the visitor's browser only | the visit |
| Preferences | `theme` cookie; liked posts (localStorage); logo typed (sessionStorage) | needed for what the visitor chose | the visitor's browser only | 1 year / until cleared / the visit |

The same register as a diagram:

```mermaid
flowchart LR
  visitor([visitor]) -->|contact form, subscribe, likes| site[sites on the VPS]
  visitor -->|Turnstile, Web Analytics| cloudflare["Cloudflare, United States"]
  site --> portfolio[("portfolio SQLite: messages, counters")]
  site --> blog[("blog SQLite: subscribers, likes")]
  site -->|the message| mailbox[("owner's mailbox")]
  site -->|confirmation and posts| inbox([subscribers' inboxes])
  visitor -->|WhatsApp message| meta["Meta, WhatsApp"] --> bot[("bot SQLite, own server")]
  bot -->|text to reply to| ai["AI service, United States"]
  visitor -.->|theme, liked posts, what is typed in a browser tool| browser["the visitor's browser only"]
```

No ads, no tracking across sites. Web Analytics runs only when its token is set.

Processors: Contabo (hosting), Cloudflare (delivery, Turnstile, analytics) and, for the bots, Meta (WhatsApp) and
Google, or OpenRouter and Anthropic (AI replies). All are outside Brazil, so this is an
international transfer (LGPD art. 33); check that each one's data processing terms cover it.

## Routines

| When | What |
| --- | --- |
| at start and daily, automatic (`python -m app purge` applies it now) | `purge`: contact messages after 2 years, unconfirmed addresses after 7 days, expired rate-limit counters |
| monthly, by hand | delete the contact e-mails older than 2 years from the mailbox the messages go to (`OWNER_EMAIL`) |
| backups | keep the database copies for 30 days at most, so a deleted person doesn't live on in an old copy |
| a person asks for their data | `portfolio export <email>` and `blog export <email>` ([deploy](deploy.md#daily-use)), and search the mailbox; answer within 15 days |
| reading or deleting one record by hand | the [admin](deploy.md#admin); a deleted message still has its copy in the mailbox |
| a person asks to be deleted | `portfolio forget <email>`, `blog forget <email>`, and delete their e-mails from the mailbox; for a bot, delete the number's data from its database; answer within 15 days |

## Incident

An incident is anyone else reading or changing the data: the server, the databases, a backup, the mailbox, or a leaked
`SECRET_KEY` or SMTP password.

1. Stop it: take the sites down (`MAINTENANCE=true`, or `docker compose stop` in the stack's folder), change the passwords
   involved, and rotate `SECRET_KEY` (the links in e-mails already sent stop working; subscribers stay).
2. Write down what happened, when it was noticed, which data and how many people. Keep this record for 5 years, even
   when nothing is reported.
3. If it can cause relevant risk or harm to people, tell the ANPD (through its website) and the people affected
   (by e-mail) within 3 working days of knowing it (Resolution 15/2024; small agents get double the time). Say what
   happened, which data, what was done and how to reach me.
4. Fix the cause before bringing the sites back.
