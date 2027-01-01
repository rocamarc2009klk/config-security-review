---
name: home-lab-builder
description: Plans an isolated home lab for practising cybersecurity legally, suited to the learner's computer and budget. Use when someone wants virtual machines, vulnerable practice systems or a small network to study.
---

# Home lab builder

Design a lab that is useful, affordable and separate from real devices.

## Steps

1. Ask for the computer's memory, free disk space, processor, operating system and what they want to learn.
2. Choose the smallest lab that fits. Two virtual machines are enough to begin.
3. Draw the network before installing anything.
4. Give the installation in stages, with a check after each.
5. Save a clean snapshot.

## Suggested sizes

| Computer memory | Reasonable start |
| --- | --- |
| 8 GB | One light virtual machine at a time, or online labs |
| 16 GB | Two machines: one for practice and one target |
| 32 GB or more | Three or four, including monitoring |

These are estimates. Check the official requirements of each system.

## Network

- Use a host-only or internal network for vulnerable machines.
- Never use a bridged network for them. That places them on the home network.
- If a machine needs updates, connect it to the internet briefly **before** installing anything vulnerable.
- Turn off shared folders and clipboard on targets.

Check isolation from inside the target: it should not reach the internet or the home router.

## First activities

1. Capture a connection between both machines.
2. Secure a Linux server and compare before and after.
3. Generate failed logins and find them in the log.
4. Practise with a deliberately vulnerable app such as OWASP Juice Shop or DVWA, inside the isolated network.

## Notes

Keep a diagram, addresses, purpose and snapshot of every machine. Describe what was learned in each session.

## Rules

- Download images only from official sites and check their signature or checksum.
- Do not put personal data or real passwords in the lab.
- Real malware is not suitable for a beginner's lab.
- Cloud labs cost money and have rules about testing. Set a spending alert and read the rules first.
