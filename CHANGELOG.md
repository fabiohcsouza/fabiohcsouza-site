# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Earlier versions are in the git tags (`git tag`,
`v1.17.3` and before); this file starts with the redesign.

## [Unreleased]

### Added

- Terms of use at `/terms`, in both languages, for the sites and the WhatsApp bots, and an "Apps and bots" section
  on the privacy page saying what a bot keeps and how to ask for it to be deleted (`/privacy#apps-and-bots`,
  `/pt/privacy#apps-e-bots`).
- `content/site.yml` keeps the public addresses given to Meta (`urls`).
- Blog: `order:` in a post's front matter sorts the posts of the same day, higher first; the parts of a series
  still follow `part:`.
- Blog: the series on LLMs and agent harnesses, as drafts (shown only in development).
- Blog: a post may have a `cover` (an image in its `assets/`, with `cover_alt` per language) shown under the
  title; every part of the series `sip-tools` has one, a code block drawn in the site's dark theme.
- Blog: browser tools (SIP URI parser, SIP message parser, SIP flow, SIP response codes, SDP inspector, codec
  calculator, VoIP bandwidth, VoIP quality, SIPp scenarios, subnet calculator, IP converter, Erlang B, SIP timers, DTMF
  events, digest calculator, dial plan tester, E.164 normalizer), each shown at the top of a post that names it with
  `tool:`, and guides (registration, NAT and one-way audio, TLS and SRTP, hold, transfer and early media, caller ID
  headers, RTCP, codec negotiation, PBX logs, command-line clients and others). The posts are the parts of the series
  `sip-tools`, all published; the older posts gained example input and output, and the series index lists everything by
  symptom. The tools run in the browser and send nothing to the server (the SIP flow tool also opens `.pcap` and
  `.pcapng` files there). Each has its form in `app/templates/labs/tools/`, its script in `js/labs/` and its logic tests
  in `tests/js/` (run by `node --test` through `tests/test_labs.py`). With `BLOG=true`, the portfolio's `/labs` and
  `/labs/<slug>`, where the tools first lived, redirect to those posts once they are published (404 before).
- Portfolio: a rewritten `/about`.
- Projects: a catalog at `/projects` with search and category filters; cards for projects with a cover, rows for
  the rest; project pages with cover, gallery and a keyboard-navigable lightbox (`js/lightbox.js`). New front matter:
  `category`, `state`, `featured`, `priority`, `cover`, `cover_alt`, `gallery`, `labs`, `aliases`, and the
  `docs`, `demo` and `pypi` links. Six projects added: ardor, grade-livre, self-hosted, simple-phone, sonare, tuitela.
- Redirects: `/projetos`, `/sobre`, `/servicos` and `/contato` to the Portuguese pages, and `aliases` of a project
  (`/projects/ba-manager` to `/projects/abr-system`).
- Images: `python -m app images` writes WebP copies at 640 and 1280 px next to each content image; pages serve them in
  a `srcset`. The copies are git-ignored and built in the Docker `prod` stage.
- Blog: categories (`category:` in a post, `/category/<key>`), related posts ("Keep reading"), `labs:` in a
  post (links to the published posts of those tools), the posts a project is mentioned in, a copy button and caption bar on code blocks (`js/code.js`),
  captioned images, and the `ladder` fence that draws a SIP ladder diagram as SVG.
- SEO: generated share images (`/og.png`, `/og/<kind>/<slug>.png`), an Atom feed at `/atom.xml`, project and post
  images in the sitemap, JSON-LD for the new pages and types, and a page audit in `tests/test_seo.py`.
