---
title: "Where I resume a harness run"
summary: "Save a completed turn and resume without reading the same note again."
created: 2026-12-22
order: 10
status: draft
category: ai
tags: [LLM, Python, checkpoint, replay]
part: 8
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

When a run stops, I want to know what already happened. I keep a checkpoint with the messages the next request needs. For the note reader, I save the assistant's tool request and its result together. Here I use a dedicated file for one local run.

```python checkpoint.py
import json
from pathlib import Path

FILE = Path("run.json")


def save(messages):
    temp = FILE.with_suffix(".tmp")
    temp.write_text(json.dumps(messages), encoding="utf-8")
    temp.replace(FILE)


def load():
    return json.loads(FILE.read_text(encoding="utf-8"))


if __name__ == "__main__":
    save([
        {"role": "user", "content": "Onde confiro a fila?"},
        {"role": "assistant", "content": "", "tool_calls": [{
            "function": {"name": "read_note", "arguments": {"name": "runbook.md"}}
        }]},
        {"role": "tool", "tool_name": "read_note", "content": "Veja o painel do worker."},
    ])
    print(load())
```

![A completed turn is saved before the next model request](assets/example.png "After a restart I load the messages saved at the boundary.")

To test a restart, I save the example once, close Python, import `load` from `checkpoint.py` and inspect the result. In the loop I save after the tool returns and resume from those messages. If the process dies before saving, a read may happen again. A tool that changes something needs its own way to avoid applying the same operation twice.

## Where the other layers fit

I keep timing and token counts in the provider adapter. Inside the run I need a context budget, tool execution and a stop condition. Around the run I need cancellation, checkpoints, retries for temporary failures and traces. For playback I can feed recorded replies back into the loop and see whether a code change altered the next action.

## References

- [Python pathlib: replace a file](https://docs.python.org/3/library/pathlib.html#pathlib.Path.replace)
