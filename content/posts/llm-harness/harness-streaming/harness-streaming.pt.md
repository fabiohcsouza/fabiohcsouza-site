---
title: "Como leio e cancelo uma resposta em streaming"
summary: "Leio a resposta à medida que chega e meço o primeiro trecho de texto e o tempo total."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

No [primeiro post](./first-llm-call), espero a resposta HTTP inteira. Aqui quero mostrar o texto conforme ele chega e parar a leitura com Ctrl+C.

Salvo como `stream.py` e rodo `python stream.py` com o Ollama e o `qwen3:4b` prontos.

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

![O primeiro trecho de texto chega antes das métricas finais](assets/example.pt.png "Anoto quando o texto aparece e leio a contagem de tokens no fim.")

## O que eu meço

A primeira linha pode trazer metadados ou raciocínio. Começo a medir o texto visível no primeiro trecho com conteúdo. Um trecho pode trazer vários tokens, então a medida é o tempo até aparecer texto. No evento final, leio a quantidade de tokens de saída.

Rodo uma vez até o fim e interrompo a segunda com Ctrl+C. Fechar a resposta HTTP encerra minha leitura. Registro o cancelamento no cliente e deixo o consumo final em aberto. Quando o harness já iniciou uma ferramenta, também preciso decidir se aquele trabalho pode ser interrompido.

## Referências

- [Streaming no Ollama](https://docs.ollama.com/api/streaming)
