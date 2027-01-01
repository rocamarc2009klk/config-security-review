---
name: secure-logging-review
description: Reviews what an application logs, so that incidents can be investigated without storing passwords, tokens or unnecessary personal data. Use when someone is adding logs or asks what they should record.
---

# Secure logging review

Good logs answer who did what, when and with what result, without becoming a second place to steal data from.

## Steps

1. Ask who uses the logs, where they are stored and who can read them.
2. Search the code for log calls, error handlers and tools that record whole requests.
3. Compare what is recorded with the two lists below.
4. Propose specific changes and a retention period.

## Record

- Login success and failure, recovery and two-step verification changes
- Denied access and changes of role or permission
- Exports, deletions and administrator actions
- Changes to security settings and keys, without their values
- Time in UTC, internal user ID, action, target, result, source and request ID

## Do not record

- Passwords, including failed ones
- Session cookies, tokens, API keys and recovery links
- Full card numbers, health data or private messages
- Whole request bodies by default

## Protect

- Encode line breaks so that user text cannot create false entries. Structured logs help.
- Send logs to another system that the application cannot edit or delete.
- Restrict access and set a period for deletion.
- Alert on a few meaningful events, such as a new administrator.

## Report

Give a table with file and line, current content, problem and replacement. Then list important events that are missing.

## Rules

- If secrets are already in logs, treat them as exposed. Replace them before cleaning up.
- Hiding part of a value may still identify a person. Record it only if it is useful.
- Retention can have legal requirements. Tell the user to confirm them.
