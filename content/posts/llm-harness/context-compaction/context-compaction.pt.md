---
title: "O que guardo quando o contexto cresce"
summary: "Encurto o histórico e confiro se as decisões e a fonte continuam lá."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

O harness manda o histórico a cada chamada. Um documento inteiro que voltou de uma ferramenta pode ocupar mais contexto que a conversa em torno dele. Começo limitando a saída da ferramenta e mantendo os turnos que ainda importam.

## Compacto por turno

Trato a pergunta, o pedido da ferramenta e o resultado como um grupo. Se mantenho o turno, mantenho essas mensagens juntas. Antes de compactar, termino a chamada ativa e guardo o resultado com o turno atual.

Neste exemplo, mantenho os dois últimos turnos. Dos anteriores, guardo a tarefa, as decisões, as fontes e o que ficou em aberto. Deixo o histórico inteiro fora do prompt para conferir depois o que sumiu.

```python
def compact(system_prompt, turns, summary):
    # turns groups messages by user turn, including any tool round trips.
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "Earlier conversation summary:\n" + summary},
    ]
    for turn in turns[-2:]:
        messages.extend(turn)
    return messages
```

![O histórico inteiro vira um resumo com os dois últimos turnos intactos](assets/example.pt.png "O pedido da ferramenta fica junto de seu resultado.")

## Confiro o que sumiu

Meu primeiro teste é uma nota com dois requisitos: usar o `runbook.md` e citar o limite da fila antes de sugerir reinício. Leio a versão compactada e faço a mesma pergunta de novo. Se o limite sumir, guardo essa evidência ou busco a nota original antes de responder.

Dois turnos deixam o exemplo fácil de acompanhar. No loop real, reservo espaço para a próxima resposta e conto os tokens das mensagens e das definições de ferramenta que vão para o modelo.

## Referências

- [Tamanho do contexto no Ollama](https://docs.ollama.com/context-length)
