# Docker and self-hosting: how I run my services

[Back to the backlog](../README.md)

Tags: docker, compose, self-hosting, homelab

## Reader and outcome

Someone running a home server: after reading, they can structure independent Compose stacks, share networks, order startup and validate config in CI.

## Angle: questions for Fabio

- Question: Why independent stacks instead of one big Compose file?
- Question: Which stack gave you the most trouble, and what did you change after?
- Question: What happens after a power cut or a host reinstall: how long to rebuild?

## Outline

1. The layout: one folder per stack with its own `.env.example`, started with `docker compose` from that folder.
1. Shared state: one PostgreSQL for several stacks with an idempotent bootstrap; external Docker networks created once.
1. Startup order and health checks; the troubleshooting section.
1. Limits for a small host: CPU and memory limits, log rotation.
1. CI: `docker compose config` against each `.env.example`, markdown lint. What CI does not prove (nothing runs).
1. The catalog without detail you should not publish: reverse proxy, DNS filtering, private VPN control plane, telemetry, local models, a gateway for LLMs, dashboards.
1. Rebuild from scratch: the documented procedure.

## Material to collect

- The structure of the `self-hosted` repo (tree) with real compose excerpts that contain no addresses or secrets.
- A rebuild test: from a clean VM to a healthy stack, timed on your machine.
- Which services you actually run now (the repo's last commit is 2026-03).

## References to check

- Compose: https://docs.docker.com/compose/
- Repository: https://github.com/fabiohcsouza/self-hosted

## Risks: what not to publish

- Private LAN addresses in the example env files, real domains, tokens in compose files, VPN node names.
