# Rules

## Contact (portfolio)

- Subject (3–120), name (2–80), e-mail, phone (optional, 8+ digits), message (10–5000).
- The message is saved first, then e-mailed to `OWNER_EMAIL` with the visitor as Reply-To. If the mail server is
  down, the visitor still sees "Message received" and the message is in `leads`.
- Works with JavaScript and without it (a plain form POST, then a redirect).

## Newsletter (blog)

- Only the e-mail address, with the page's language. Subscribing sends a confirmation link; only confirmed addresses
  get posts. Subscribing again sends a new link only if the address isn't confirmed and the last one is over 10
  minutes old; the answer is always the same.
- The confirm and unsubscribe links open a page with a button; only the button acts, because mail scanners open every
  link they see. The links are signed with `SECRET_KEY` and stop working once the address is deleted.
- Posts go out only with `send-post <slug> --send`: published posts, confirmed addresses, once each, in the
  subscriber's language when the post has it.
- `NEWSLETTER=false` hides the form and answers 404 on `/subscribe`; the links in e-mails already sent keep working.
- Every post e-mail has an unsubscribe link and one-click unsubscribe for Gmail, Yahoo and Apple Mail (RFC 8058).
  Unsubscribing deletes the address at once.

## Likes (blog)

- A heart under each post and the total. Only the total is stored (`post_like`), nothing about who liked it.
- The browser remembers it liked the post (localStorage) and shows the heart filled and red; a second tap takes the
  like back (DELETE). Without JavaScript the button is a plain form POST that comes back to the post.
- The CSRF check applies as for the forms, and there is a [limit](#limits). The server can't tell who liked, so anyone
  can also take likes back within that limit: the total is an indication, not a count to trust.

## Browser tools (blog)

- A tool is shown by a blog post (`tool:`), a part of the series `sip-tools`, and runs in the visitor's browser: what is
  typed or pasted (SIP traces, SDP, addresses) is never sent, stored or logged. More in
  [content](content.md#browser-tools).
- With `BLOG=true`, the portfolio's old `/labs` and `/labs/<slug>` redirect to the series post and the tool's post while
  that post is published; otherwise they answer 404.

## Data retention

How long each kind of data is kept, and what the browser stores: [privacy](privacy.md#register). The privacy page
(`content/pages/privacy/`) says it to visitors: change both together.

## Limits

- Any request except `/assets`: 240 a minute per IP.
- Each form: 5 per 10 minutes per IP, plus a honeypot and, when configured, Cloudflare Turnstile. If Turnstile can't
  be reached, the form is refused and the visitor is asked to try again.
- Likes: 20 per 10 minutes per IP.
- In front of it all, the Cloudflare rate-limit rule (see [deploy](deploy.md)).

## Content

- A post with `status: published` goes live; without it, it is a draft. A project is live unless it has
  `status: draft`. Drafts show only in development, and in production nothing links to one: lists, feeds, the sitemap,
  a series and its previous/next links, and the `labs:` lists of projects and posts leave it out.
- A post only in Portuguese shows in Portuguese on the English site too, with a note.
- `BLOG=false` hides every link from the portfolio to the blog, and the posts from the portfolio's home and
  project pages.
- A project is `featured` (home) and ordered by `priority`; `aliases` redirect old addresses; the Portuguese names of
  the pages (`/projetos`, `/sobre`, `/servicos`, `/contato`) redirect to `/pt/…`.
- How to write each item: [content](content.md).
