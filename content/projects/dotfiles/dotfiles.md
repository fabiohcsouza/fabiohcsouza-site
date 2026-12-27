---
title: dotfiles
kind: open_source
category: libraries
summary: My Arch Linux with Hyprland, as GNU Stow packages.
tags: [shell, linux, hyprland, stow, lua]
cover: assets/desktop.jpg
cover_alt: "The desktop in tokyo-night: Noctalia's bar on the wallpaper, its icons in the theme's colors, fastfetch in Alacritty."
gallery:
  - image: assets/control-center.jpg
    alt: "The control center at Home: the Arch logo, the player, the clock, the switches."
  - image: assets/launcher.jpg
    alt: "The menus panel at Apps: a tab for each menu, the list, and the app under the cursor with its icon and command."
  - image: assets/theme.jpg
    alt: "The theme picker: the themes with their colors in circles, and a terminal painted with the one under the cursor."
  - image: assets/system.jpg
    alt: "The control center's System tab: CPU, memory, GPU and network graphs."
  - image: assets/keys.jpg
    alt: "The Keys tab: each key binding, its keys as caps and lit on a drawn keyboard."
  - image: assets/wallpapers.jpg
    alt: "The Wallpapers tab: the picture under the cursor and the colors found in it."
repo: https://github.com/fabiohcsouza/dotfiles
updated: 2026-12-27
---

The configuration of my machine: Arch Linux with Hyprland, zsh, Helix, Neovim, Zellij and Alacritty. The goal is to
set up a new machine with one command.

## What it delivers

- `install.sh` installs the packages, creates the links, applies the theme and starts the services
- `dots` for day-to-day use: pull, apply, see the status and open the documentation
- `theme <name>` recolors the terminal, shell, editors and desktop from 24 palettes
- The Windows side and the configuration of my AI agents

## Docs

11 guides in `docs/`, with screenshots: desktop, shell, terminal, editors, themes, scripts, AI, WSL, infra, Noctalia
and Cloudflare. On the desktop, the menus panel searches them (`Super+F1`).

The Infra guide covers this machine, the VPS, Cloudflare and the vault. The Cloudflare guide covers the domains, the
tunnel, the Worker, R2 and how a project goes live.

## Releases

The latest release is v0.0.6, on GitHub, with notes on what changed and how to upgrade. The code is under the MIT
license.

## Architecture

Each folder at the root is a GNU Stow package linked into `$HOME`, with no framework around it. On WSL the same
packages go in without the desktop.

## Challenges

Stow links file by file, so what programs write at runtime does not land in the repository. Each step of
`install.sh` can run again and on its own.
