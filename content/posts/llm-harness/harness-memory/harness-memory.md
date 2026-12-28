---
title: "What I keep between sessions"
summary: "Store a decision with its source and retrieve it after restarting the process."
created: 2026-12-22
order: 5
status: draft
category: ai
tags: [LLM, memory, SQLite]
part: 5
cover: assets/cover.png
cover_alt: "Technical illustration of the example used in the post."
---

When I close the harness, I want one decision to survive: where I check the queue. I store a key, the decision and where it came from. On startup I fetch that key when the question is about the queue.

```python
from contextlib import closing
import sqlite3

with closing(sqlite3.connect("memory.sqlite")) as db, db:
    db.execute("""CREATE TABLE IF NOT EXISTS memory (
        key TEXT PRIMARY KEY, decision TEXT NOT NULL, source TEXT NOT NULL
    )""")
    db.execute(
        """INSERT INTO memory VALUES (?, ?, ?)
           ON CONFLICT(key) DO UPDATE SET
             decision = excluded.decision, source = excluded.source""",
        ("queue.check", "Worker dashboard", "notes/runbook.md"),
    )

with closing(sqlite3.connect("memory.sqlite")) as db:
    print(db.execute(
        "SELECT decision, source FROM memory WHERE key = ?",
        ("queue.check",),
    ).fetchone())
```

![A decision with its source is saved and read in a later session](assets/example.png "SQLite stores the decision. The next run chooses what to pass to the model.")

## Check a correction

I run the snippet, open a new Python process and query the same key. Then I change the note and record the new decision with its source. The second result should reflect the correction.

In this example I write the record explicitly. Before letting a model suggest records, I would review what it tries to save, put a date on it and decide when it should expire. I retrieve a few relevant records and include their sources in the context.

## References

- [sqlite3 in the Python standard library](https://docs.python.org/3/library/sqlite3.html)
