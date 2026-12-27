# Automated SIP tests with SIPp

[Back to the backlog](../README.md)

Tags: sipp, testing, sip, load-test

## Reader and outcome

Someone who needs repeatable SIP tests: after reading, they write a scenario, run it at a set rate against a PBX and read the pass/fail result and the statistics.

## Angle: questions for Fabio

- Question: What did you test with SIPp that a softphone could not (rate, retransmission, malformed messages)?
- Question: What happened when you took a PBX to its limit, and which metric showed it first?
- Question: How do you put it in CI or a scheduled check?

## Outline

1. What SIPp is for: UAC/UAS scenarios in XML, rate and concurrency control, response and timer assertions.
1. Anatomy of a scenario: `<send>`, `<recv response=...>`, `<pause>`, `optional`, `rrs`, variables, CSV injection for numbers (`-inf`).
1. Running: `-sn uac|uas`, `-sf`, `-s`, `-r` rate, `-l` limit, `-m` calls, `-trace_msg`, `-trace_err`, `-i`/`-p` addresses; read the exit status in the docs for your version.
1. Media: `-rtp_echo` and playing a pcap file in a scenario action.
1. Reading the output: call rate, response times, retransmissions, failed calls and why.
1. Scenarios worth having: registration, basic call, call with DTMF, OPTIONS check, 486 busy, call under load.
1. Compare with `simple-phone` (one real call with audio checks) and `sipx` (programmatic).

## Material to collect

- Two scenarios you actually ran in the lab (XML) with the command lines and the statistics screen.
- A load run against the lab PBX with a conservative rate; note the VM's size so the numbers mean something.
- The same scenario generated or shown in `sipp-scenarios`.

## References to check

- SIPp documentation: https://sipp.readthedocs.io/
- RFC 3261 §17 for the timers SIPp reproduces

## Ladder sketch

```ladder
UA SIPp | PBX
SIPp -> PBX: INVITE
SIPp <- PBX: 100 Trying
SIPp <- PBX: 180 Ringing
SIPp <- PBX: 200 OK
SIPp -> PBX: ACK
SIPp -> PBX: BYE
SIPp <- PBX: 200 OK
```

## Risks: what not to publish

- Load tests against any system you do not own: say it plainly.
