# Security

To report a problem: [SECURITY.md](../SECURITY.md).

| Area | What the app does |
| --- | --- |
| Hosts | only the configured domains answer (anything else: 421); `www.` redirects |
| Forms | the origin must be the site itself (CSRF); every field is validated and capped; honeypot, rate limit and Turnstile |
| Output | autoescaped templates; Markdown without raw HTML; a strict Content-Security-Policy with no inline script or style |
| Headers | HSTS, `nosniff`, no framing, `Referrer-Policy`, `Permissions-Policy` |
| Errors | never echo the input back; 500 shows a generic page and logs the cause |
| Newsletter links | signed with `SECRET_KEY` (HMAC), compared in constant time |
| Settings | production refuses to start with an http URL, no mail server, no `CLIENT_IP_HEADER` or a short `SECRET_KEY` |
| Files | `/assets` and `/media` serve only their own folders; `/media` serves only images, and no draft post's images in production |
| Share images | `/og/<kind>/<slug>.png` draws a card only for a project or post that exists (404 otherwise, nothing of a draft in production); the slug is checked against the same pattern as `/media`, and a project's cover is read only from its own `assets/` |
| Browser tools | the tools in blog posts process what is typed in the browser only: no request, no storage; their scripts are plain files under the same CSP (no inline script or style) |
| Privacy | fonts on the same domain, no ads or tracking, logs without message contents or addresses, no access log in production (the newsletter links carry tokens), logs rotate |
| Admin | a separate container on `127.0.0.1`, reached through SSH, or on a domain behind [Cloudflare Access](deploy.md#admin), which does the login (it has none); it reads and deletes, answers only to `localhost` and `ADMIN_HOST`, is never shown in a frame, gets no secret and sits on its own Docker network |
| Mail queue | Redis publishes no port and only the site and worker containers reach it, so it has no password; the messages hold row ids, no name, address or text, and are read as JSON, never as pickle |
| Dependencies | `pip-audit` in CI (CVE-2026-137940 in Pillow's ImageMath is ignored until a fixed release exists: the site does not call it); pinned base images; Dependabot pull requests every week |

## Up to you in production

- Turn Turnstile on and add the Cloudflare rate-limit rule ([deploy](deploy.md)).
- `CLIENT_IP_HEADER=cf-connecting-ip` trusts Cloudflare for the visitor's IP (production refuses to start without
  it). That is safe because the containers listen on `127.0.0.1` only; keep them that way.
- An admin on the tunnel needs its Access application first, and **Protect with Access** on the route: without them
  anyone reads the messages ([deploy](deploy.md#admin)).
- Keep SPF, DKIM, DMARC and the reverse DNS right, or other providers junk what the sites send.
- Back up the two databases, for 30 days at most ([deploy](deploy.md#backup-and-restore)).
- If something leaks: [privacy](privacy.md#incident).
