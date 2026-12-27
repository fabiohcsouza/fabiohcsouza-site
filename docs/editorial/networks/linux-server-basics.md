# Linux and server administration: my first-hour checklist

[Back to the backlog](../README.md)

Tags: linux, sysadmin, ssh, systemd, hardening

## Reader and outcome

Someone with a fresh server: after reading, they have a repeatable list for access, updates, firewall, services and logs.

## Angle: questions for Fabio

- Question: What do you do on a new server in the first hour, in order, and why in that order?
- Question: Which mistake locked you out or exposed something?
- Question: What do you check first on a server that is slow or full?

## Outline

1. Access: a non-root user, SSH keys, `PasswordAuthentication no`, `PermitRootLogin no`, test the new login before closing the old session.
1. Updates and reboots: unattended security updates, `needrestart`, what you do not automate.
1. Firewall: a default-deny policy with nftables or ufw, listing real listeners first with `ss -tulpn`.
1. Services: systemd units, `systemctl status`, `journalctl -u`, resource limits, timers instead of cron where it helps.
1. Observability on the box: `df -h`, `df -i`, `free`, `top`/`htop`, `iostat`, log rotation.
1. Backups and recovery as a first-hour item (link to the Restic article).
1. What you leave for later and why.

## Material to collect

- Your real checklist, edited to documentation hostnames.
- Command outputs from a fresh VM that you ran for the post.
- Optional: your configs (`sshd_config` excerpt, nftables rules).

## References to check

- `sshd_config(5)`, `systemd.service(5)`, `journalctl(1)` at https://man7.org/linux/man-pages/
- Debian administrator resources: https://www.debian.org/doc/

## Risks: what not to publish

- Real hostnames, usernames, IPs, key fingerprints and anything from an employer's servers.
