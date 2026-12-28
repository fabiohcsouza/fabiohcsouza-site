---
title: "Como mostro e confirmo uma escrita do harness"
summary: "Mostro o diff, peço confirmação e evito escrever a mesma nota duas vezes."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

Deixo o modelo sugerir uma nota e passo o texto por uma etapa separada de escrita. O exemplo cria `notes/queue-summary.md`, mostra o diff a partir de um arquivo vazio e espera uma confirmação. O nome é fixo e um arquivo que já existe fica como está.

Salvo como `write_note.py` e rodo `python write_note.py`. A função também pode receber texto de uma chamada de ferramenta depois de o harness validar os argumentos.

```python write_note.py
from difflib import unified_diff
from pathlib import Path

ROOT = Path("notes").resolve()


def create_summary(text):
    path = ROOT / "queue-summary.md"
    lines = text.splitlines(keepends=True)
    print("".join(unified_diff([], lines, "/dev/null", path.name)))
    if input("Digite sim para criar a nota: ") != "sim":
        return "Cancelled"
    ROOT.mkdir(exist_ok=True)
    try:
        with path.open("x", encoding="utf-8") as file:
            file.write(text)
    except FileExistsError:
        if path.is_symlink():
            return "Refused: target is a symbolic link"
        return "Already saved" if path.read_text(encoding="utf-8") == text else "File exists"
    return "Saved"


if __name__ == "__main__":
    print(create_summary("Confira a fila no painel do worker.\n"))
```

![A proposta aparece como diff antes de a escrita ser aprovada](assets/example.pt.png "Repetir a execução com o mesmo texto não cria outro arquivo.")

## Testo a repetição

Rodo uma vez recusando, outra aprovando e outra com o mesmo texto. Depois tento outra proposta com o arquivo já presente. Essa última execução para, e eu decido à parte se quero editar o arquivo. O exemplo cobre a criação repetida de uma nota local. Uma escrita remota ou um fluxo com várias etapas precisa de um identificador persistente para a operação e regras próprias de repetição.
