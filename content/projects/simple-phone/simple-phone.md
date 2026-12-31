---
title: simple-phone
kind: open_source
category: voip
state: active
summary: SIP phone for the terminal and for Python tests.
tags: [python, sip, pjsip, rtp, asyncio]
featured: true
priority: 40
repo: https://github.com/fabiohcsouza/simple-phone
docs: https://fabiohcsouza.github.io/simple-phone/
pypi: https://pypi.org/project/simple-phone/
labs: [voip-quality, sip-message-parser]
cover: assets/code.png
cover_alt: A Python example with simple-phone, calling 1002, sending the DTMF digits 1234# and printing the SIP flow of the call and its MOS.
updated: 2026-12-28
---

simple-phone places and answers SIP calls from the terminal or from Python code. The goal is to test a PBX, a SIP trunk
or a route in a script or a CI job: the call has to be answered, have audio and exit non-zero when it does not.
[Sonare](/projects/sonare) uses simple-phone as its SIP engine.

## What it delivers

- Command-line interface to place and answer calls, send SIP OPTIONS and messages, and run diagnostics
- Python API in both asynchronous (asyncio) and synchronous modes
- A report for each call: SIP trace, RTP loss, jitter and RTT, received DTMF and an estimated MOS
- Hold, transfer, conference, BLF, recording and answering machine detection
- Wheels for Linux, Windows and macOS

## Architecture

Commands reach the engine as futures and events go back to the asyncio loop. cibuildwheel builds PJSIP statically, with
SWIG bindings, into each wheel. The tests place real calls on localhost and against an Asterisk in Docker.

## Challenges

PJSIP requires a single thread and crashes the process if a call's lifecycle is not respected, so only the engine thread
calls PJSUA2.

PJSUA2 does not expose BLF state: a PJSIP module of my own captures the SIP messages, and Python reads the NOTIFYs.
