---
title: dotfiles
summary: Meu Arch Linux com Hyprland, em pacotes do GNU Stow.
cover_alt: "O desktop no tema tokyo-night: a barra do Noctalia sobre o papel de parede, os ícones nas cores do tema e o fastfetch no Alacritty."
gallery:
  - image: assets/control-center.jpg
    alt: "A central de controle na Home: o logo do Arch, o player, o relógio e os interruptores."
  - image: assets/launcher.jpg
    alt: "O painel de menus em Apps: uma aba para cada menu, a lista e o aplicativo sob o cursor com ícone e comando."
  - image: assets/theme.jpg
    alt: "O seletor de temas: os temas com as cores em círculos e um terminal pintado com o tema sob o cursor."
  - image: assets/system.jpg
    alt: "A aba System da central de controle: gráficos de CPU, memória, GPU e rede."
  - image: assets/keys.jpg
    alt: "A aba Keys: cada atalho, com as teclas como caps e acesas num teclado desenhado."
  - image: assets/wallpapers.jpg
    alt: "A aba Wallpapers: a imagem sob o cursor e as cores encontradas nela."
---

A configuração da minha máquina: Arch Linux com Hyprland, zsh, Helix, Neovim, Zellij e Alacritty. O objetivo é
montar uma máquina nova com um comando.

## O que entrega

- `install.sh` instala os pacotes, cria os links, aplica o tema e sobe os serviços
- `dots` para o dia a dia: puxar, aplicar, ver o status e abrir a documentação
- `theme <nome>` recolore terminal, shell, editores e desktop a partir de 24 paletas
- O lado do Windows e a configuração dos meus agentes de IA

## Documentação

11 guias em `docs/`, com telas: desktop, shell, terminal, editores, temas, scripts, IA, WSL, infra, Noctalia e
Cloudflare. No desktop, o painel de menus pesquisa essas páginas (`Super+F1`).

O guia de infra cobre esta máquina, a VPS, a Cloudflare e o vault. O da Cloudflare cobre os domínios, o túnel, o
Worker, o R2 e como um projeto vai para o ar.

## Releases

A última release é a v0.0.6, no GitHub, com notas do que mudou e de como atualizar. O código está sob a licença MIT.

## Arquitetura

Cada pasta da raiz é um pacote do GNU Stow ligado no `$HOME`, sem framework em volta. No WSL os mesmos pacotes entram
sem o desktop.

## Desafios

O Stow liga arquivo por arquivo, para o que os programas gravam em tempo de execução não cair no repositório. Cada
etapa do `install.sh` pode rodar de novo e também sozinha.
