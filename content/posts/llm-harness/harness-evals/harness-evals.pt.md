---
title: "Como testo o harness com respostas gravadas"
summary: "Reproduzo uma leitura que falhou e confiro o que o loop devolve ao modelo."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

Uma nota faltando é uma falha fácil de repetir. Dou ao loop uma chamada de ferramenta gravada e a resposta final do modelo. No meio das duas, confiro a mensagem que a ferramenta devolveu.

Salvo o teste ao lado de `harness.py` e rodo `python -m unittest test_harness.py`.

```python test_harness.py
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

import harness


class ToolLoopTest(TestCase):
    def test_missing_note_returns_a_tool_error(self):
        request = {"role": "assistant", "tool_calls": [{
            "function": {"name": "read_note", "arguments": {"name": "runbook.md"}}
        }]}
        final = {"role": "assistant", "content": "The source is missing."}
        with TemporaryDirectory() as directory:
            with patch.object(harness, "ROOT", Path(directory)), patch.object(
                harness, "chat", side_effect=[(request, 0, 0, 0), (final, 0, 0, 0)]
            ) as model:
                self.assertEqual(harness.run("Onde confiro a fila?"), final["content"])
                messages = model.call_args.args[1]
                self.assertEqual(messages[-1]["role"], "tool")
                self.assertIn("could not read runbook.md", messages[-1]["content"])
```

![Respostas gravadas deixam o teste conferir a mensagem real da ferramenta](assets/example.pt.png "Troco o modelo e mantenho o loop real em teste.")

## Separo duas verificações

Aqui posso exigir que o Python recuse um argumento inválido ou devolva o erro de leitura. Com o modelo rodando de verdade, também confiro se ele avisou que faltava a fonte e se cada citação existe. A resposta gravada reproduz um caminho no código. Para medir o comportamento do modelo, rodo os mesmos casos com ele.
