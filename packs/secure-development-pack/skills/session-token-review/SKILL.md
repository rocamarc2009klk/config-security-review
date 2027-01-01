---
name: session-token-review
description: Reviews cookies, server sessions, JWTs and refresh tokens for unsafe storage, expiry or verification. Use when someone asks how to keep users signed in, where to store a token or whether their JWT code is safe.
---

# Session token review

Check how the app recognises a user after login, and how that access ends.

## Steps

1. Identify the type of session and draw its life: creation, storage, renewal and end.
2. Ask whether it is a website, mobile app or communication between servers. Advice differs.
3. Check the code with the lists below.
4. Recommend the simplest option that fits. A server session in a secure cookie is enough for many websites.

## Cookies and sessions

- The identifier is long, random and replaced after login.
- The cookie uses `Secure`, `HttpOnly` and a suitable `SameSite` value.
- Requests that change data have protection against cross-site requests.
- Logging out ends the session on the server, not only in the browser.
- There is both an inactivity limit and a maximum life.

## JWT

- The code fixes the accepted algorithm and does not trust the one named in the token.
- It verifies the signature, expiry, issuer and audience.
- The contents hold no secrets. Anyone holding a JWT can read it.
- Access tokens are short-lived. There is a plan for revoking access.
- Signing keys are random, kept out of the code and can be replaced.

## Refresh tokens

They are stored as a hash, replaced after each use and linked to a session. Reusing an old one should end that session.

## Browser storage

`localStorage` can be read by any script running on the page. `HttpOnly` cookies avoid that, but need cross-site request protection. Explain the trade-off.

## Rules

- Do not ask for a real token. If one is pasted, recommend revoking it.
- Decoding a JWT is not verifying it. Point out code that confuses the two.
