---
title: "The same note tool with Pydantic AI"
summary: "Replace the manual tool loop with typed arguments and a validated answer."
created: 2026-12-22
order: 7
status: draft
category: ai
tags: [LLM, Pydantic AI, Python]
part: 9
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

I take the same question and note from the [manual harness](./harness-from-scratch). I give Pydantic AI a tool that accepts one file and a result type that names the source.

```bash
uv run --with pydantic-ai python typed_harness.py
```

```python typed_harness.py
from typing import Literal

from pydantic import BaseModel
from pydantic_ai import Agent
from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider
from pydantic_ai.usage import UsageLimits

from harness import read_note

class Answer(BaseModel):
    answer: str
    source: Literal["runbook.md"] | None

model = OllamaModel(
    "qwen3:4b", provider=OllamaProvider(base_url="http://127.0.0.1:11434/v1")
)
agent = Agent(model, output_type=Answer)

@agent.tool_plain
def local_note(name: Literal["runbook.md"]) -> str:
    """Read the allowed local note."""
    return read_note({"function": {"name": "read_note", "arguments": {"name": name}}})

result = agent.run_sync(
    "Leia runbook.md e diga como confiro a fila. Se faltar a nota, use source=null.",
    usage_limits=UsageLimits(request_limit=3),
)
print(result.output.model_dump_json())
```

![Pydantic AI runs a tool with typed arguments and checks the result structure](assets/example.png "I still define the files that the tool can read.")

## Compare with the manual loop

I check whether the output has the source and whether the answer matches the note. The schema can reject an invalid field, but it cannot tell me whether the model quoted the right evidence. I still choose the allowed files, the byte limit and the run budget.

For the failure case I rename the note and run again. The tool reports the missing file. I then check whether the structured answer tells me it could not find the source.

## References

- [Pydantic AI with Ollama](https://pydantic.dev/docs/ai/models/ollama/)
- [Pydantic AI function tools](https://pydantic.dev/docs/ai/core-concepts/tools/)
