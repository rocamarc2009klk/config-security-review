---
name: secret-leak-response
description: Guides the response when a password, API key, token or .env file was published by mistake in Git, a chat, a log or a screenshot. Use when someone committed a secret, received a leaked key alert or wants to remove a secret from Git history.
---

# Secret leak response

The leaked secret stops being a danger when it is revoked, not when it is deleted. Keep that order.

## Steps

1. **Do not repeat the secret.** If the user pasted it in the chat, treat it as exposed too and never write it back.
2. **Identify it:** which service, what it can do, where it appeared, since when and who could see it.
3. **Replace it.** Create a new one with fewer permissions, update the systems that use it, then revoke the old one. If it is public or can spend money, revoke it immediately, even if something stops working.
4. **Look for misuse** in the service's activity log and billing from the moment it was exposed: new users, new keys, unknown addresses and unexpected costs.
5. **Clean up.** Remove it from the current files and load it from the environment or a secret manager.
6. **Decide on the Git history.** Rewriting it is optional once the secret is revoked. If the user wants it, read the next section.
7. **Prevent it:** add the file to `.gitignore`, turn on the host's secret scanning and push protection, and consider a pre-commit scanner such as gitleaks.

## Rewriting Git history

- Explain first that it changes commit identifiers, affects everyone with a copy and needs a force push.
- Make a full backup, and agree on a time with the team.
- Use `git filter-repo`, following its official documentation.
- Forks, clones and the host's cached pages can still hold the secret. Ask the host's support to clear caches if needed.
- Ask for explicit approval before the force push.

## Rules

- Never test whether a leaked key works by using it.
- Adding a file to `.gitignore` does not remove a file Git already tracks. That needs `git rm --cached <file>`.
- Making a repository private does not undo the exposure.
- If other people's data may have been accessed, use the `incident-response` skill if available.
