---
title: "Streaming and cancelling a model response"
summary: "Read a response as it arrives and measure both first text and total request time."
created: 2026-12-22
order: 11
status: draft
category: ai
tags: [LLM, Ollama, streaming]
part: 10
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

In the [first post](./first-llm-call) I wait for the whole HTTP response. Here I want to show text as it arrives and let the reader stop the request with Ctrl+C.

I save this as `stream.py` and run `python stream.py` with Ollama and `qwen3:4b` ready.

```python stream.py
import json
from time import perf_counter
from urllib.request import Request, urlopen

payload = {
    "model": "qwen3:4b",
    "stream": True,
    "messages": [{"role": "user", "content": "Quando uso uma fila de tarefas?"}],
}
request = Request("http://127.0.0.1:11434/api/chat",
                  data=json.dumps(payload).encode(),
                  headers={"Content-Type": "application/json"})

start = perf_counter()
first = None
try:
    with urlopen(request, timeout=120) as response:
        for line in response:
            event = json.loads(line)
            if event.get("error"):
                raise RuntimeError(event["error"])
            chunk = event.get("message", {}).get("content", "")
            if chunk:
                first = perf_counter() - start if first is None else first
                print(chunk, end="", flush=True)
            if event.get("done"):
                print(f"\nfirst_text={first} | total={perf_counter()-start:.2f}s"
                      f" | output={event.get('eval_count')}")
                break
        else:
            raise RuntimeError("Stream ended without a final event")
except KeyboardInterrupt:
    print("\nCancelled locally; final usage unknown.")
```

![The first text chunk arrives before the final timing and usage fields](assets/example.png "I record when text first becomes visible and read usage when the stream ends.")

## What I measure

The first line might carry metadata or reasoning. I start the visible-text measurement at the first nonempty content chunk. One chunk can contain several tokens, so this is time to first visible text. The terminal event gives me the output token count.

I run once to completion, then interrupt a second request. Closing the HTTP response stops my reader. I mark the example as cancelled locally and leave its final usage unknown. A harness that already started a tool also needs to decide what can safely be interrupted.

## References

- [Ollama streaming](https://docs.ollama.com/api/streaming)
