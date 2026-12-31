---
title: Ardor
kind: open_source
category: libraries
state: experimental
summary: Python library for desktop apps with the shadcn look.
tags: [python, pywebview, javascript, desktop, shadcn]
featured: true
priority: 20
cover: assets/showcase.png
cover_alt: The Ardor component showcase in the dark theme, with the component list on the left and the Kanban page showing its import line, Preview and Code tabs and a three-column board.
gallery:
  - image: assets/admin.png
    alt: Aurora, the store admin example, in the light theme, with revenue, orders, average order and cancellation cards, an area chart of revenue by channel and a list of recent orders with sample names.
  - image: assets/projects.png
    alt: Pillar, the project manager example, in the dark theme, with a Kanban board of four columns, an assignee filter and a Tour button.
  - image: assets/datatable.png
    alt: A DataTable of 5,000 sample orders with a filter field, a column picker, checkboxes, sortable headers, status badges and pagination.
  - image: assets/charts.png
    alt: The charts example, with an area chart of visitors, a line chart of revenue and cost, a bar chart and horizontal bars of browser share.
  - image: assets/panel.png
    alt: The Panel example in the dark compact mode, with request, response, error and latency counters and a list of five servers on private addresses with their status.
repo: https://github.com/fabiohcsouza/ardor
docs: https://fabiohcsouza.github.io/ardor/
pypi: https://pypi.org/project/pyardor/
updated: 2026-12-29
---

Ardor is a Python library for desktop apps. The goal is to write the whole app in Python, describing state and
interface, with no JavaScript. On PyPI the package is called pyardor. [Sonare](/projects/sonare) uses Ardor.

## What it delivers

- Layout components, fields, overlays, a data table with virtual rows and charts in SVG
- Chat, block and Markdown editors, whiteboard, flow editor, Kanban, Gantt and calendars
- Several pages and windows over the same state, a native menu and themes with shadcn's names
- Hot reload that keeps the state, running in the browser and automated tests without a window

## Architecture

The state is immutable: each event changes a draft, which becomes immutable again. After each event the whole view runs,
Python compares the new tree with the previous one and only the patches go to the window, as JSON. The window is
pywebview's and the renderer is plain JavaScript, with no framework. Select, Combobox, menus and the command palette are
mine.

## Challenges

Diffing the whole view had to be fast enough to skip per-field reactivity: it measured 0.6 ms with about 300 nodes and 7
ms with about 3,000.
