---
title: "Como chamo a mesma ferramenta pelo MCP"
summary: "Exponho o leitor de notas em um servidor MCP local e testo a chamada pelo cliente."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

O [harness na mão](./harness-from-scratch) chama uma função Python no mesmo processo. Mantenho essa função e exponho a leitura em outro processo pelo MCP, usando entrada e saída padrão. Primeiro testo a descoberta e a chamada sem pedir ao modelo para escolher a ferramenta.

Salvo servidor e cliente ao lado de `harness.py`. Na mesma pasta, rodo `uv run --with 'mcp>=1,<2' python mcp_client.py`.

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

![O cliente descobre e chama o leitor de notas num servidor MCP local](assets/example.pt.png "O servidor continua conferindo o arquivo permitido.")

Na primeira execução, `read_runbook` apareceu na lista e a chamada exibiu `ok` com a nota. Renomeei o arquivo e rodei de novo. A ferramenta continuou na lista, e a chamada retornou `tool_error` com o erro de leitura. O transporte leva a chamada e o resultado. Continuo escolhendo quais servidores e ferramentas o harness apresenta ao modelo.

## Tools, resources e prompts

Uma tool executa uma operação. Aqui, o cliente chama `read_runbook`. Um resource expõe dados que a aplicação pode buscar por URI, como uma nota que ela decide colocar no contexto. Um prompt é um modelo reutilizável que o cliente pode oferecer ao usuário. O mesmo servidor pode oferecer os três.

Uso stdio porque o cliente sobe o servidor na mesma máquina. Para um servidor compartilhado, eu avaliaria Streamable HTTP, autenticação no transporte e limites de tempo. A descoberta mostra o que foi anunciado. Continuo decidindo no harness o que habilitar.

## Referências

- [SDK Python do MCP](https://github.com/modelcontextprotocol/python-sdk)
- [Arquitetura do MCP](https://modelcontextprotocol.io/docs/learn/architecture)
