---
title: "My first LLM call in Python"
summary: "I send the same prompt to a local model and a remote one and measure time and tokens."
created: 2026-12-22
order: 2
status: draft
category: ai
tags: [LLM, Python, Ollama]
part: 1
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

I start with one question and two endpoints. I send the same message to Ollama on my machine and to a model over OpenRouter. I use Python's standard library so I can see the request and the response.

## Run it

With Ollama installed and its server running, I download the local model once. If the server is already up, I skip the first command.

```bash
ollama serve
```

In another terminal, with the script below saved as `chat.py`:

```bash
ollama pull qwen3:4b
python chat.py local
```

For the remote call I set `OPENROUTER_API_KEY` in my shell without putting it in the file, and use a model ID from the provider's catalog. That request sends the example prompt to the provider and may incur a charge.

```bash
read -rs OPENROUTER_API_KEY  # paste the key and press Enter
export OPENROUTER_API_KEY
export OPENROUTER_MODEL=openai/gpt-4.1-mini
python chat.py remote
```

```python chat.py
import json
import os
import sys
from time import perf_counter
from urllib.request import Request, urlopen

PROMPT = "Explique em duas frases quando eu usaria uma fila de tarefas."


def chat(backend, messages, **options):
    headers = {"Content-Type": "application/json"}
    if backend == "local":
        url = "http://127.0.0.1:11434/api/chat"
        model = os.getenv("OLLAMA_MODEL", "qwen3:4b")
    elif backend == "remote":
        url = "https://openrouter.ai/api/v1/chat/completions"
        model = os.environ["OPENROUTER_MODEL"]
        headers["Authorization"] = "Bearer " + os.environ["OPENROUTER_API_KEY"]
    else:
        raise ValueError(f"Unknown backend: {backend}")

    payload = {"model": model, "messages": messages, "stream": False, **options}
    request = Request(url, data=json.dumps(payload).encode(), headers=headers)
    start = perf_counter()
    with urlopen(request, timeout=120) as response:
        result = json.load(response)
    elapsed = perf_counter() - start

    if backend == "local":
        message = result["message"]
        tokens_in = result.get("prompt_eval_count")
        tokens_out = result.get("eval_count")
    else:
        message = result["choices"][0]["message"]
        usage = result.get("usage") or {}
        tokens_in = usage.get("prompt_tokens")
        tokens_out = usage.get("completion_tokens")
    return message, elapsed, tokens_in, tokens_out


if __name__ == "__main__":
    backend = sys.argv[1] if len(sys.argv) > 1 else "local"
    message, elapsed, tokens_in, tokens_out = chat(
        backend, [{"role": "user", "content": PROMPT}]
    )
    print(message.get("content") or "")
    print(f"{elapsed:.2f} s | input={tokens_in} | output={tokens_out}")
```

![One prompt branches to Ollama and OpenRouter, then both return time and token counts](assets/example.png "The endpoints return different JSON. I extract the same fields from each response.")

## Read the numbers

I record the first request separately and repeat each command three times. The clock covers the whole HTTP request and response, including model loading or network time. With streaming off it gives me total latency. I would need streaming to measure time to the first token.

I look at input and output tokens independently. Tokenizers and accounting can differ between models. `None` means the endpoint left the count out. I compare the quality of the answer alongside the time, especially when one model answers with much more text.

## References

- [Ollama Chat API](https://docs.ollama.com/api/chat)
- [OpenRouter Chat Completions](https://openrouter.ai/docs/api-reference/chat-completion)
