---
title: Construindo um harness de LLM
summary: Da primeira chamada HTTP local a um loop em Python com ferramentas, contexto e memória.
cover_alt: "Um cabo e trilhas de circuito ligam dois blocos escuros."
---

Faço uma pergunta sobre uma nota local em Markdown e confiro se a resposta diz de qual arquivo veio a informação. Uso a mesma nota enquanto monto o harness.

## Rodar uma chamada e uma ferramenta

[Faço a primeira chamada de LLM](./first-llm-call), [escrevo o loop na mão](./harness-from-scratch) e [encaixo tools, rules e hooks na execução](./harness-tools-hooks-rules).

## Gerenciar contexto

[Compacto a conversa](./context-compaction) quando ela cresce, [recupero uma decisão](./harness-memory) em outra sessão e [meço o que o cache reaproveita](./harness-cache).

## Delegar e retomar

[Passo um procedimento e uma tarefa a um agente](./harness-skills-agents) e depois [salvo um checkpoint](./harness-state-replay) para retomar uma execução interrompida.

## Repetir com uma biblioteca

[Refaço a mesma ferramenta com Pydantic AI](./harness-pydantic-ai) e comparo o que a biblioteca assume com as regras que ainda defino no Python.

## Levar o harness além do exemplo inicial

[Leio a resposta em streaming e cancelo](./harness-streaming), [reproduzo uma falha](./harness-evals) e [confirmo uma escrita](./harness-write-tools). Depois [chamo a ferramenta pelo MCP](./harness-mcp-tools) e [testo o que acontece quando a nota traz instruções próprias](./harness-untrusted-context).
