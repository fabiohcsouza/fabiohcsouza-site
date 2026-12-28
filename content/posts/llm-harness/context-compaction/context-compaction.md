---
title: "What I keep when context grows"
summary: "Shorten a conversation while keeping decisions, evidence and recent tool results."
created: 2026-12-22
order: 4
status: draft
category: ai
tags: [LLM, context, compaction]
part: 4
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

The harness sends its message history on every call. A full document returned by a tool can cost more context than the conversation around it. I limit the tool output first and keep the turns that still matter.

## Compact whole turns

I treat a user message, a tool request and its result as a group. If I keep a turn, I keep its messages together. Before compacting, I finish the active tool call and keep its result with the current turn.

For this example I keep the last two turns. From the older ones I keep the current task, decisions, source references and open questions. I keep the full history outside the prompt so I can check what the compacted version dropped.

```python
def compact(system_prompt, turns, summary):
    # turns groups messages by user turn, including any tool round trips.
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "Earlier conversation summary:\n" + summary},
    ]
    for turn in turns[-2:]:
        messages.extend(turn)
    return messages
```

![Full history becomes a summary and two intact recent turns](assets/example.png "A turn can include the tool request and its result.")

## Check what disappeared

My first test is a note with two requirements: use `runbook.md` and quote the queue threshold before recommending a restart. I inspect the compacted version and answer the same question again. If the threshold disappears, I keep that evidence or retrieve the original note before answering.

Keeping two turns makes the example easy to follow. In the real loop I reserve room for the next answer and count the tokens of the messages and tool definitions the model will receive.

## References

- [Ollama context length](https://docs.ollama.com/context-length)
