---
name: api-security-review
description: Reviews a REST or GraphQL API for weak access control, excessive data, missing limits and unsafe defaults. Use when someone shares API code, an OpenAPI file or a GraphQL schema and asks about its security.
---

# Api security review

Review the API as its real clients and a curious outsider would see it.

## Steps

1. Build an inventory from the code and compare it with the documentation. Flag undocumented and old versions that are still active.
2. For each operation record who can call it, what it receives, what it returns and what it changes.
3. Check the areas below.
4. Confirm each finding in the code before reporting it.

## What to check

- **Object access:** the server checks that this caller may use this specific item.
- **Fields:** responses use an explicit list of fields. Input cannot set internal fields such as `role` or `owner_id`.
- **Limits:** page size, body size, request rate and expensive operations are capped.
- **Errors:** outsiders do not receive stack traces, queries or internal addresses.
- **Cross-origin access:** allowed origins are listed. The caller's origin is not copied back together with credentials.
- **Webhooks:** the signature is checked over the raw body, old messages are rejected and repeats are harmless.
- **Outgoing requests:** user-supplied addresses cannot reach internal services.
- **GraphQL:** depth, cost and batch size are limited, and permissions are checked in resolvers.

## Report

Give a table of operations with access and risk, then detailed findings with corrected code. Put changes that could break existing clients in their own section.

## Rules

- Do not send requests to a live API without clear permission.
- Hidden documentation is not protection, and disabling GraphQL introspection does not replace access checks.
- API keys identify an application. They do not prove which person is using it.
