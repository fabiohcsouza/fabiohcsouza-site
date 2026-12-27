# My network troubleshooting toolbox

[Back to the backlog](../README.md)

Tags: troubleshooting, tcpdump, wireshark, mtr, dns

## Reader and outcome

Someone chasing a network problem: after reading, they have a layered method and the command for each step.

## Angle: questions for Fabio

- Question: Which tool solved the problem you were sure was something else?
- Question: In which order do you go through the layers, and when do you skip steps?
- Question: Which tools do you install on every server?

## Outline

1. Method: confirm the symptom, find the layer, change one thing at a time, keep the capture.
1. Link and address: `ip a`, `ip r`, `ip neigh`, `arping`.
1. Reachability and path: `ping`, `mtr`, `traceroute -I`/`-T`, and what filtered ICMP looks like.
1. Name resolution: `dig`, `dig +trace`, `resolvectl`; SRV records for SIP.
1. Ports and TLS: `ss`, `nc`, `curl -v`, `openssl s_client`.
1. Packets: `tcpdump` filters, writing a pcap, reading it in Wireshark or `tshark`.
1. Throughput and loss: `iperf3`, `tc netem` to reproduce.

## Material to collect

- A single problem walked through with the tools, reproduced in a lab with documentation addresses.
- The exact commands and the relevant output lines.

## References to check

- `tcpdump(8)`, `ss(8)`, `ip(8)` at https://man7.org/linux/man-pages/
- Wireshark: https://www.wireshark.org/docs/

## Risks: what not to publish

- Captures with real payloads.
