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
updated: 2026-12-28
---

The configuration of my machine: Arch Linux with Hyprland, zsh, Helix, Neovim, Zellij and Alacritty. The goal is to set
up a new machine with one command.

## What it delivers

- A script that installs the packages, creates the links, applies the theme and starts the services
- One command for the day to day: pull updates, apply changes, check status and open the documentation
- Theme switching that recolors the terminal, shell, editors and desktop from over 20 palettes
- The Windows setup and the configuration of my AI agents
- Guides with screenshots, searchable from the desktop menu

## Architecture

Each folder at the root is a GNU Stow package linked into the home directory, with no framework around it. On WSL the
same packages go in without the desktop. Each step of the setup can run again, or alone.

## Challenges

Stow links file by file, so what programs write at runtime does not land in the repository.
