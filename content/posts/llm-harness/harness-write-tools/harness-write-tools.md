---
title: "Preview and approve a tool write"
summary: "Preview a Markdown change, ask for explicit approval and avoid a duplicate write."
created: 2026-12-22
order: 13
status: draft
category: ai
tags: [LLM, Python, approvals, tools]
part: 12
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

I let the model suggest a short note, then put it through a separate write step. The example creates `notes/queue-summary.md`, shows a diff from an empty file and waits for an explicit answer. I use a fixed filename and leave an existing note in place.

I save the snippet as `write_note.py` and run it with `python write_note.py`. The function also accepts text from a tool request after the harness has validated it.

```python write_note.py
from difflib import unified_diff
from pathlib import Path

ROOT = Path("notes").resolve()


def create_summary(text):
    path = ROOT / "queue-summary.md"
    lines = text.splitlines(keepends=True)
    print("".join(unified_diff([], lines, "/dev/null", path.name)))
    if input("Digite sim para criar a nota: ") != "sim":
        return "Cancelled"
    ROOT.mkdir(exist_ok=True)
    try:
        with path.open("x", encoding="utf-8") as file:
            file.write(text)
    except FileExistsError:
        if path.is_symlink():
            return "Refused: target is a symbolic link"
        return "Already saved" if path.read_text(encoding="utf-8") == text else "File exists"
    return "Saved"


if __name__ == "__main__":
    print(create_summary("Confira a fila no painel do worker.\n"))
```

![The proposed content is shown as a diff before the write is approved](assets/example.png "Re-running with the same note does not create a second file.")

## Test the repeat

I try once with a refusal, once with approval and once with the same text again. I also try a different proposal after the file exists. That last call stops and I decide separately whether to edit the existing note. This example covers repeated creation of one local file. A remote write or a workflow with several steps needs a durable operation ID and its own retry rules.
