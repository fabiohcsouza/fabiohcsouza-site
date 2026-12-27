# BGP in practice

[Back to the backlog](../README.md)

Tags: bgp, routing, frr, bird

## Reader and outcome

Someone who knows static routing: after reading, they can bring up an eBGP session in a lab, announce and filter a prefix, and read a session that will not establish.

## Angle: questions for Fabio

- Question: Where did you use BGP for real (without naming the network): transit, peering, a data center, a VoIP carrier edge?
- Question: What went wrong the first time a session or a filter did not behave?
- Question: Which tool do you use to lab it (FRR, BIRD, containers)?

## Outline

1. What BGP is for: policy between autonomous systems over TCP 179; eBGP versus iBGP, and why iBGP needs a full mesh or reflectors.
1. Session states (Idle, Connect, Active, OpenSent, OpenConfirm, Established) and what each tells you when stuck.
1. Attributes you actually read: AS_PATH, NEXT_HOP, LOCAL_PREF, MED, communities; the order of best-path selection in short.
1. A two-router lab with documentation ASNs (`64496`, `64497`) and prefixes from `192.0.2.0/24` and `2001:db8::/32`.
1. Policy: prefix lists in and out, max-prefix, never accept the default or your own prefix back, route origin validation (RFC 6811).
1. Diagnosis commands: FRR `show bgp summary`, `show bgp ipv4 unicast neighbors X advertised-routes`; BIRD `birdc show protocols`.
1. Failure modes: MTU or TCP blocked, wrong `remote-as`, next hop unreachable, filtered silently by policy.

## Material to collect

- A two or three router lab (FRR or BIRD) with configs and the summary output at each step.
- A broken session reproduced on purpose and the log or state that shows why.
- A diagram with the documentation prefixes.

## References to check

- RFC 4271 (BGP-4), RFC 4760 (multiprotocol), RFC 5398 (documentation ASNs), RFC 6996 (private ASNs), RFC 6811
- FRR: https://docs.frrouting.org/
- BIRD: https://bird.network.cz/

## Risks: what not to publish

- Any statement that sounds like operating a real internet edge unless he did.
