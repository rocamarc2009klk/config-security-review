---
name: linux-hardening
description: Reviews a Linux server or computer the user manages and prepares a safe plan to strengthen it, covering updates, accounts, SSH, firewall, services and backups. Use when someone sets up a VPS or asks how to secure a Linux machine.
---

# Linux hardening

Improve a machine step by step without locking the user out.

## Steps

1. Ask which distribution it runs, what it is for, how they connect and whether they have another way in, such as a provider console.
2. Collect facts with read-only commands. The user can run them and paste the result:

   ```
   cat /etc/os-release
   sudo ss -tulpn
   systemctl list-units --type=service --state=running
   getent group sudo wheel
   sudo awk -F: '$3 == 0 {print $1}' /etc/passwd
   sudo sshd -T
   findmnt -o TARGET,OPTIONS
   ```

   Tell them to hide public addresses and names they do not want to share.
3. Compare the results with what the machine needs to do.
4. Propose changes in the order below. For each one give the command, how to check it and how to undo it.

## Order

1. **Backup:** confirm that one exists and can be restored.
2. **Updates:** install pending ones and turn on automatic security updates.
3. **Accounts:** use a normal account with sudo, and remove access nobody needs.
4. **SSH:** set up a key and test it in a second session before turning off passwords and root login.
5. **Firewall:** allow the SSH port in use before turning the firewall on, then only the services needed.
6. **Services:** turn off what is not used, and bind databases to the local address.
7. **Monitoring:** keep logs and alert on logins and low disk space.

## Rules

- Never turn off SSH passwords or turn on a firewall until the user confirms that a second session works. Keep the first session open.
- Run `sudo sshd -t` before reloading SSH.
- Docker can publish ports in spite of UFW rules. Check this whenever Docker is installed.
- Changing the SSH port reduces noise but is not a real protection.
- Ask before changing anything, and change one thing at a time.
- Adapt commands to the distribution. Do not assume Ubuntu.
