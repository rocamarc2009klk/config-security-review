# Secure Development Pack

Design, review and test application security. Part of the [cybersecurity packs for Claude](https://github.com/rocamarc2009klk/config-security-review).

## Install in Claude Code

```
/plugin marketplace add rocamarc2009klk/config-security-review
/plugin install secure-development-pack@rocamarc-security
```

## Skills

| Skill | What it does |
| --- | --- |
| [`authentication-review`](skills/authentication-review/SKILL.md) | Reviews how an application signs people in, including registration, passwords, two-step verification and account recovery |
| [`authorization-tests`](skills/authorization-tests/SKILL.md) | Designs tests that check whether users can reach data or actions that belong to someone else |
| [`api-security-review`](skills/api-security-review/SKILL.md) | Reviews a REST or GraphQL API for weak access control, excessive data, missing limits and unsafe defaults |
| [`file-upload-review`](skills/file-upload-review/SKILL.md) | Checks file upload features for dangerous types, unsafe names, oversized files and public access, and proposes a safer design |
| [`input-validation-design`](skills/input-validation-design/SKILL.md) | Designs validation rules for forms, APIs and imported files, and separates validation from output escaping |
| [`session-token-review`](skills/session-token-review/SKILL.md) | Reviews cookies, server sessions, JWTs and refresh tokens for unsafe storage, expiry or verification |
| [`cryptography-usage-review`](skills/cryptography-usage-review/SKILL.md) | Checks that an app uses encryption, hashing, signatures and random numbers for the right purpose with maintained libraries |
| [`security-test-writer`](skills/security-test-writer/SKILL.md) | Adds automated security tests to an existing project, covering permissions, invalid input, sessions and past vulnerabilities |
| [`security-fix-verifier`](skills/security-fix-verifier/SKILL.md) | Checks that a security fix removes the root cause, covers similar places and does not break normal use |
| [`secure-logging-review`](skills/secure-logging-review/SKILL.md) | Reviews what an application logs, so that incidents can be investigated without storing passwords, tokens or unnecessary personal data |

Early-stage skills made with the help of Claude. Use them only on systems and data you own or are allowed to review.
