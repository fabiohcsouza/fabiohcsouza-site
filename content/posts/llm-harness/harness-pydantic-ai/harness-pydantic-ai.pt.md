---
title: "A mesma ferramenta com Pydantic AI"
summary: "Refaço a leitura com Pydantic AI e confiro o que muda no loop."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

Pego a pergunta e a nota do [harness escrito na mão](./harness-from-scratch). Passo ao Pydantic AI uma ferramenta que aceita um arquivo e um tipo de resposta que inclui a fonte.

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

![Pydantic AI roda a ferramenta com argumentos tipados e valida a estrutura da resposta](assets/example.pt.png "A lista de arquivos que a ferramenta pode ler continua no meu código.")

## Comparo com o loop manual

Confiro se a saída traz a fonte e se a resposta bate com a nota. O schema pode rejeitar um campo inválido. Para saber se o modelo citou a evidência certa, preciso conferir a nota. Arquivos permitidos, limite de leitura e orçamento de chamadas continuam sendo decisões minhas.

Para testar o erro, renomeio a nota e rodo de novo. A ferramenta devolve que o arquivo faltou. Depois confiro se a resposta estruturada registra que ficou sem a fonte.

## Referências

- [Pydantic AI com Ollama](https://pydantic.dev/docs/ai/models/ollama/)
- [Ferramentas no Pydantic AI](https://pydantic.dev/docs/ai/core-concepts/tools/)
