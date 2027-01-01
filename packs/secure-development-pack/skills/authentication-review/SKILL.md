---
name: authentication-review
description: Reviews how an application signs people in, including registration, passwords, two-step verification and account recovery. Use when someone is building a login or asks whether their authentication is secure.
---

# Authentication review

Review the whole path into an account. Recovery is often weaker than the login itself.

## Steps

1. Map every way in: password, social login, magic link, recovery, API key and support staff.
2. Read the code for each one and check it against the list below.
3. Ask whether an established library or provider could replace custom code.
4. Report the weakest path first.

## Checklist

- **Passwords:** stored with Argon2id, scrypt or bcrypt. Long passphrases are allowed, known leaked passwords are rejected, and there is no forced periodic change.
- **Guessing:** limits consider both the account and the source, without letting an attacker lock out someone else forever.
- **Messages:** login, registration and recovery do not reveal whether an account exists. Response times should not reveal it either.
- **Recovery:** links are random, single use, short-lived and stored as a hash. Using one closes other sessions.
- **Two-step verification:** codes expire, cannot be reused and have attempt limits. Turning it off requires signing in again.
- **Changes:** a new email or password requires recent authentication and sends a notice to the old address.
- **Social login:** `state`, `nonce` and the redirect address are checked. Accounts are not joined using an unverified email.
- **Sessions:** the session ID changes after login.

## Report

For each problem give the file and line, what could happen, the fix and a test that proves it.

## Rules

- Never ask for real credentials. Use test accounts.
- Do not recommend building a custom password hash or login protocol.
- Say which entry paths you could not see.
