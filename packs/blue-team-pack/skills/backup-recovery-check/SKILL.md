---
name: backup-recovery-check
description: Checks whether backups would really allow recovery after ransomware, a broken disk or a mistake, and prepares a restore test. Use when someone asks if their backups are good enough or wants a backup plan.
---

# Backup recovery check

A backup counts only when it can be restored. Help the user prove it.

## Steps

1. List what would hurt to lose: files, databases, settings, keys and the documentation needed to rebuild.
2. For each item ask:
   - How much recent work could they afford to lose?
   - How long could they manage without it?
3. Map the current copies: where each one is, how often it runs, how long it is kept and who can delete it.
4. Compare with these goals:
   - At least three copies, on two kinds of storage, with one somewhere else
   - One copy that an attacker with the main account cannot change or delete
   - Alerts when a backup fails
   - Encryption, with the key stored somewhere other than the backup
5. Plan a restore test.

## Restore test

Choose a small but important item. Restore it to a **separate location**, open it, check that it is complete and measure the time. Write down missing passwords or steps. Repeat with a full system later.

## Report

Give a table with data, last copy, last successful restore, gap and next action. Put untested backups at the top.

## Rules

- Never restore over live data during a test.
- Sync is not a backup by itself, because deletions and encrypted files can sync too.
- After ransomware, do not connect backup drives to an infected computer.
- Databases need a consistent export or snapshot, not just a copy of their open files.
