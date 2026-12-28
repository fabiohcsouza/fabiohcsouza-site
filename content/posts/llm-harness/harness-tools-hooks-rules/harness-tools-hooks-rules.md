---
title: "Where I put tools, rules and hooks"
summary: "Validate a proposed tool call, apply a rule in Python and record the execution."
created: 2026-12-22
order: 8
status: draft
category: ai
tags: [LLM, Python, tools, hooks]
part: 3
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

In the [manual harness](./harness-from-scratch), the model asks to read a note. I split that into three decisions. The tool defines what is available. A rule checks whether this call can run. A hook receives an event before or after the work.

## Run the tool through one place

I save this as `execution.py` beside `harness.py`. To try both paths I run `python execution.py`.

```python execution.py
from harness import read_note

TOOLS = {"read_note": read_note}


def execute(name, arguments, emit):
    emit("requested", name)
    if name not in TOOLS or arguments != {"name": "runbook.md"}:
        emit("denied", name)
        return "Error: tool or arguments denied"

    emit("started", name)
    try:
        return TOOLS[name]({"function": {"name": name, "arguments": arguments}})
    finally:
        emit("finished", name)


if __name__ == "__main__":
    execute("read_note", {"name": "runbook.md"}, print)
    execute("read_note", {"name": "../secret.txt"}, print)
```

![A proposed tool call passes through a policy and produces execution events](assets/example.png "The model proposes a call; Python checks it and emits events.")

The first call prints the event sequence `requested`, `started`, `finished`. The second prints `requested`, `denied`. I log the event names and tool name. The note itself stays out of this trace.

## Where each rule lives

I put writing conventions and task instructions in the prompt. I put allowed paths, tool permissions, budgets and required confirmations in code. For a tool that writes, I would validate the intended change and record the confirmation before executing it.

The hook here only observes. I can connect it to a trace or test recorder without changing what counts as an allowed call. I keep the tool result separate from those events so the next model request only gets the information it needs.

## References

- [Ollama tool calling](https://docs.ollama.com/capabilities/tool-calling)
