# Editorial backlog

Outlines for blog posts I have not written yet, one file per article, grouped by folder (`telecom/`, `networks/`,
`development/`). An outline is not a draft: it holds the reader and the outcome, questions only I can answer, an
outline of the sections, the material to collect in a lab and the references to check. Nothing in it is an answer
or a result. When the material exists, its post goes into `content/posts/<slug>/`, or `content/posts/<series>/<slug>/`
for a series part.

Ladder diagrams use the `ladder` fence described in [content.md](../content.md). The outlines sketch them; the final
ones come from a real capture.

Rules for every outline:

- RFC pages are `https://www.rfc-editor.org/rfc/rfcNNNN`; confirm section numbers against the text before citing them.
- No real IPs, hostnames, AS numbers, extensions or phone numbers from a production, employer or customer system: only
  the lab and the documentation ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`, `2001:db8::/32`, ASNs
  `64496`-`64511`).

## Categories

The keys are listed in [content.md](../content.md) (`category:`). Labels: `voice` Voice & SIP, `networks` Networks, `automation` Automation, `observability` Observability, `security` Security, `web` Web & Systems, `ai` Artificial Intelligence, `til` TIL.

## Series

A series is a post of its own: its index is `content/posts/<series>/<series>.md`, and each part lives in `content/posts/<series>/<slug>/` with its position in `part:` (see [content.md](../content.md)). The index post is short: what the series covers, in what order to read it, and the list of parts. A series slug cannot be the slug of an article, because the index post takes it.

| Series (slug) | Title EN / PT | Parts in order |
| --- | --- | --- |
| `issabel-lab` | Issabel lab / Laboratório Issabel | 1. [`issabel-lab-vm`](telecom/issabel-lab-vm.md)<br>2. [`issabel-extensions-trunks`](telecom/issabel-extensions-trunks.md)<br>3. [`issabel-routes`](telecom/issabel-routes.md)<br>4. [`issabel-ivr-queues-transfers`](telecom/issabel-ivr-queues-transfers.md) |
| `sip-from-the-wire` | SIP from the wire / SIP direto do pacote | 1. [`sip-in-practice`](telecom/sip-in-practice.md)<br>2. [`sip-sdp-rtp`](telecom/sip-sdp-rtp.md)<br>3. [`sip-options`](telecom/sip-options.md)<br>4. [`dtmf-rfc4733`](telecom/dtmf-rfc4733.md)<br>5. [`jitter-loss-mos`](telecom/jitter-loss-mos.md) |
| `carrier-interconnect` | Carrier interconnect / Interconexão com operadoras | 1. [`sip-interconnects`](telecom/sip-interconnects.md)<br>2. [`sbc`](telecom/sbc.md) |
| `voip-test-tools` | Testing VoIP from code / Testando VoIP com código | 1. [`sipp-automated-tests`](telecom/sipp-automated-tests.md)<br>2. [`simple-phone`](telecom/simple-phone.md)<br>3. [`sipx-protocols`](telecom/sipx-protocols.md) |
| `sonare-softphone` | Building Sonare / Construindo o Sonare | 1. [`pjsip-pjsua2-softphones`](telecom/pjsip-pjsua2-softphones.md)<br>2. [`ardor-python-interfaces`](development/ardor-python-interfaces.md)<br>3. [`desktop-app-architecture`](development/desktop-app-architecture.md)<br>4. [`building-sonare`](telecom/building-sonare.md) |
| `routing-in-practice` | Routing in practice / Roteamento na prática | 1. [`vlans-routing`](networks/vlans-routing.md)<br>2. [`bgp-in-practice`](networks/bgp-in-practice.md) |
| `network-troubleshooting` | Network diagnostics / Diagnóstico de rede | 1. [`network-troubleshooting-tools`](networks/network-troubleshooting-tools.md)<br>2. [`icmpx-diagnostics`](networks/icmpx-diagnostics.md) |
| `homelab-ops` | Running my own servers / Operando meus servidores | 1. [`linux-server-basics`](networks/linux-server-basics.md)<br>2. [`debian-for-servers`](networks/debian-for-servers.md)<br>3. [`docker-self-hosting`](networks/docker-self-hosting.md)<br>4. [`cloudflare-tunnel`](networks/cloudflare-tunnel.md)<br>5. [`restic-r2-backups`](networks/restic-r2-backups.md) |
| `python-libraries-and-clis` | Python libraries and CLIs / Bibliotecas e CLIs em Python | 1. [`python-libraries-publishing`](development/python-libraries-publishing.md)<br>2. [`cli-tools-python`](development/cli-tools-python.md)<br>3. [`tuitela`](development/tuitela.md) |
| `ai-agents` | AI agents / Agentes de IA | 1. [`developing-ai-agents`](development/developing-ai-agents.md)<br>2. [`agent-harnesses`](development/agent-harnesses.md)<br>3. [`integrating-llm-providers`](development/integrating-llm-providers.md)<br>4. [`bifrost`](development/bifrost.md) |

Standalone articles: [`zabbix-grafana`](networks/zabbix-grafana.md), [`fastapi-ssr`](development/fastapi-ssr.md), [`tests-formal-verification`](development/tests-formal-verification.md).

## LLM posts in development

[LLMs in practice](development/llm-harness-series.md) tracks the hand-written harness series, model selection, memory, compaction, caching, libraries and tool-using interfaces.

## Suggested order for the first nine

The order follows what an article depends on. The first five are the parts of `sip-from-the-wire`, in reading order.

1. [`sip-in-practice`](telecom/sip-in-practice.md): the base of the voice articles: message anatomy, dialog and transaction.
2. [`sip-sdp-rtp`](telecom/sip-sdp-rtp.md): reading SDP against RTP, which DTMF needs.
3. [`sip-options`](telecom/sip-options.md): short and concrete, so it follows the two long ones.
4. [`dtmf-rfc4733`](telecom/dtmf-rfc4733.md): reuses the SDP vocabulary from article 2 and the captures from the lab.
5. [`jitter-loss-mos`](telecom/jitter-loss-mos.md): closes `sip-from-the-wire` with the numbers behind MOS.
6. [`issabel-lab-vm`](telecom/issabel-lab-vm.md): starts the Issabel series and the lab that the captures come from.
7. [`sipp-automated-tests`](telecom/sipp-automated-tests.md): load and regression tests with SIPp; the Labs tool is `sipp-scenarios`.
8. [`simple-phone`](telecom/simple-phone.md): a published tool (PyPI) that reuses the captures and the lab from the earlier posts.
9. [`sip-interconnects`](telecom/sip-interconnects.md): needs the base articles (SDP, OPTIONS, DTMF); last because it asks the most of Fabio's own material.

After the nine, the order is by dependency and by what is already true in the projects:

- `issabel-extensions-trunks`, `issabel-routes` and `issabel-ivr-queues-transfers`, one at a time, to finish the series.
- `sbc` after `sip-interconnects`.
- `building-sonare` after `pjsip-pjsua2-softphones`, `ardor-python-interfaces` and `desktop-app-architecture`.
- `docker-self-hosting`, `cloudflare-tunnel`, `restic-r2-backups` and `zabbix-grafana` as one run, since they share the same server.
- `needs Fabio: scope` articles (`bifrost`, `tests-formal-verification`) wait for his answers.

## Index

Every article, one row. The last column is what only Fabio can supply.

| Article | Title EN / PT | Category | Series / part | Project | Labs tool | Missing from Fabio |
| --- | --- | --- | --- | --- | --- | --- |
| [`issabel-lab-vm`](telecom/issabel-lab-vm.md) | Building an Issabel lab in a VM / Montando um laboratório Issabel em uma VM | `voice` | `issabel-lab` / 1 | - | `subnet-calculator` | The lab itself, the versions he runs, screenshots |
| [`issabel-extensions-trunks`](telecom/issabel-extensions-trunks.md) | Configuring extensions and SIP trunks in Issabel / Configurando ramais e troncos SIP no Issabel | `voice` | `issabel-lab` / 2 | - | `sip-uri-parser`, `sip-response-codes` | The lab, his choice of channel driver, config snippets |
| [`issabel-routes`](telecom/issabel-routes.md) | Inbound and outbound routes in Issabel / Rotas de entrada e saída no Issabel | `voice` | `issabel-lab` / 3 | - | `sip-response-codes` | Route examples and traces from the lab, his number-normalisation rules |
| [`issabel-ivr-queues-transfers`](telecom/issabel-ivr-queues-transfers.md) | IVR, queues and transfers in Issabel / URA, filas e transferências no Issabel | `voice` | `issabel-lab` / 4 | - | `sip-flow`, `sdp-inspector` | Transfer and queue captures from the lab, his failure story |
| [`sip-in-practice`](telecom/sip-in-practice.md) | SIP in practice / SIP na prática | `voice` | `sip-from-the-wire` / 1 | `sipx` | `sip-uri-parser`, `sip-message-parser`, `sip-flow` | A lab capture and his own list of what breaks |
| [`sip-options`](telecom/sip-options.md) | Understanding SIP OPTIONS / Entendendo o SIP OPTIONS | `voice` | `sip-from-the-wire` / 3 | `simple-phone` | `sip-message-parser`, `sip-response-codes`, `sip-flow` | Captures and the `qualify` experiment from the lab, his monitoring stories |
| [`sip-sdp-rtp`](telecom/sip-sdp-rtp.md) | SIP, SDP and RTP: how a call sets up and carries audio / SIP, SDP e RTP: como a chamada se estabelece e carrega o áudio | `voice` | `sip-from-the-wire` / 2 | `sipx` | `sdp-inspector`, `codec-calculator` | A lab capture, his codec stories |
| [`dtmf-rfc4733`](telecom/dtmf-rfc4733.md) | DTMF and RFC 4733 / DTMF e a RFC 4733 | `voice` | `sip-from-the-wire` / 4 | `simple-phone` | `sdp-inspector`, `sip-message-parser` | Lab captures and the failing cases |
| [`jitter-loss-mos`](telecom/jitter-loss-mos.md) | Jitter, packet loss and MOS / Jitter, perda de pacotes e MOS | `voice` | `sip-from-the-wire` / 5 | `simple-phone` | `voip-quality`, `voip-bandwidth`, `codec-calculator` | The netem experiment and its captures |
| [`sip-interconnects`](telecom/sip-interconnects.md) | SIP interconnects with carriers / Interconexões SIP com operadoras | `voice` | `carrier-interconnect` / 1 | - | `voip-bandwidth`, `sip-response-codes`, `codec-calculator` | His checklist and lab interop tests, and the rules of the Brazilian market he deals with (ask him which apply) |
| [`sbc`](telecom/sbc.md) | SBC: what a session border controller does / SBC: o que um session border controller faz | `voice` | `carrier-interconnect` / 2 | - | `sip-message-parser`, `sdp-inspector` | A lab SBC and its captures, and which SBC he can talk about |
| [`sipp-automated-tests`](telecom/sipp-automated-tests.md) | Automated SIP tests with SIPp / Testes automatizados de SIP com SIPp | `voice` | `voip-test-tools` / 1 | - | `sipp-scenarios` | Working scenarios and lab measurements |
| [`pjsip-pjsua2-softphones`](telecom/pjsip-pjsua2-softphones.md) | Building softphones with PJSIP and PJSUA2 / Construindo softphones com PJSIP e PJSUA2 | `voice` | `sonare-softphone` / 1 | `simple-phone` | `sip-flow` | A tested minimal example and his war stories |
| [`building-sonare`](telecom/building-sonare.md) | Building Sonare, a softphone with call diagnostics / Construindo o Sonare, um softphone com diagnóstico de chamadas | `voice` | `sonare-softphone` / 4 | `sonare` | `sip-flow`, `sdp-inspector`, `voip-quality` | Real PBX and audio tests, screenshots, his design reasons |
| [`simple-phone`](telecom/simple-phone.md) | Using simple-phone to test calls / Usando o simple-phone para testar chamadas | `voice` | `voip-test-tools` / 2 | `simple-phone` | `sip-message-parser`, `sip-flow` | Real runs and reports, his use case |
| [`sipx-protocols`](telecom/sipx-protocols.md) | Implementing SIP protocols with sipx / Implementando protocolos SIP com o sipx | `voice` | `voip-test-tools` / 3 | `sipx` | `sip-message-parser`, `sdp-inspector` | A real-peer run, his reasons |
| [`bgp-in-practice`](networks/bgp-in-practice.md) | BGP in practice / BGP na prática | `networks` | `routing-in-practice` / 2 | - | `subnet-calculator`, `ip-converter` | The lab and whether he has operated BGP for real (the article should say which) |
| [`vlans-routing`](networks/vlans-routing.md) | VLANs and routing / VLANs e roteamento | `networks` | `routing-in-practice` / 1 | - | `subnet-calculator` | The lab hardware and configs |
| [`icmpx-diagnostics`](networks/icmpx-diagnostics.md) | Network diagnostics with icmpx / Diagnóstico de rede com o icmpx | `networks` | `network-troubleshooting` / 2 | `icmpx` | `ip-converter` | Fresh screenshots, his answer on future work |
| [`linux-server-basics`](networks/linux-server-basics.md) | Linux and server administration: my first-hour checklist / Linux e administração de servidores: o checklist da primeira hora | `web` | `homelab-ops` / 1 | - | - | His checklist and order of steps |
| [`debian-for-servers`](networks/debian-for-servers.md) | Debian as a server base / Debian como base de servidor | `web` | `homelab-ops` / 2 | - | - | His reasons and experience with Debian |
| [`docker-self-hosting`](networks/docker-self-hosting.md) | Docker and self-hosting: how I run my services / Docker e self-hosting: como eu rodo meus serviços | `web` | `homelab-ops` / 3 | `self-hosted` | - | What he runs today and the rebuild test |
| [`cloudflare-tunnel`](networks/cloudflare-tunnel.md) | Cloudflare Tunnel: publishing a service with no open ports / Cloudflare Tunnel: publicando um serviço sem portas abertas | `web` | `homelab-ops` / 4 | `fabiohcsouza` | - | Screens and a test tunnel |
| [`restic-r2-backups`](networks/restic-r2-backups.md) | Backups with Restic and Cloudflare R2 / Backups com Restic e Cloudflare R2 | `automation` | `homelab-ops` / 5 | `self-hosted` | - | A real restore test and his retention policy |
| [`zabbix-grafana`](networks/zabbix-grafana.md) | Monitoring with Zabbix and Grafana / Monitoramento com Zabbix e Grafana | `observability` | - | - | `sip-response-codes` | A lab dashboard and his experience level with each tool |
| [`network-troubleshooting-tools`](networks/network-troubleshooting-tools.md) | My network troubleshooting toolbox / Minha caixa de ferramentas para diagnóstico de rede | `networks` | `network-troubleshooting` / 1 | - | `ip-converter`, `subnet-calculator` | His method and the reproduced problem |
| [`ardor-python-interfaces`](development/ardor-python-interfaces.md) | Building Python interfaces with Ardor / Construindo interfaces em Python com o Ardor | `web` | `sonare-softphone` / 2 | `ardor` | - | A runnable example, benchmark re-runs, his comparison with other toolkits |
| [`desktop-app-architecture`](development/desktop-app-architecture.md) | Architecture of a Python desktop app / Arquitetura de um aplicativo desktop em Python | `web` | `sonare-softphone` / 3 | `sonare` | - | His reasons and what he would change |
| [`python-libraries-publishing`](development/python-libraries-publishing.md) | Developing and publishing Python libraries / Desenvolvendo e publicando bibliotecas Python | `automation` | `python-libraries-and-clis` / 1 | `sipx` | - | A real release walkthrough |
| [`tuitela`](development/tuitela.md) | Tuitela: terminal UIs in pure Python / Tuitela: interfaces de terminal em Python puro | `web` | `python-libraries-and-clis` / 3 | `tuitela` | - | Screens, a measured result and his comparison |
| [`fastapi-ssr`](development/fastapi-ssr.md) | FastAPI with server-side rendering / FastAPI com renderização no servidor | `web` | - | `fabiohcsouza` | - | His reasons and measurements |
| [`cli-tools-python`](development/cli-tools-python.md) | Writing CLI tools in Python / Escrevendo ferramentas de linha de comando em Python | `automation` | `python-libraries-and-clis` / 2 | `simple-phone` | - | Real runs and his design opinions |
| [`developing-ai-agents`](development/developing-ai-agents.md) | Developing AI agents / Desenvolvendo agentes de IA | `ai` | `ai-agents` / 1 | - | - | Which agent he built, transcripts and measurements |
| [`agent-harnesses`](development/agent-harnesses.md) | Agent harnesses / Harnesses de agentes | `ai` | `ai-agents` / 2 | - | - | Which harness, real transcripts and what he wrote himself |
| [`integrating-llm-providers`](development/integrating-llm-providers.md) | Integrating LLM providers / Integrando provedores de LLM | `ai` | `ai-agents` / 3 | `self-hosted` | - | His provider choices and a measured comparison |
| [`bifrost`](development/bifrost.md) | Bifrost (scope to be defined) / Bifrost (escopo a definir) | `ai` | `ai-agents` / 4 | - | - | needs Fabio: scope |
| [`tests-formal-verification`](development/tests-formal-verification.md) | Tests and formal verification (scope to be defined) / Testes e verificação formal (escopo a definir) | `automation` | - | - | - | needs Fabio: scope |

## Needs Fabio

Across the whole backlog:

- Scope of `bifrost` and `tests-formal-verification` (the outlines are questions).
- Which of the topics he has really done and in which setup (BGP, VLANs, SBC, interconnects, Zabbix, agent harnesses): the outlines assume nothing, and an article on a topic he has not run in a lab should wait until he has.
- A lab: the Issabel VM and the captures it produces feed most of the voice articles. Until it exists, those outlines list what to capture and cannot go further.
- The language to write each article in first.
- Confirmation that each project named as an example can be shown.
