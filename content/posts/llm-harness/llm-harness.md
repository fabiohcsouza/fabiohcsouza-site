---
title: Building an LLM harness
summary: From a local HTTP request to a Python loop with tools, context and memory.
created: 2026-12-22
order: 1
status: draft
category: ai
tags: [LLM, Python, agents]
cover: assets/cover.png
cover_alt: "A cable and circuit traces joining two dark terminal blocks."
---

I ask a model a question about a local Markdown note and check whether the answer names the file. I use the same note as I build up the harness.

## Run a request and a tool

[Make the first LLM call](./first-llm-call), [write the loop by hand](./harness-from-scratch) and [put tools, rules and hooks around execution](./harness-tools-hooks-rules).

## Manage context

[Compact the conversation](./context-compaction) when it grows, [recover a decision](./harness-memory) in another session and [measure what the cache saves](./harness-cache).

## Delegate and resume

[Give a worker a procedure and a task](./harness-skills-agents), then [save a checkpoint](./harness-state-replay) to pick up a run after stopping.

## Repeat with a library

[Build the same note tool with Pydantic AI](./harness-pydantic-ai) and compare what the library handles with the rules I still define in Python.

## Take the harness further

[Stream and cancel](./harness-streaming), [replay a failure](./harness-evals) and [confirm a tool write](./harness-write-tools). Then [call the note tool over MCP](./harness-mcp-tools) and [test what happens when the note contains instructions of its own](./harness-untrusted-context).
