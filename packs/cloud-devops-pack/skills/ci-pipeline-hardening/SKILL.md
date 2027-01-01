---
name: ci-pipeline-hardening
description: Secures CI/CD pipelines such as GitHub Actions or GitLab CI against stolen secrets, untrusted code and unsafe releases. Use when someone is creating a pipeline or asks whether theirs is safe.
---

# Ci pipeline hardening

A pipeline can hold the keys to production. Treat its configuration as privileged code.

## Steps

1. Draw the route from a code change to production, and mark where secrets become available.
2. List who can start each job, including people outside the project.
3. Check the areas below.
4. Propose changes that can be merged one at a time.

## Untrusted code

- Jobs for outside contributions have no secrets and no write access.
- Titles, branch names and comments are never inserted directly in shell commands. Pass them through environment variables and quote them.
- Self-hosted machines do not run code from public pull requests.
- Caches and files created by untrusted jobs are not trusted by release jobs.

## Permissions

- The default token can only read. Each job adds what it needs.
- Cloud access uses short-lived identity tokens, limited to one repository and branch or environment.
- Production requires a protected environment and a reviewer.

## Dependencies

- Third-party actions are fixed to a full commit and updated deliberately.
- Lock files are respected, for example with `npm ci`.
- Downloaded tools have a fixed version and a checked signature or checksum.

## Release

Build once and promote the same result between environments. Protect release branches and tags. Keep a tested way to return to the previous version.

## Report

Give the route an attacker could follow, the smallest fix, the resulting YAML and how to test it without deploying.

## Rules

- Do not run or change a pipeline without permission.
- Hiding secrets in logs is a last safety net. A modified value can still appear.
- Never print environment variables to debug a job with secrets.
