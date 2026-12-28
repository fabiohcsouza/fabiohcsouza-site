---
title: "Meu primeiro harness de LLM em Python"
summary: "Um loop pequeno que lê uma nota em Markdown e devolve o resultado ao modelo."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

O [primeiro script](./first-llm-call) manda a pergunta e termina quando chega a resposta HTTP. Aqui quero que o modelo peça um arquivo quando a resposta depende de uma nota local. Chamo de harness o código Python que organiza essa execução.

## Uma nota para testar

Na pasta do `chat.py`, crio a nota e salvo o código abaixo como `harness.py`. Uso o mesmo modelo local, com suporte a chamadas de ferramenta.

```bash
mkdir -p notes
printf 'Para conferir a fila, veja as tarefas pendentes no painel do worker.\n' > notes/runbook.md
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

![O modelo pede uma nota, o Python valida e lê o arquivo e devolve o resultado](assets/example.pt.png "O modelo pede a chamada. O loop em Python decide o que executa.")

## O que acontece no loop

A primeira resposta pode trazer uma chamada de ferramenta. Guardo essa resposta no histórico e acrescento uma mensagem com o conteúdo do arquivo. Na próxima chamada, o modelo já tem a nota para responder.

Libero um arquivo conhecido, limito a leitura a 4 KiB e paro depois de três chamadas. Para conferir o erro, renomeio a nota e rodo de novo. A função devolve que não conseguiu ler o arquivo. Na resposta final, confiro se o modelo avisou que ficou sem a fonte.

## Referências

- [Chamadas de ferramenta no Ollama](https://docs.ollama.com/capabilities/tool-calling)
