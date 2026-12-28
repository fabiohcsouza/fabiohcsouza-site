---
title: "O que o cache do harness reaproveita"
summary: "Separo cache de ferramenta, prefixo do prompt e KV cache da inferência."
cover_alt: "Ilustração técnica do exemplo usado no post."
---

Começo chamando a leitura da nota duas vezes no mesmo processo. Guardo o texto pela combinação de nome do arquivo e data de modificação. Quando edito a nota, espero ler o conteúdo novo.

```python
from functools import lru_cache
from pathlib import Path

@lru_cache(maxsize=32)
def read_cached(path, modified_ns):
    return path.read_text(encoding="utf-8")

note = Path("notes/runbook.md").resolve()
for _ in range(2):
    text = read_cached(note, note.stat().st_mtime_ns)
    print(read_cached.cache_info())
```

![Três camadas guardam a leitura do arquivo, um prefixo do prompt e estados de atenção](assets/example.pt.png "Cada cache evita trabalho em um ponto da chamada.")

## Meço uma coisa de cada vez

- **Resultado da ferramenta.** Confiro acertos e falhas no processo Python e meço o tempo da leitura. O cache morre quando fecho o processo.
- **Prefixo do prompt.** Faço dois pedidos com o mesmo começo e troco a pergunta no final. Quando o provedor informa tokens em cache, anoto esse número e a latência total. As regras e o preço dependem do provedor e do modelo.
- **KV cache.** Durante a geração, o runtime pode guardar chaves e valores da atenção dos tokens anteriores para reutilizar no próximo token. Observo memória e velocidade de geração e comparo de novo quando mudo o tamanho do contexto.

Começo com uma nota local. Se depois eu passar a compartilhar resultados entre usuários ou projetos, a chave também precisa levar em conta quem pode ler o resultado.

## Referências

- [Cache de prompt no OpenRouter](https://openrouter.ai/docs/features/prompt-caching)
- [Explicação de KV cache no Hugging Face](https://huggingface.co/docs/transformers/main/en/cache_explanation)
