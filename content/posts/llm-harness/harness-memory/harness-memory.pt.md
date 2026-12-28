---
title: "O que guardo entre sessões do agente"
summary: "Guardo uma decisão com a fonte e recupero só o que serve na próxima sessão."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

Quando fecho o harness, quero que uma decisão sobreviva: onde confiro a fila. Guardo uma chave, a decisão e de onde ela veio. Na próxima execução, busco a chave se a pergunta for sobre a fila.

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

![Uma decisão com a fonte é gravada e lida em outra sessão](assets/example.pt.png "O SQLite guarda a decisão. A próxima execução escolhe o que passa ao modelo.")

## Testo uma correção

Rodo o trecho, abro outro processo Python e consulto a mesma chave. Depois mudo a nota e gravo a decisão nova com a fonte. A segunda consulta tem que mostrar a correção.

No exemplo, eu mesmo escrevo o registro. Antes de pedir que o modelo sugira o que guardar, quero revisar a sugestão, colocar a data e decidir quando ela perde a validade. Na consulta, recupero poucos registros relevantes e passo a fonte junto.

## Referências

- [sqlite3 na biblioteca padrão do Python](https://docs.python.org/3/library/sqlite3.html)
