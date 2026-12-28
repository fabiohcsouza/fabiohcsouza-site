# LLMs in practice

Use one task across the first posts: answer a question about a small local Markdown folder and name the source. Start with Python and direct HTTP. Add one component per post and keep one failure or measurement in each example.

## First pass

| Post | Example and result to collect |
| --- | --- |
| A local LLM call by hand | Send messages over HTTP. Observe the answer, input and output tokens, and cold and warm request times. Drafted in `first-llm-call`. |
| A small harness from scratch | Define a read-only tool, validate arguments, send the result back, and stop the loop. Drafted in `harness-from-scratch`. |
| Reading a model card on Hugging Face | Find the model, task, checkpoint, reported evaluations, format and license. Compare accessible weights with the terms for reuse. |
| Model families and weights | Base and instruct checkpoints, embeddings, rerankers, decision models and multimodal models. Explain parameters, weights, tokenizer and quantization with one model family. |
| Comparing models fairly | Find official model cards and benchmark reports. Compare benchmark versions and settings, then measure the same local task for quality, first-token latency, throughput and memory. |
| Compaction | Keep the decisions, constraints and open items when a long session hits a token budget. Show one detail that a bad summary loses. Drafted in `context-compaction`. |
| Memory between sessions | Start with files or SQLite, record provenance and expiration, then retrieve a previous decision after restarting. Drafted in `harness-memory`. |
| Three kinds of cache | Compare a repeated tool result, reuse of a prompt prefix and inference KV cache. Measure the thing each cache actually saves. Drafted in `harness-cache`. |
| Model decisions with Jev | Compare a rule, a generative model with typed output and Jev on whether the run should look up information, answer or ask. Record errors and abstentions. Keep permission checks in code. |

## From the manual loop to libraries

| Post | Example and result to collect |
| --- | --- |
| Tools, rules and hooks | Run calls through an explicit tool registry and policy. Emit trace events without logging tool contents. Drafted in `harness-tools-hooks-rules`. |
| Skills and delegated agents | Load a named procedure and give a read-only worker a separate conversation. Return evidence to the main model. Drafted in `harness-skills-agents`. |
| Checkpoints and replay | Save the tool request and result together, resume the run and replay recorded replies in tests. Drafted in `harness-state-replay`. |
| Harness layers and run lifecycle | Extend the example with normalized streaming events, cancellation, total and per-tool budgets, transient retries, idempotent writes, durable state and trace-based evaluation. |
| Pydantic AI | Add typed tool arguments and output. Compare validation and failure handling with the manual harness. Drafted in `harness-pydantic-ai`. |
| txtai and RAG | Start with textual search, then compare embedding and hybrid retrieval. Track which chunks reach the model and whether its citations support the answer. |
| Agno | Rebuild a two-step evidence and citation workflow. Compare how execution and failures are represented. |
| Model-to-model communication | Pass evidence and typed results between a retriever, answerer and reviewer. Compare a fixed handoff, model routing and delegation. |
| Automations and replay | Run a scheduled job with an explicit retry and a record of what changed. Replay a saved run to compare prompts, providers and tools. |
| Providers and gateways | Compare direct APIs and gateways using one workload. Keep the existing provider integration and Bifrost outlines for this stage. |

## Advanced examples in draft

| Post | What the draft demonstrates |
| --- | --- |
| Streaming and cancellation | Measure the first visible text and total time. Close the local HTTP reader and leave final usage unknown on cancellation. |
| Repeatable failures and evals | Replay a missing-note case and check the tool message in the real loop. |
| A tool that writes | Preview and confirm creation of one Markdown file. Repeating the same proposal leaves the file in place. |
| Tools through MCP | Discover and call the same note reader over stdio, recognizing errors and distinguishing tools, resources and prompts. |
| Untrusted content and data boundaries | Treat the note as data and check that a tool outside the allowlist is refused. |

## Follow-up cases for a larger harness

- Observability: connect model requests, tool calls and approval events to one run ID. Track latency and token cost while leaving document contents out of traces.
- Context sources: compare embedded search, grep and a manifest of files. Measure which evidence actually reaches the model.
- MCP integrations: compare local stdio and authenticated Streamable HTTP using a read-only fixture. Test unavailable servers, timeouts and tool-list changes.
- Durable execution: record operation IDs, partial progress and recovery when a write fails between approval and a checkpoint. Add scheduler and queue examples for background jobs.
- Model and tool compatibility: test the same schema with a local and remote model, then try schema validation, bounded retries and fallback when a capability is unavailable.

## Training, modalities and interfaces

- MicroGPT: reproduce a small name generator. Explain tokens, model weights, training and sampling in Python with a held-out example.
- Fine-tuning: compare a small adaptation such as LoRA to the original checkpoint on the same cases. Use a behavior or format task and compare with what retrieval would solve.
- Multimodal input: compare an image with extracted text, then use a separate post for audio, transcription and conversational latency.
- From chatbots to assistants: trace scripted conversations, generative chat, retrieval, tool calls, persistent assistants and background jobs through one task.
- Search and documentation assistants: compare finding a page, asking a question grounded in documents and performing a task that updates documentation.
- Browser and computer-use agents: compare browser search, browser automation and UI interaction by what each interface can see and do, how it pauses for confirmation and how its work is inspected. Use products such as Dot or Grok only as examples when they illustrate a category. Cover agentic browsers, research assistants, computer use and assistant modes or extensions as distinct ideas.
- Save project-specific write-ups on soego, terminal interfaces, Tuitela and Ardor for a later batch.

## SIP ideas to keep open

Keep **SIP Studio** focused on saved tests, expected responses and repeatable runs in a lab. **Trace Lab** can connect the RAG and SIP tracks with a diagnostic report that cites both frames and RFC sections. The **Voice AI SDK** belongs with the audio and multimodal examples. Keep the Sonare architecture outline separate from the existing call diagnostics guide.
