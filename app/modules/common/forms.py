"""What every public form shares.

Browser checks are UX only, these models are the real boundary. Every field is length-capped; single-line fields reject
every control character, line/paragraph separators and bidi overrides (they end up in e-mail subjects and headers);
the message keeps only tab and line breaks; e-mail addresses reject the characters that would let a display name
smuggle another recipient."""

from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints

_CTRL = r"\x00-\x1f\x7f-\x9f\u2028\u2029\u202a-\u202e\u2066-\u2069"
_TEXT = r"\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f"  # control characters except tab, LF and CR
_PART = rf'[^@\s<>",;:()\[\]\\{_CTRL}]+'
Email = Annotated[str, StringConstraints(strip_whitespace=True, to_lower=True, max_length=254, pattern=rf"^{_PART}@{_PART}\.{_PART}$")]


def line(min_length: int, max_length: int) -> StringConstraints:
    return StringConstraints(strip_whitespace=True, min_length=min_length, max_length=max_length, pattern=rf"^[^{_CTRL}]*$")


def paragraph(min_length: int, max_length: int) -> StringConstraints:
    return StringConstraints(strip_whitespace=True, min_length=min_length, max_length=max_length, pattern=rf"^[^{_TEXT}]*$")


class Form(BaseModel):
    """Fields every form carries: the honeypot and the Turnstile token."""

    model_config = ConfigDict(extra="ignore", str_max_length=10_000)
    website: Annotated[str, StringConstraints(max_length=200)] = ""  # honeypot: real people leave it empty
    turnstile: Annotated[str, StringConstraints(max_length=2048)] = ""

    @property
    def is_bot(self) -> bool:
        return bool(self.website.strip())
