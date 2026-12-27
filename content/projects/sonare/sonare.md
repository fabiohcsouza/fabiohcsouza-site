---
title: Sonare
kind: open_source
site: https://fabiohcsouza.github.io/sonare/
repo: https://github.com/fabiohcsouza/sonare
pypi: https://pypi.org/project/sonare/
category: voip
state: active
summary: Desktop SIP softphone in Python, with the SIP ladder and the RTP report of each call and the tools to find what went wrong.
tags: [python, sip, pjsip, rtp, sqlite]
featured: true
priority: 10
labs: [sip-flow, sip-message-parser, sdp-inspector, sip-uri-parser, sip-response-codes, dialplan-tester, voip-quality, voip-bandwidth, erlang-b, sip-timers, digest-calculator, subnet-calculator]
cover: assets/history.png
cover_alt: "Sonare's history page with an ended call open: codec, MOS, jitter, RTT and loss in a row, and the SIP ladder of the call, with the INVITE, the 200 OK and the RTP sent and received. The calls and the accounts are examples."
gallery:
  - image: assets/tools.png
    alt: "The tools page with Trace open: a pasted trace, the line The call was refused with 503 Service Unavailable, and the ladder of the call. The menu beside it lists the other tools and the calculators."
  - image: assets/home.png
    alt: The home page in the dark theme, with today's calls, the success rate and the average MOS of the last 7 days, a ring chart of final SIP codes, the call modes and five example accounts.
  - image: assets/scripts.png
    alt: The scripts page with four call scripts, Measure numbers, Monitor, Simulate IVR and Validate IVR, each with when it runs and its last run.
  - image: assets/accounts.png
    alt: The accounts page with the orange accent and five example accounts over UDP, each with a test button and a switch.
updated: 2026-12-26
---

Sonare is a desktop SIP softphone written in Python, for Windows, macOS and Linux. The goal is to place or receive a
call and read right there what happened in it.

## What it delivers

- Calls on several accounts at once: registered, by IP or local
- For each call, the SIP ladder, the log, the SDP of both sides and the RTP report, with loss, jitter and MOS
- What stands out in the log: retransmissions, a private address in the SDP, a router with SIP ALG, a refused password
- Two calls compared, and each call exported as `.pcap`, as a SIPp scenario or as a `.zip` with everything
- Test call scripts, with scheduling and a CSV summary

## Tools

They work without placing a call:

- Against the server: OPTIONS, DNS, TCP, the TLS certificate and NAT by STUN
- To read: URI, SDP, SIP message, response codes and what a typed number becomes with the account's dialing rules
- Trace: opens a `.pcap`, or a paste from sngrep, ngrep or the Asterisk log, draws the ladder and says why the call failed
- To calculate: bandwidth, trunks, MOS, SIP timers, digest and subnets

I also made most of them for the browser: they are the related tools of this page.

## Architecture

The interface uses [Ardor](/projects/ardor) and the SIP engine is [simple-phone](/projects/simple-phone), with PJSIP.
The engine runs on its own thread and hands events to a queue, which the interface drains every 100 ms. The history
lives in SQLite and passwords in the operating system's keyring.

## Challenges

Most came from how PJSIP behaves. The first account takes everything down if its REGISTER fails, so an anchor
account without registration owns the endpoint. PJSUA answers 401 and 407 by itself, so registration state comes
only from final events. And a late event must not reopen a call that already ended.
