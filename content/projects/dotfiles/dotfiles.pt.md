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

A configuração da minha máquina: Arch Linux com Hyprland, zsh, Helix, Neovim, Zellij e Alacritty. O objetivo é montar
uma máquina nova com um comando.

## O que entrega

- Um script que instala os pacotes, cria os links, aplica o tema e sobe os serviços
- Um comando para o dia a dia: puxar atualizações, aplicar mudanças, ver o status e abrir a documentação
- Troca de tema que recolore terminal, shell, editores e desktop com mais de 20 paletas
- Configuração do Windows e dos meus agentes de IA
- Guias com screenshots, pesquisáveis pelo menu do desktop

## Arquitetura

Cada pasta da raiz é um pacote do GNU Stow linkado na home, sem framework por cima. No WSL os mesmos pacotes entram sem
o desktop. Cada etapa da instalação pode rodar de novo, ou sozinha.

## Desafios

O Stow cria links arquivo por arquivo, para que o que os programas gravam durante o uso não acabe no repositório.
