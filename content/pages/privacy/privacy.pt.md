---
title: Privacidade
lead: "O que o site e os meus bots guardam sobre você e como pedir para apagar."
---

Eu sou o Fabio Souza e decido o que acontece com esses dados. Para qualquer assunto desta página, escreva para
[contact@fabiohcsouza.dev](mailto:contact@fabiohcsouza.dev).

## O que fica guardado

### Contato

Assunto, nome, e-mail, telefone (se informado) e a mensagem, para eu poder responder. Ficam 2 anos no
banco de dados do site e na minha caixa de e-mail, e depois são apagados. Base legal: meu legítimo interesse em responder a
quem escreve, ou os passos anteriores a um contrato que você pediu.

### Newsletter do blog

Seu e-mail, o idioma da página onde você se inscreveu, as datas de inscrição e de confirmação
e quais posts já foram enviados para você. Uso só para mandar os posts novos. Base legal: o seu consentimento, dado
quando você confirma por e-mail. Se você não confirmar, o endereço é apagado em 7 dias. Todo e-mail tem um link para
cancelar, e cancelar apaga o endereço na hora.

### Endereço IP

Usado só para barrar abusos (requisições ou envios demais), e apagado em até 1 dia. Base legal:
legítimo interesse em manter o site no ar.

### Visitas

Contadas pelo Cloudflare Web Analytics, sem cookies e sem identificar quem visita.

### Curtidas

Só o total de cada post, sem saber quem curtiu.

## Apps e bots

Tenho bots no WhatsApp, como o work-radar, que usam a WhatsApp Cloud API da Meta. Hoje só respondem ao meu número:
mensagem de outro número é ignorada e não fica salva.

Cada bot guarda as mensagens recebidas e enviadas, o histórico da conversa e as notas que pediram para ele lembrar,
num banco de dados SQLite no meu servidor. O número de WhatsApp com quem ele fala fica na configuração. Fica tudo ali até você
pedir para apagar. Base legal: meu legítimo interesse em responder a quem escreve.

Para responder, o bot manda a mensagem, o histórico recente e, quando preciso, as notas salvas para um serviço de IA:
o Google Gemini, ou o OpenRouter, que repassa para a Anthropic. As mensagens também passam pela Meta, dona do WhatsApp. O que essas empresas guardam segue as políticas delas.

Para apagar os seus dados, escreva para [contact@fabiohcsouza.dev](mailto:contact@fabiohcsouza.dev) com o número do
WhatsApp. Respondo em até 15 dias e apago os dados desse número do banco de dados do bot.

## No seu navegador

Um cookie, `theme`, guarda por um ano a escolha de tema claro ou escuro. O navegador também guarda quais posts você
curtiu (local storage) e que a animação do logo já rodou nesta visita (session storage). Nada disso é enviado
para mim. Quando um formulário usa o Cloudflare Turnstile, a Cloudflare pode gravar um cookie para confirmar que a
visita não vem de um bot.

As ferramentas de alguns posts do blog rodam no seu navegador. O que você cola ou digita nelas, como uma mensagem SIP, um
SDP ou um endereço IP, é processado no seu dispositivo e não é enviado ao servidor nem guardado.

## Onde ficam os dados

| Quem | O quê | Para quê | País |
| --- | --- | --- | --- |
| Contabo | o servidor: o banco de dados, a minha caixa de e-mail e o site | hospedagem | Alemanha |
| Cloudflare | toda visita passa por ela, com o seu IP | entregar o site, barrar bots, contar visitas | Estados Unidos |
| Meta | as mensagens enviadas e recebidas pelos bots do WhatsApp | entregar as mensagens | Estados Unidos |
| OpenRouter, Anthropic, Google | a mensagem, o histórico recente e as notas salvas | escrever as respostas dos bots | Estados Unidos |

Ou seja, os dados saem do Brasil. Não são vendidos nem repassados para mais ninguém.

## Seus direitos

Você pode pedir, sem custo, para saber se tenho dados seus, receber uma cópia, corrigir, apagar, levar para outro
lugar, saber com quem foram compartilhados e retirar um consentimento que deu. Escreva para
[contact@fabiohcsouza.dev](mailto:contact@fabiohcsouza.dev) e eu respondo em até 15 dias. Você também pode
reclamar à ANPD, a autoridade brasileira de proteção de dados.

Atualizada em 31 de dezembro de 2026.
