---
title: sipx
summary: Biblioteca e linha de comando SIP em Python, sem dependências.
cover_alt: Um exemplo em Python com o sipx, que liga para 700 como ramal 1001, envia os dígitos DTMF 42# e imprime o status e o tempo de estabelecimento da chamada.
---

O sipx é uma biblioteca SIP em Python com uma linha de comando. O objetivo é mandar SIP de um script com poucas linhas
e escrever testes SIP em código Python. Não tem dependências em tempo de execução.

## O que entrega

- `AsyncUserAgent`, cliente e servidor no mesmo socket: registro, chamadas, transferência, mensagens, presença e BLF
- RTP com G.711, RTCP e DTMF, e um relatório de cada chamada
- Autenticação digest, em UDP, TCP e TLS
- Na linha de comando, `sipx call` com o ladder da chamada, `sipx answer` e `sipx send`, que manda uma mensagem SIP de um arquivo do jeito que está escrita
- Testes SIP em Python com `sipx run`, e o `sipx bench`, um editor de terminal para escrever e rodar

## Arquitetura

O núcleo do protocolo não faz I/O: mensagens, SDP, transações, diálogos, autenticação e RTP. Em volta dele ficam os
transportes UDP, TCP e TLS e o agente asyncio. O núcleo é testado sem rede, e um laboratório com Asterisk e SIPp no
Docker roda os exemplos.

## Desafios

Seguir a RFC 3261 e as extensões dela nos pontos que aparecem numa rede de verdade: retransmissão em UDP com backoff
T1/T2, ACK automático de resposta não-2xx, rport e PRACK. O G.711 é escrito em Python porque o `audioop` saiu da
biblioteca padrão no 3.13. A versão 5 foi reescrita, e a API não é a mesma da 4.
