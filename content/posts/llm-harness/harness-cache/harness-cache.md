---
title: "What the harness cache saves"
summary: "Measure repeated tool work separately from prompt caching and the inference engine's KV cache."
created: 2026-12-22
order: 6
status: draft
category: ai
tags: [LLM, cache, Python]
part: 6
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

I start by calling the note reader twice in the same process. I cache the text by filename and modification time. When I edit the note, I expect to read the new contents.

```python
from functools import lru_cache
from pathlib import Path

@lru_cache(maxsize=32)
def read_cached(path, modified_ns):
    return path.read_text(encoding="utf-8")

note = Path("notes/runbook.md").resolve()
for _ in range(2):
    text = read_cached(note, note.stat().st_mtime_ns)
    print(read_cached.cache_info())
```

![Three layers cache the file read, a prompt prefix and attention states](assets/example.png "Each cache avoids work at a different point in the request.")

## Measure one thing at a time

- **Tool result.** I check hits and misses in the Python process and time the read. The cache lives for as long as the process.
- **Prompt prefix.** I send two requests with an identical beginning and change the question at the end. When the provider reports cached tokens, I record that count with total latency. Eligibility and costs depend on the provider and model.
- **KV cache.** During generation, the runtime can keep previous attention keys and values for reuse on the next token. I look at memory and generation speed in the runtime. I compare again when I change the context length.

I start with a local note. If I cache something shared between users or projects later, the cache key also has to account for who can read that result.

## References

- [OpenRouter prompt caching](https://openrouter.ai/docs/features/prompt-caching)
- [Hugging Face explanation of KV cache](https://huggingface.co/docs/transformers/main/en/cache_explanation)
