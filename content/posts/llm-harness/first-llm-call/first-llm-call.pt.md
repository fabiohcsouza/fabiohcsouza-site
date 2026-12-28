---
title: "Minha primeira chamada de LLM em Python"
summary: "Mando a mesma pergunta a um modelo local e a um remoto e meço tempo e tokens."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

Começo com uma pergunta e dois endereços. Mando a mesma mensagem para o Ollama na minha máquina e para um modelo no OpenRouter. Uso a biblioteca padrão do Python para ver o que sai no pedido e o que volta na resposta.

## Como eu rodo

Com o Ollama instalado, subo o servidor e baixo o modelo local uma vez. Se o servidor já estiver rodando, pulo o primeiro comando.

```bash
ollama serve
```

Em outro terminal, com o código abaixo salvo como `chat.py`:

```bash
ollama pull qwen3:4b
python chat.py local
```

Para a chamada remota, configuro `OPENROUTER_API_KEY` no shell, sem colocar a chave no arquivo, e escolho um ID no catálogo. O pedido envia a pergunta de exemplo ao provedor e pode gerar cobrança.

```bash
read -rs OPENROUTER_API_KEY  # cole a chave e pressione Enter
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

![Uma pergunta vai para o Ollama e o OpenRouter, e os dois devolvem tempo e contagem de tokens](assets/example.pt.png "Cada endpoint devolve um JSON diferente. Extraio os mesmos campos das duas respostas.")

## O que eu meço

Anoto a primeira execução à parte e repito cada comando três vezes. O cronômetro pega o pedido e a resposta HTTP inteiros, incluindo o tempo de carregar o modelo ou de rede. Com streaming desligado, essa é a latência total. Para medir o tempo até o primeiro token, preciso ler a resposta em streaming.

Olho os tokens de entrada e saída em separado. A tokenização e a forma de contar podem variar entre os modelos. Se aparece `None`, aquela resposta veio sem a contagem. Também confiro se a resposta resolveu a tarefa, principalmente quando um modelo escreveu bem mais que o outro.

## Referências

- [API de chat do Ollama](https://docs.ollama.com/api/chat)
- [Chat Completions do OpenRouter](https://openrouter.ai/docs/api-reference/chat-completion)
