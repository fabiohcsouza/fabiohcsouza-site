E-mail texts. First line `Subject: …`, then a blank line, then the body. Rendered by `app.infrastructure.mail.compose()` with
Jinja (no autoescape: plain text, never HTML; the values are validated at the form boundary, see app/modules/common/forms.py).

- lead.txt: a contact message, to the owner, in English (app.modules.contact.tasks).
- confirm.txt, post.txt: to newsletter subscribers, in their language (app.modules.newsletter.tasks, app.__main__).
