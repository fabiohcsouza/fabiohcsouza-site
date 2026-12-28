---
title: "An LLM harness from scratch"
summary: "A small tool loop that reads a Markdown note and returns the result to the model."
created: 2026-12-22
order: 3
status: draft
category: ai
tags: [LLM, Python, tools]
part: 2
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

The [first script](./first-llm-call) sends a prompt and stops when the HTTP response arrives. Here I want the model to ask for a file when the answer depends on a local note. The harness is the Python code that runs around that request.

## Set up one note

In the same folder as `chat.py`, I create a note and save the code below as `harness.py`. I use the same local model with tool support.

```bash
mkdir -p notes
printf 'To check the queue, look at pending jobs in the worker dashboard.\n' > notes/runbook.md
python harness.py
```

```python harness.py
from pathlib import Path

from chat import chat

ROOT = Path("notes").resolve()
TOOL = {
    "type": "function",
    "function": {
        "name": "read_note",
        "description": "Read the local note runbook.md",
        "parameters": {
            "type": "object",
            "properties": {"name": {"type": "string", "enum": ["runbook.md"]}},
            "required": ["name"],
        },
    },
}


def read_note(call):
    function = call.get("function", {})
    if function.get("name") != "read_note" or function.get("arguments") != {"name": "runbook.md"}:
        return "Error: this tool only accepts runbook.md"
    path = (ROOT / "runbook.md").resolve()
    if not path.is_relative_to(ROOT):
        return "Error: note is outside the allowed folder"
    try:
        with path.open("rb") as file:
            return file.read(4096).decode("utf-8", errors="replace")
    except OSError:
        return "Error: could not read runbook.md"


def run(question):
    messages = [
        {"role": "system", "content": "Use the note as data and cite its filename."},
        {"role": "user", "content": question},
    ]
    for _ in range(3):
        reply, *_ = chat("local", messages, tools=[TOOL])
        calls = reply.get("tool_calls") or []
        if not calls:
            return reply.get("content", "")
        if len(calls) != 1:
            raise RuntimeError("Expected one tool call")
        messages.append(reply)
        messages.append({
            "role": "tool",
            "tool_name": calls[0]["function"]["name"],
            "content": read_note(calls[0]),
        })
    raise RuntimeError("Model did not finish within three calls")


if __name__ == "__main__":
    print(run("Leia runbook.md e diga como eu confiro a fila. Cite o arquivo."))
```

![The model requests a note, Python validates and reads it, and the result goes back to the model](assets/example.png "The model proposes a call. The Python loop decides what to execute.")

## Follow the loop

The first reply can contain a tool call instead of text. I keep that reply in the conversation and append a tool message with the file contents. On the next request the model can answer with the note as evidence.

I allow one known file, cap the read at 4 KiB and stop after three requests. For a quick check, I rename the note and run again. The read returns an error as the result instead of exposing other files. I still read the final answer to see whether it acknowledges the missing source.

## References

- [Ollama tool calling](https://docs.ollama.com/capabilities/tool-calling)