- Docs: `CHANGELOG.md`, `docs/editorial/` (the backlog of posts to write) and new screenshots.
- Admin: contact messages and newsletter subscribers, to read, search and delete, in a container of its own reached
  through SSH, or on a domain behind Cloudflare Access with the new setting `ADMIN_HOST` (`docker/compose.yml`, service
  `admin`, port 8004; [deploy](docs/deploy.md#admin)). Dates are in São Paulo time, the list shows the start of each
  message, and its address opens an answer.
- Mail queue: the e-mails of the contact form and of the newsletter's confirmation go through Redis to a Taskiq worker
  per site, which tries again for about an hour when the mail server fails (`app/infrastructure/queue.py`). New services
  in `docker/compose.yml`: `redis`, `portfolio-worker` and `blog-worker`; new setting: `REDIS_URL`.
- Database: migrations with Alembic, applied when the app starts. Existing databases keep their rows.

### Changed

- Projects: shorter texts, without commands or version numbers, and a link to the published docs on the pages of
  Ardor, icmpx, simple-phone, sipx and tuitela. Sonare links to its own domain.
- About: "What I do" and "What I build" are one section, rewritten, without the link to this repository.
- Privacy, terms, e-mails and interface texts reworded in both languages; dated 31 December 2026.
- The home and the About page say network and VoIP engineer, not voice engineer.
- Code layout after [FastAPI-boilerplate](https://github.com/benavlabs/FastAPI-boilerplate): `interfaces/`, `modules/`
  (one folder per feature), `infrastructure/` and `wiring/` ([layers](docs/architecture.md#layers)). The app's address is
  now `app.interfaces.main:create_app`, for whoever starts it without `python -m app` or the Docker image.
- `docker/compose.yml` is one plain file to paste into Sencho, or to run from its folder: it reads the `.env` beside it
  (it was at the repository root) and starts the admin with the sites. The log limits and the `TAG` variable are gone.
- The home shows the work first (featured projects, with the latest posts in a side column); the long text
  about me moved to About.
- The GitHub owner is `fabiohcsouza`: the repository links and the image, now `ghcr.io/fabiohcsouza/fabiohcsouza-site`. On
  the VPS, change `image:` in `docker/compose.yml` (or pull this version) before the next `docker compose pull`.
- Design: new color tokens, type scale and layouts (`front`, `catalog`, `project`, `doc`), borders, boxes and
  badges removed, code highlight tokens with AA contrast; `docs/design.md` rewritten.
- The blog menu is Home, Posts, Tags, Archive and Portfolio; `/timeline` is labeled "Archive".
- The role in `content/site.yml` is "Network & VoIP Engineer, Software Developer", with an `intro` for the home.
- `ba-manager` is now `abr-system`.
- The strings JavaScript needs reach a page scoped to the scripts it loads (`js_dict(lang, scripts)`).
- Screenshots in `docs/screenshots/` and in the `fabiohcsouza` project retaken.
- Sonare: the project page and the call quality post describe version 0.0.39 (network, TLS and NAT tests, trace, call
  findings, exports), with new screenshots, and the page links the related browser tools; the page and the post link to
  its website (https://fabiohcsouza.github.io/sonare/); the SIP guides say where Sonare does the same job.
- sipx: the project page and its picture describe version 5.
- dotfiles: the project page describes the docs, the Infra and Cloudflare guides among them, the latest
  release v0.0.6 and the MIT license, with the screenshots of the guides.
- About: the page links the code of this site on GitHub.
- Docs: a diagram of the containers in the architecture guide and a data flow diagram in the privacy register.
- Docs: the README screenshots moved from `docs/screenshots/` to `docs/assets/images/`.

### Removed

- Projects: the `self-hosted` and Store POS pages.
- The Services and Series pages (`/services` goes to Contact).
- The fixed `og-portfolio.png` and `og-blog.png` images (replaced by generated cards).
- Old templates (`portfolio/_about.html`, `ui/project_item.html`) and the project screenshots of the previous design.

### Fixed

- The `theme-color` set by `theme-init.js` matches the page background in both themes.
- Searching on `/projects` hides the sections left empty and ignores rows hidden by a filter.
- The sipx example in the command-line clients guide runs with the published version (the API changed in 5.0.0).
