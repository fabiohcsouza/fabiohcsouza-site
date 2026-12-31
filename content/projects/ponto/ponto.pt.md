---
title: ponto
summary: Cliente de linha de comando não oficial do Secullum Ponto Web.
---

O ponto é um cliente de linha de comando para a Central do Funcionário da Secullum. O objetivo é ler o espelho de ponto,
enviar ajustes e lançar justificativas sem abrir o navegador.

## O que entrega

- Consultar o espelho de ponto de um período
- Montar e enviar o plano de ajustes, com simulação para conferir antes
- Lançar justificativa para uma data
- Listar as solicitações já enviadas

## Arquitetura

Python com Typer nos comandos, Rich nas tabelas e httpx para falar com a API.

## Desafios

É um cliente não oficial: o contrato da API eu li no JavaScript público do portal. Os testes rodam contra uma versão
simulada da API.
