---
title: fabiohcsouza.dev
summary: Este site e o blog, em FastAPI.
cover_alt: A home do portfólio no tema claro, com meu nome e cargo, um texto curto sobre meu trabalho e os primeiros cards de projeto ao lado dos posts mais recentes.
gallery:
  - image: assets/projects.png
    alt: O catálogo de Projetos filtrado por Bibliotecas e Ferramentas, com campo de busca, filtros de categoria e cards de projeto.
  - image: assets/lab.png
    alt: A calculadora de sub-redes, uma ferramenta dentro de um post do blog, depois de digitar 192.0.2.0/24, com rede, máscara, broadcast e faixa de hosts abaixo do campo.
  - image: assets/blog-post.png
    alt: A ferramenta de fluxo de chamada SIP em um post do blog, com o ladder de uma chamada respondida com 486 Busy Here e, abaixo, os dados e o texto do INVITE.
---

Este site e o blog. O objetivo é ter o portfólio e o blog no mesmo código, em português e inglês.

## O que entrega

- Portfólio com projetos e galeria de screenshots
- Blog com categorias, séries e ferramentas que rodam no navegador
- Formulário de contato e newsletter com confirmação por e-mail

## Arquitetura

FastAPI e Jinja2, com as páginas renderizadas no servidor. O conteúdo é Markdown com front matter validado pelo
Pydantic. Os dados ficam em SQLite, e um worker do Taskiq envia os e-mails de uma fila no Redis. CSS e JavaScript são
puros, sem etapa de build. Roda em Docker numa VPS, atrás de um Cloudflare Tunnel.

## Desafios

Dois sites e dois idiomas sem duplicar rota: o cabeçalho Host escolhe o site e o prefixo `/pt` escolhe o idioma.

Manter rota, sitemap, menu e teste em dia: uma página é declarada numa linha só.

Uma CSP estrita: não há script nem estilo inline.
