---
title: Checking a call in Sonare
summary: The test call, the SIP ladder and the RTP report, the tools for the server and the network, and how I take a call out of Sonare.
cover: assets/cover.png
cover_alt: Sonare call history with RTP quality metrics and the SIP ladder open.
created: 2026-12-22
updated: 2026-12-26
status: published
category: voice
tags: [SIP, RTP, MOS, Sonare]
project: sonare
part: 5
labs: [sip-uri-parser, sip-message-parser, sdp-inspector, sip-response-codes, sip-flow, voip-bandwidth, voip-quality]
---

I use Sonare to place a test call and see which signaling and media reached the softphone. Its history keeps the SIP ladder, logs and RTP report for the same call together.

## Installation

The [latest release](https://github.com/fabiohcsouza/sonare/releases/latest) has an `.msi` and a portable `.zip` for Windows, a `.dmg` for macOS on Apple silicon and an `.AppImage` for Linux. They are not signed, so Windows and macOS warn on the first run. The [installation guide](https://github.com/fabiohcsouza/sonare/blob/master/docs/installation.md) shows where to allow it.

With [uv](https://docs.astral.sh/uv/) I run it straight from PyPI:

```bash
uvx sonare                          # runs without installing
uv tool install sonare              # installs
```

On Linux, uv compiles one of the dependencies and needs a C compiler:

```bash
sudo apt install build-essential    # Debian
sudo pacman -S base-devel           # Arch
```

## What I check before dialing

In **Tools** I send OPTIONS to my lab endpoint to see whether it answers and how long it takes. In **Network** I resolve A, AAAA and SRV and open the TCP port. **Test TLS** shows the certificate, or why it was refused, and **Test NAT** asks a STUN server which address it sees for my machine.

A browser page cannot open a UDP or TCP socket, so those tests exist only in Sonare. The others are also here on the blog:

| In Sonare | In the browser |
| --- | --- |
| URI, SDP, Message | [URI](./sip-uri-parser), [SDP](./sdp-inspector), [message](./sip-message-parser) |
| Codes | [response codes](./sip-response-codes) |
| Dialing | [dial plan](./dialplan-tester) |
| Trace | [call flow](./sip-flow) |
| Bandwidth, Trunks, MOS | [bandwidth](./voip-bandwidth), [Erlang B](./erlang-b), [MOS](./voip-quality) |
| SIP timers, Digest, Subnet | [timers](./sip-timers), [digest](./digest-calculator), [subnets](./subnet-calculator) |

## What I check after dialing

I call between two lab accounts, speak in both directions, try one DTMF digit and hang up. I open **History** and read the SIP ladder and the RTP report. I record the codec, jitter, loss, round-trip time and MOS along with the Call-ID. The digit shows in the ladder, with how it was sent and how long it lasted.

The other tabs of the call answer the next questions:

- **Log** starts with what stands out: retransmissions, a private address in the SDP sent to a public peer, SIP rewritten by a router's SIP ALG, a refused password or slow ringing.
- **SDP** puts each offer beside its answer.
- **Compare** shows the ladders of two calls side by side and a table of what differs. I open one that worked and one that failed.

The report is the softphone's view. I use a capture when I need to compare what reached two different points or see precisely how a [DTMF event](./dtmf-analysis) crossed the network. I compare the Call-ID on the same SIP leg and the media endpoints in the SDP.

## Take the call out of Sonare

In the **…** menu of an ended call I export:

- A `.pcap` with the SIP messages, which opens in [Wireshark](./sip-capture) and in the [call flow](./sip-flow) tool. Sonare writes it from the messages it saw, without the credentials. It is not a capture of the network.
- A **SIPp scenario**, the starting point to [repeat the call](./sipp-scenarios) without the softphone.
- A `.zip` with the summary, ladder, messages, `.pcap`, report and log, to attach to a ticket. Numbers and addresses stay in it, and so do the digits typed in the call.

## Read a trace from somewhere else

When the call did not go through Sonare, I paste what I copied from sngrep, ngrep or the Asterisk log into **Tools → Trace**, or open the `.pcap`. It draws the ladder and says why the call failed. The file stays on my machine. SIP over TLS does not show, because it is encrypted.

![Sonare's Trace tool with a pasted trace, the warning that the call was refused with 503 and its SIP ladder](assets/tools.png "The first line gives the reason, 503 Service Unavailable, and the ladder shows it came after the 401 and the 100 Trying.")

## Repeat the same test

In **Scripts** I can run steps such as call, wait, send DTMF and check quality. I keep the destination and test steps fixed when I compare a change to the network or account.

![Sonare Scripts page showing measurement, monitoring and IVR examples](assets/scripts.png "I use a script when I want to run the same call and IVR test again.")

After a few runs, the home page shows whether the final SIP codes or the MOS changed.

![Sonare's home page showing call counts, final SIP codes and a MOS summary](assets/home.png "I use the home page to spot changes in call outcomes and quality before opening an individual call.")

## References

- [Sonare installation](https://github.com/fabiohcsouza/sonare/blob/master/docs/installation.md) and [user guide](https://github.com/fabiohcsouza/sonare/blob/master/docs/user-guide/README.md)
