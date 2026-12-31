---
title: Sonare
summary: Softphone SIP desktop em Python com diagnóstico de chamadas.
cover_alt: "A página de histórico do Sonare com uma chamada encerrada aberta: codec, MOS, jitter, RTT e perda numa linha, e o SIP ladder da chamada, com o INVITE, o 200 OK e o RTP enviado e recebido. As chamadas e as contas são de exemplo."
gallery:
  - image: assets/tools.png
    alt: "A página de ferramentas com o Trace aberto: um trace colado, a linha The call was refused with 503 Service Unavailable e o ladder da chamada. O menu ao lado lista as outras ferramentas e as calculadoras."
  - image: assets/home.png
    alt: A página inicial no tema escuro, com as chamadas do dia, a taxa de sucesso e o MOS médio dos últimos 7 dias, um gráfico em anel dos códigos SIP finais, os modos de chamada e cinco contas de exemplo.
  - image: assets/scripts.png
    alt: A página de scripts com quatro scripts de chamada, Measure numbers, Monitor, Simulate IVR e Validate IVR, cada um com quando roda e a última execução.
  - image: assets/accounts.png
    alt: A página de contas com o destaque em laranja e cinco contas de exemplo em UDP, cada uma com um botão de teste e uma chave.
---

O Sonare é um softphone SIP para desktop, escrito em Python, para Windows, macOS e Linux. O objetivo é fazer ou receber
uma chamada e ver na hora o que aconteceu nela.

## O que entrega

- Chamadas em várias contas ao mesmo tempo: com registro, por IP ou local
- De cada chamada, o SIP ladder, o log, o SDP dos dois lados e o relatório de RTP, com perda, jitter e MOS
- Aponta os problemas no log: retransmissão, endereço privado no SDP, roteador com SIP ALG, senha recusada
- Comparação entre duas chamadas e exportação em PCAP, cenário SIPp ou um ZIP com tudo
- Scripts de chamadas de teste, com agendamento e resumo em CSV
- Testes contra o servidor sem fazer chamada: OPTIONS, DNS, TCP, certificado TLS e NAT por STUN
- Análise offline de PCAP, sngrep, ngrep ou log do Asterisk, com ladder e causa da falha
- Leitura de URI, SDP, mensagem SIP, códigos de resposta e regras de discagem da conta
- Calculadoras de banda, troncos, MOS, timers SIP, digest e sub-redes

Fiz a maioria dessas ferramentas também para o navegador: são as ferramentas relacionadas desta página.

## Arquitetura

A interface usa o [Ardor](/projects/ardor) e a engine SIP é o [simple-phone](/projects/simple-phone), com PJSIP. A
engine roda numa thread própria e entrega os eventos numa fila que a interface esvazia. O histórico fica em SQLite e as
senhas no cofre do sistema operacional.

## Desafios

A maior parte veio do comportamento do PJSIP. A primeira conta derruba tudo se o REGISTER dela falhar, então uma conta
âncora, sem registro, é a dona do endpoint. O PJSUA responde sozinho aos 401 e 407, então o estado do registro vem só
dos eventos finais.
