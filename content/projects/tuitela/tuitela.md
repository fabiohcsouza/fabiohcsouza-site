---
title: tuitela
kind: open_source
category: libraries
state: experimental
summary: Terminal UI library in pure Python.
tags: [python, tui, terminal, elm-architecture]
featured: true
priority: 70
cover: assets/gallery-form.png
cover_alt: The tuitela component gallery on its Form page, with a name field, a notes area, a switch, a select and a checkbox, in the tokyo-night theme.
gallery:
  - image: assets/monitor.png
    alt: The monitor example, with gauges for CPU, cores, memory, network, disks and system, and a filtered process table with simulated data.
  - image: assets/editor.png
    alt: The modal editor example open on counter.py with syntax highlighting and a :%s substitution typed in command mode.
  - image: assets/pipeline.png
    alt: The pipeline example, a node editor with Number, Add, Negate, Multiply and Result boxes wired into a dataflow.
  - image: assets/stress.png
    alt: The stress example running a 100,000-row table, a log at 5,000 lines per second, charts and a Markdown panel, with the frame meter at the top.
repo: https://github.com/fabiohcsouza/tuitela
docs: https://fabiohcsouza.github.io/tuitela/
pypi: https://pypi.org/project/tuitela/
updated: 2026-12-28
---

tuitela is a Python library for terminal interfaces. The goal is to write a terminal app separating model, state updates
and interface, on the standard library alone. The terminal UI of [icmpx](/projects/icmpx) is made with tuitela.

## What it delivers

- Layout, forms, lists, tables and trees
- Markdown, charts, canvas, images and diagrams
- A modal editor in the style of Vim and a node editor
- Dialogs, background jobs with progress and cancel, mouse and themes
- Automated tests without a terminal and an interactive component gallery

## Architecture

The state is immutable. A key, a click, a timer or a finished job becomes a message that produces the next model, which
is then drawn as a tree of widgets.

## Challenges

Updating the model without binding code: a widget takes its state straight from the model, and the library finds where
that state lives and writes the value back.

Drawing fast: only the cells that changed are written, and lists and tables draw only the visible rows.
