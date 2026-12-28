---
title: "De onde retomo uma execução do harness"
summary: "Guardo um turno completo e retomo sem repetir a leitura da nota."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

Quando o processo para, quero saber o que já aconteceu. Guardo um checkpoint com as mensagens da próxima chamada. No leitor de notas, salvo o pedido de ferramenta e seu resultado juntos. Aqui uso um arquivo dedicado a uma execução local.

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

![Um turno completo é salvo antes da próxima chamada ao modelo](assets/example.pt.png "Ao reiniciar, carrego as mensagens salvas na fronteira do turno.")

Para testar a retomada, salvo o exemplo uma vez, fecho o Python, importo `load` de `checkpoint.py` e confiro o resultado. No loop, salvo quando a ferramenta termina e retomo com aquelas mensagens. Se o processo cair antes de salvar, pode ler a nota de novo. Se uma ferramenta altera algo, preciso impedir que a mesma operação seja aplicada duas vezes.

## Onde entram as outras camadas

Deixo tempo e contagem de tokens no adaptador do provedor. Dentro da execução entram orçamento de contexto, ferramentas e condição de parada. Em torno dela entram cancelamento, checkpoints, novas tentativas para falhas temporárias e traces. Para reproduzir um teste, devolvo ao loop as respostas que gravei e verifico se uma mudança no código alterou a próxima ação.

## Referências

- [pathlib no Python: substituir um arquivo](https://docs.python.org/3/library/pathlib.html#pathlib.Path.replace)
