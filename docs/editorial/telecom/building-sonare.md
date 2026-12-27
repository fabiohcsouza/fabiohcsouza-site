# Building Sonare, a softphone with call diagnostics

[Back to the backlog](../README.md)

Tags: sonare, softphone, python, diagnostics

## Reader and outcome

Someone who builds or tests telephony: after reading, they see how the softphone is split (engine, state, UI), why diagnostics are first-class, and what is verified and what is not.

## Angle: questions for Fabio

- Question: What problem made you start Sonare (what could not you see in other softphones)?
- Question: Which design decision would you undo?

## Outline

1. The goal: a desktop softphone for several accounts at once with a ladder, SDP and RTP report per call, OPTIONS tool and test scripts.
1. Architecture: simple-phone/PJSIP behind one engine module, an event queue, state and handlers in Ardor, SQLite for history, the OS keyring for secrets.
1. Threads: the SIP asyncio thread, the UI worker and the 100 ms timer that drains the engine queue (and why it is a timer).
1. The diagnostics view: ladder from the stored messages, PDD, RTP report (MOS, jitter, loss), exports with secrets masked.
1. Test scripts: step types, triggers, webhooks signed with HMAC.
1. Decisions recorded as ADRs: anchor account, no registration side effects, GPL licence.
1. What is verified and what is not (use the project's own feature matrix as the source).

## Material to collect

- Screenshots: main window, a call with the ladder, the RTP report, the OPTIONS tool.
- A real call between two lab accounts, with the ladder export (secrets masked, values replaced).

## References to check

- Sonare: https://github.com/fabiohcsouza/sonare, website https://fabiohcsouza.github.io/sonare/
- simple-phone: https://pypi.org/project/simple-phone/
- pyardor: https://pypi.org/project/pyardor/

## Risks: what not to publish

- Exports contain numbers, IPs and Call-IDs even with auth masked: replace them. No real accounts in screenshots.
