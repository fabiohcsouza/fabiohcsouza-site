---
title: tuitela
summary: Biblioteca de interfaces de terminal em Python puro.
cover_alt: A galeria de componentes do tuitela na página Form, com campo de nome, área de notas, switch, select e checkbox, no tema tokyo-night.
gallery:
  - image: assets/monitor.png
    alt: O exemplo monitor, com medidores de CPU, núcleos, memória, rede, discos e sistema, e uma tabela de processos filtrada com dados simulados.
  - image: assets/editor.png
    alt: O exemplo do editor modal aberto no counter.py com realce de sintaxe e uma substituição :%s digitada no modo de comando.
  - image: assets/pipeline.png
    alt: O exemplo pipeline, um editor de nós com caixas Number, Add, Negate, Multiply e Result ligadas num fluxo de dados.
  - image: assets/stress.png
    alt: O exemplo stress rodando uma tabela de 100.000 linhas, um log a 5.000 linhas por segundo, gráficos e um painel de Markdown, com o medidor de frames no topo.
---

O tuitela é uma biblioteca Python para interfaces de terminal. O objetivo é escrever um app de terminal separando
modelo, atualização de estado e interface, só com a biblioteca padrão. A interface de terminal do
[icmpx](/projects/icmpx) é feita com o tuitela.

## O que entrega

- Layout, formulários, listas, tabelas e árvores
- Markdown, gráficos, canvas, imagens e diagramas
- Editor modal no estilo do Vim e node editor
- Diálogos, jobs em segundo plano com progresso e cancelamento, mouse e temas
- Testes automatizados sem terminal e uma galeria interativa de componentes

## Arquitetura

O estado é imutável. Uma tecla, um clique, um timer ou um job que terminou vira uma mensagem que gera o próximo modelo,
desenhado depois como uma árvore de widgets.

## Desafios

Atualizar o modelo sem código de binding: o widget recebe o estado direto do modelo, e a biblioteca descobre onde esse
estado está e grava o valor de volta.

Desenhar rápido: só as células que mudaram são escritas, e listas e tabelas desenham só as linhas visíveis.
