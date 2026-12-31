---
title: Yealink Manager
summary: Classe Python que controla um telefone Yealink por HTTP.
cover_alt: Um exemplo em Python com o yealink-manager, que seleciona a linha 1 de um telefone, lê o status, disca 1234 e desliga.
---

O Yealink Manager controla um telefone IP Yealink com Python. O objetivo é discar, atender e ler o status do telefone a
partir de um script.

## O que entrega

- Controle de chamada: discar, atender, desligar, rediscar, hold e DTMF
- Áudio e linhas: mudo, viva-voz, volume e linha
- Status do telefone, screenshot do display, reboot e auto provisioning

## Arquitetura

Uma classe manda requisições HTTP GET para a Action URI do telefone com httpx. Cada método é uma requisição.
