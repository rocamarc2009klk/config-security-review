---
name: security-test-writer
description: Adds automated security tests to an existing project, covering permissions, invalid input, sessions and past vulnerabilities. Use when someone wants to prevent security bugs from returning.
---

# Security test writer

Write small tests that fail when a protection disappears.

## Steps

1. Look at the project's test framework, helpers and naming, and reuse them.
2. Choose the most valuable protections. Start with past bugs, permissions and anything involving money or personal data.
3. Write each test as a rule, such as "a user cannot download another user's invoice".
4. Check that the test can fail. Remove or weaken the protection temporarily in a local copy, see it fail and then restore it.
5. Run the full suite and confirm that the working tree holds only the intended changes.

## Useful tests

- **Access:** signed-out, wrong user, wrong role and the permitted user
- **Input:** limits, missing fields, unexpected types and unknown fields
- **Output:** user text appears as text and not as page code
- **Sessions:** expired, closed and replaced sessions
- **Limits:** too many attempts and oversized requests
- **Settings:** security headers and cookie attributes
- **Errors:** no internal details reach the user

## Good practice

Check the result and its side effects. A 403 answer is not enough if the record was deleted anyway. Use invented data and a controlled clock instead of real waiting. Keep each test independent.

## Report

List what is now covered, what remains uncovered and any real bug found. Keep a failing test for a real bug and explain it. Do not change the test to hide the problem.

## Rules

- Run only against local or test systems.
- Never use real customer data or credentials.
- High coverage does not mean high security.
