---
title: "Onde entram tools, rules e hooks"
summary: "Valido a chamada proposta, aplico a regra em Python e registro a execução."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

No [harness escrito na mão](./harness-from-scratch), o modelo pede para ler uma nota. Divido isso em três partes. A tool define o que está disponível. Uma regra confere se aquela chamada pode rodar. Um hook recebe um evento antes ou depois do trabalho.

## Executo a ferramenta por um só lugar

Salvo como `execution.py` ao lado de `harness.py`. Rodo `python execution.py` para ver uma chamada aceita e outra recusada.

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

![Uma chamada de ferramenta passa por uma regra e gera eventos de execução](assets/example.pt.png "O modelo propõe a chamada. O Python confere e emite os eventos.")

A primeira chamada imprime `requested`, `started` e `finished`. A segunda imprime `requested` e `denied`. No trace ficam os nomes da ferramenta e do evento. O texto da nota fica de fora.

## Onde coloco cada regra

Coloco convenções de escrita e instruções da tarefa no prompt. Coloco caminhos permitidos, permissões, limites e confirmações obrigatórias no código. Numa ferramenta que escreve, eu conferiria a mudança prevista e registraria a confirmação antes de executar.

Aqui o hook só observa. Posso ligá-lo a um trace ou a um gravador de testes sem mudar quais chamadas são aceitas. Guardo o resultado da ferramenta separado desses eventos para mandar ao modelo só o que ele precisa.

## Referências

- [Chamadas de ferramentas no Ollama](https://docs.ollama.com/capabilities/tool-calling)
