---
title: "Testing the harness with recorded replies"
summary: "Replay a failed read and check what the harness sends back."
created: 2026-12-22
order: 12
status: draft
category: ai
tags: [LLM, Python, evals, replay]
part: 11
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

A missing note is an easy failure to reproduce. I give the loop a recorded tool call and a recorded model reply. Then I inspect the tool message sent back between them.

I save this beside `harness.py` and run `python -m unittest test_harness.py`.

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

![Recorded model replies let the test check the real tool message](assets/example.png "I replace the model and keep the loop under test.")

## Separate two kinds of checks

Here I can assert that Python rejected an invalid argument or returned a read error. When using a live model, I also check whether the answer mentions the missing source and whether each citation exists. A fake reply is useful for reproducing the path through the code. It cannot measure how a model behaves on that path.
