---
title: sipx
kind: open_source
category: voip
state: experimental
summary: SIP library and command line for Python, with no dependencies.
tags: [python, sip, sdp, rtp, asyncio, cli]
featured: true
priority: 80
repo: https://github.com/fabiohcsouza/sipx
pypi: https://pypi.org/project/sipx/
labs: [sip-message-parser, sip-uri-parser]
cover: assets/code.png
cover_alt: A Python example with sipx, calling 700 as extension 1001, sending the DTMF digits 42# and printing the status and the setup time of the call.
updated: 2026-12-26
---

sipx is a SIP library for Python with a command line on top. The goal is to send SIP from a script in a few lines and
to write SIP tests as Python code. It has no runtime dependencies.

## What it delivers

- `AsyncUserAgent`, client and server on the same socket: registration, calls, transfer, messages, presence and BLF
- RTP with G.711, RTCP and DTMF, and a report of each call
- Digest authentication, over UDP, TCP and TLS
- On the command line, `sipx call` with the ladder of the call, `sipx answer`, and `sipx send`, which sends a SIP message from a file exactly as written
- SIP tests in Python with `sipx run`, and `sipx bench`, a terminal editor to write and run them

## Architecture

The protocol core does no I/O: messages, SDP, transactions, dialogs, authentication and RTP. Around it are the UDP, TCP
and TLS transports and the asyncio agent. The core is tested without a network, and a lab with Asterisk and SIPp in
Docker runs the examples.

## Challenges

Following RFC 3261 and its extensions where a real network needs it: UDP retransmission with T1/T2 backoff, the
automatic ACK of a non-2xx response, rport and PRACK. G.711 is written in Python because `audioop` left the standard
library in 3.13. Version 5 is a rewrite, and its API is not the one of version 4.
