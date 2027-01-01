---
name: cryptography-usage-review
description: Checks that an app uses encryption, hashing, signatures and random numbers for the right purpose with maintained libraries. Use when code includes AES, SHA, HMAC, keys or password hashing, or someone asks how to encrypt data.
---

# Cryptography usage review

Most mistakes come from using the wrong tool or handling keys badly. Start with the purpose.

## Steps

1. Ask what must be protected, from whom, for how long and who needs to read it.
2. Match the need to the right tool:

   | Need | Use |
   | --- | --- |
   | Store passwords | Argon2id, scrypt or bcrypt |
   | Encrypt data | Authenticated encryption from a high-level library |
   | Check that a message is genuine, with a shared key | HMAC |
   | Let others verify who signed | Digital signature, such as Ed25519 |
   | Check for accidental changes | SHA-256 |
   | Create tokens | The system's cryptographic random generator |
   | Protect traffic | TLS with certificate checks turned on |

3. Inspect the code for the problems below.
4. Plan how existing data will move to the new method.

## Common problems

- Encoding such as Base64 treated as encryption
- Passwords protected with a fast hash
- ECB mode, or encryption without authentication
- A nonce reused with the same key in AES-GCM
- Keys in source code, or the same key used for several purposes
- Certificate checks turned off to hide an error
- Secret values compared with ordinary equality instead of a constant-time function

## Report

Explain the consequence in this app, the replacement and the migration. Mark anything that needs a specialist.

## Rules

- Do not design a new algorithm or protocol.
- Check the library's current documentation before giving code.
- Never delete an old key before confirming that its data has been migrated and backups considered.
