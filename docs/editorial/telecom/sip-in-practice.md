# SIP in practice

[Back to the backlog](../README.md)

Tags: sip, voip, protocol

## Reader and outcome

A developer or sysadmin who has used a PBX: after reading, they can read a raw INVITE, name each header's job, and follow a registration and a call as dialogs and transactions.

## Angle: questions for Fabio

- Question: What did SIP get wrong in your first month, and what finally made it click?
- Question: Which headers do you check first when a call fails, in which order?
- Question: What do people assume about SIP that you have seen break in production?

## Outline

1. Messages: request line, `Via` (branch, rport), `From`/`To` tags, `Call-ID`, `CSeq`, `Contact`, `Max-Forwards`, `Content-Type`/SDP.
1. Transaction versus dialog: INVITE transaction, ACK for 2xx as its own transaction and for non-2xx inside it, `CSeq` per dialog, tags that identify the dialog.
1. Registration: REGISTER, expiry, the digest challenge (401 or 407, `nonce`, `response`).
1. A basic call: 100, 180, 183 early media, 200, ACK, BYE; CANCEL while ringing.
1. Transports and retransmission: UDP timers T1 500 ms, T2 4 s, Timer B/F 64×T1, versus TCP and TLS.
1. How proxies and B2BUAs differ for what you see in a capture (link to the SBC article).
1. Tools: where `sip-message-parser` and `sip-flow` fit when reading a capture; what to look at in Wireshark.

## Material to collect

- A lab capture of a REGISTER and a call (INVITE to BYE) and its raw text, anonymised.
- A ladder from `sip-flow` for the same call.
- Optionally a `sipx` script that sends the same INVITE and prints `Response.history` (the sipx README documents it; run it to confirm).

## References to check

- RFC 3261 §7 (messages), §8, §12 (dialogs), §17 (transactions), §22
- RFC 3665 (basic call flow examples)
- RFC 3581 (rport)

## Ladder sketch

```ladder
UA Alice | Proxy | UA Bob
Alice -> Proxy: INVITE
Alice <- Proxy: 100 Trying
Proxy -> Bob: INVITE
Proxy <- Bob: 180 Ringing
Proxy <- Bob: 200 OK
Alice -> Bob: ACK
...: RTP (PCMA)
Alice -> Bob: BYE
Alice <- Bob: 200 OK
```

## Risks: what not to publish

- Authorization values and private `Via` addresses from real captures.
