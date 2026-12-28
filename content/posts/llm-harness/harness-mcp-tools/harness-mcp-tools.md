---
title: "Calling a note tool over MCP"
summary: "Expose the same read-only tool in a local MCP server and call it from a client."
created: 2026-12-22
order: 14
status: draft
category: ai
tags: [LLM, MCP, Python, tools]
part: 13
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

The [manual harness](./harness-from-scratch) calls a Python function in the same process. I keep that function and expose it in another process using MCP over standard input and output. First I test discovery and execution without asking the model to pick a tool.

Save the server and client beside `harness.py`. Run the client from that folder with `uv run --with 'mcp>=1,<2' python mcp_client.py`.

```python mcp_server.py
from mcp.server.fastmcp import FastMCP

from harness import read_note

server = FastMCP("Local notes")


@server.tool()
def read_runbook() -> str:
    """Read the one allowed Markdown note."""
    result = read_note({"function": {"name": "read_note", "arguments": {"name": "runbook.md"}}})
    if result.startswith("Error:"):
        raise RuntimeError(result)
    return result


if __name__ == "__main__":
    server.run(transport="stdio")
```

```python mcp_client.py
import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():
    params = StdioServerParameters(command=sys.executable, args=["mcp_server.py"])
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            print([tool.name for tool in (await session.list_tools()).tools])
            result = await session.call_tool("read_runbook", arguments={})
            print("tool_error" if result.isError else "ok", result.content)


if __name__ == "__main__":
    asyncio.run(main())
```

![The client discovers and calls the note tool on a local MCP server](assets/example.png "The server still checks the allowed filename.")

In the first run, the list contained `read_runbook` and the call printed `ok` with the note. I renamed the file and ran it again. Discovery still worked, and the call printed `tool_error` with the read error. The transport moves the request and the result. I still choose which servers and tools the harness exposes to the model.

## Tools, resources and prompts

A tool performs an operation. In this example, the client calls `read_runbook`. A resource exposes data the app can retrieve by URI, such as a note the app chooses to add to the model's context. A prompt is a reusable template the client can offer to the user. The same server can offer all three.

Here I use stdio because the client starts the server on the same machine. For a shared server, I would evaluate Streamable HTTP, transport authentication and timeouts. Discovery tells me what's advertised. My harness still decides what to enable.

## References

- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP architecture](https://modelcontextprotocol.io/docs/learn/architecture)
