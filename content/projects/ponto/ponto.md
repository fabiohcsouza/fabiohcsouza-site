---
title: ponto
kind: open_source
category: ai
updated: 2026-09-11
summary: Unofficial command-line client for Secullum Ponto Web.
tags: [python, cli, typer, httpx, rich]
repo: https://github.com/fabiohcsouza/ponto
---

ponto is a command-line client for Secullum's Central do Funcionário, a Brazilian time-clock portal. The goal is to read
the timesheet, send adjustments and file justifications without opening the browser.

## What it delivers

- View the timesheet for a period
- Build and send an adjustment plan, with a preview mode to check before sending
- File a justification for a date
- List requests already sent

## Architecture

Python with Typer for the commands, Rich for the tables and httpx for the API.

## Challenges

It is an unofficial client: I read the API contract in the portal's public JavaScript. The tests run against a mock of
the API.
