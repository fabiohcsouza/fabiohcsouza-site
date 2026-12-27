---
title: Como confiro uma chamada no Sonare
summary: A chamada de teste, o ladder SIP e o relatório RTP, as ferramentas para o servidor e a rede, e como tiro uma chamada do Sonare.
cover_alt: Histórico de chamadas do Sonare com métricas de qualidade RTP e o ladder SIP aberto.
---

Uso o Sonare para fazer uma chamada de teste e ver quais mensagens e qual mídia chegaram ao softphone. O histórico reúne o ladder SIP, os logs e o relatório RTP da mesma chamada.

## Instalação

A [última release](https://github.com/fabiohcsouza/sonare/releases/latest) tem `.msi` e `.zip` portátil para Windows, `.dmg` para macOS com chip Apple e `.AppImage` para Linux. Eles não são assinados, então o Windows e o macOS avisam na primeira execução. O [guia de instalação](https://github.com/fabiohcsouza/sonare/blob/master/docs/pt-BR/installation.md) mostra onde liberar.

Com o [uv](https://docs.astral.sh/uv/), rodo direto do PyPI:

```bash
uvx sonare                          # roda sem instalar
uv tool install sonare              # instala
```

No Linux, o uv compila uma das dependências e precisa de um compilador C:

```bash
sudo apt install build-essential    # Debian
sudo pacman -S base-devel           # Arch
```

## O que confiro antes de discar

Em **Ferramentas**, envio OPTIONS para minha ponta de laboratório e vejo se ela responde e em quanto tempo. Em **Rede**, resolvo A, AAAA e SRV e abro a porta TCP. **Testar TLS** mostra o certificado, ou por que ele foi recusado, e **Testar NAT** pergunta a um servidor STUN qual endereço ele vê para a minha máquina.

Uma página no navegador não abre socket UDP nem TCP, então esses testes só existem no Sonare. Os outros também estão aqui no blog:

| No Sonare | No navegador |
| --- | --- |
| URI, SDP, Mensagem | [URI](./sip-uri-parser), [SDP](./sdp-inspector), [mensagem](./sip-message-parser) |
| Códigos | [códigos de resposta](./sip-response-codes) |
| Discagem | [plano de discagem](./dialplan-tester) |
| Trace | [fluxo de chamada](./sip-flow) |
| Banda, Troncos, MOS | [banda](./voip-bandwidth), [Erlang B](./erlang-b), [MOS](./voip-quality) |
| Timers SIP, Digest, Sub-rede | [timers](./sip-timers), [digest](./digest-calculator), [sub-redes](./subnet-calculator) |

## O que confiro depois de discar

Faço uma chamada entre duas contas de laboratório, falo dos dois lados, envio um dígito DTMF e desligo. Abro o **Histórico** e leio o ladder SIP e o relatório RTP. Anoto codec, jitter, perda, RTT e MOS junto do Call-ID. O dígito aparece no ladder, com o método de envio e a duração.

As outras abas da chamada respondem o que vem depois:

- **Log** começa pelo que chama atenção: retransmissão, endereço privado no SDP enviado a um destino público, SIP reescrito pelo SIP ALG de um roteador, senha recusada ou demora para chamar.
- **SDP** põe cada oferta ao lado da resposta.
- **Comparar** mostra os ladders de duas chamadas lado a lado e uma tabela do que difere. Abro uma que funcionou e uma que falhou.

O relatório é o que o softphone viu. Uso uma captura quando preciso comparar o que chegou a dois pontos diferentes ou ver como um [evento DTMF](./dtmf-analysis) passou pela rede. Comparo o Call-ID no mesmo trecho SIP e os destinos da mídia no SDP.

## Tirar a chamada do Sonare

No menu **…** de uma chamada encerrada, exporto:

- Um `.pcap` com as mensagens SIP, que abre no [Wireshark](./sip-capture) e na ferramenta de [fluxo de chamada](./sip-flow). O Sonare monta esse arquivo com as mensagens que ele viu, sem as credenciais. Não é uma captura da rede.
- Um **cenário SIPp**, ponto de partida para [repetir a chamada](./sipp-scenarios) sem o softphone.
- Um `.zip` com resumo, ladder, mensagens, `.pcap`, relatório e log, para anexar num chamado. Números e endereços vão junto, e os dígitos digitados na chamada também.

## Ler um trace de outro lugar

Quando a chamada não passou pelo Sonare, colo em **Ferramentas → Trace** o que copiei do sngrep, do ngrep ou do log do Asterisk, ou abro o `.pcap`. Ele desenha o ladder e diz por que a chamada falhou. O arquivo não sai da minha máquina. SIP sobre TLS não aparece, porque está cifrado.

![Ferramenta Trace do Sonare com um trace colado, o aviso de que a chamada foi recusada com 503 e o ladder SIP](assets/tools.png "A primeira linha dá o motivo, 503 Service Unavailable, e o ladder mostra que ele veio depois do 401 e do 100 Trying.")

## Repetir o mesmo teste

Em **Scripts** posso rodar etapas como ligar, aguardar, enviar DTMF e checar a qualidade. Mantenho o destino e as etapas quando comparo uma mudança na rede ou na conta.

![Tela de scripts do Sonare com exemplos de medição, monitoramento e URA](assets/scripts.png "Uso um script quando quero repetir a mesma chamada e o teste de URA.")

Depois de algumas execuções, a tela inicial mostra se os códigos SIP finais ou o MOS mudaram.

![Tela inicial do Sonare com contagem de chamadas, códigos SIP finais e resumo de MOS](assets/home.png "Uso a tela inicial para perceber mudanças nos resultados das chamadas e na qualidade antes de abrir uma chamada individual.")

## Referências

- [Instalação do Sonare](https://github.com/fabiohcsouza/sonare/blob/master/docs/pt-BR/installation.md) e [guia de uso](https://github.com/fabiohcsouza/sonare/blob/master/docs/pt-BR/user-guide/README.md)
