---
name: dependency-review
description: Checks a project's third-party packages for known vulnerabilities and decides which updates matter first. Use when someone asks about npm audit, pip-audit, a CVE, Dependabot alerts or outdated and risky dependencies.
---

# Dependency review

Turn a long list of vulnerability alerts into a short list of things to do.

## Steps

1. Find the lock files and manifests: `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `requirements.txt`, `poetry.lock`, `Cargo.lock`, `go.sum` and similar.
2. Use the audit tool for that ecosystem, if it is installed:

   | Ecosystem | Command |
   | --- | --- |
   | npm | `npm audit --json` |
   | pnpm | `pnpm audit --json` |
   | Python | `pip-audit -r requirements.txt` |
   | Rust | `cargo audit` |
   | Go | `govulncheck ./...` |

   These tools send package names and versions to an online service. Say so before running them on private projects. Ask before installing a missing tool.
3. For each alert, work out whether it affects this project:
   - Is the package used in production, or only for development?
   - Is the vulnerable function used? Search the code for it.
   - Can an outsider's input reach it?
   - Is there a fixed version, and is it a major update?
4. Confirm details in the official advisory. Never invent a CVE number, severity or fixed version.

## Report format

Group the results:

- **Fix now:** reachable from outside, or known to be exploited.
- **Plan:** affects the project but is hard to reach.
- **Watch:** development only, not reachable or no fix yet, with the reason.

For each item give the package, current version, fixed version, reason and exact update command.

## Rules

- Do not run `npm audit fix --force` or major updates without approval. They can break the project.
- After an approved update, run the project's tests and check that the lock file changed as expected.
- Also flag package names that look like misspellings of popular ones, without claiming that they are malicious.
- A clean audit covers only known problems. Say so.
