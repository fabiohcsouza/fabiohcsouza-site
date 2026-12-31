---
title: simple-phone
summary: Telefone SIP para o terminal e para testes em Python.
cover_alt: Um exemplo em Python com o simple-phone, que liga para 1002, envia os dígitos DTMF 1234# e imprime o fluxo SIP da chamada e o MOS.
---

O simple-phone faz e atende chamadas SIP pelo terminal ou por código Python. O objetivo é testar um PABX, um tronco SIP
ou uma rota num script ou num job de CI: a chamada precisa ser atendida, ter áudio e sair com código diferente de zero
quando não tiver. O [Sonare](/projects/sonare) usa o simple-phone como engine SIP.

## O que entrega

- Linha de comando para fazer e atender chamadas, enviar OPTIONS e mensagens SIP e rodar diagnóstico
- API em Python em versões assíncrona (asyncio) e síncrona
- Relatório de cada chamada: trace SIP, perda, jitter e RTT do RTP, DTMF recebidos e MOS estimado
- Hold, transferência, conferência, BLF, gravação e detecção de secretária eletrônica
- Wheels para Linux, Windows e macOS

## Arquitetura

Os comandos chegam à engine como futures e os eventos voltam para o loop do asyncio. O cibuildwheel compila o PJSIP
estático, com bindings do SWIG, dentro de cada wheel. Os testes fazem chamadas reais em localhost e contra um Asterisk
no Docker.

## Desafios

O PJSIP exige uma thread só e derruba o processo se o ciclo de vida de uma chamada for desrespeitado, então só a thread
da engine chama o PJSUA2.

O PJSUA2 não expõe o estado de BLF: um módulo meu no PJSIP captura as mensagens SIP, e o Python lê os NOTIFY.
