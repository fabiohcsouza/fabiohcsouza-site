# Architecture of a Python desktop app

[Back to the backlog](../README.md)

Tags: architecture, python, desktop, threads, sqlite

## Reader and outcome

A developer building a desktop app with a background engine: after reading, they can split engine, state and UI, move events between threads safely and record decisions as ADRs.

## Angle: questions for Fabio

- Question: Which structure mistakes did you make before the current split?
- Question: Why a timer that drains a queue instead of callbacks into the UI?
- Question: What would you do differently for a bigger team?

## Outline

1. The problem: a long-lived engine on its own thread (SIP) with a UI thread and a worker for state.
1. Layers: engine module (the only one that imports the engine library), events queue, state and handlers, UI, per-feature packages, persistence (SQLite, OS keyring).
1. Moving data between threads: commands in with a thread-safe call, events out through a queue, a 100 ms timer that pumps it; why a never-ending background task is a bad fit for tests.
1. Persistence and secrets: SQLite used from one thread only, passwords in the keyring, exports with secrets masked.
1. Decisions as ADRs: format, an example from the Sonare docs.
1. Testing: unit tests of state, tests with a real engine marked and separate, what stays manual.
1. Packaging with Briefcase: what has been generated and what has not.

## Material to collect

- A diagram of the layers and threads (draw it, do not copy).
- Two ADR excerpts from the project that are safe to quote.
- The commands for the tests, run on your machine, with counts.

## References to check

- Sonare: https://github.com/fabiohcsouza/sonare, website https://fabiohcsouza.github.io/sonare/
- Python `threading`, `queue` and `asyncio` documentation: https://docs.python.org/3/
- BeeWare Briefcase: https://briefcase.readthedocs.io/

## Risks: what not to publish

- Anything in the architecture that belongs to an employer's product.
