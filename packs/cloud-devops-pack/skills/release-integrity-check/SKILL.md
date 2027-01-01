---
name: release-integrity-check
description: Helps publish software that users can verify, with protected builds, checksums, signatures, provenance and a list of components. Use when someone is releasing a package, app or container and wants to secure the supply chain.
---

# Release integrity check

Help users confirm that what they download came from the project and was not changed.

## Steps

1. Map the release: source, build machine, accounts, files and where users download them.
2. Ask who could replace a release today. Include package registry accounts and old tokens.
3. Apply the levels below in order. A small project does not need everything on the first day.

## Level 1: protect the accounts

- Two-step verification for every maintainer of the code and registry
- Publishing tokens limited to one package, or trusted publishing without a stored token
- Protected main branch and release tags
- More than one trusted maintainer when possible

## Level 2: build cleanly

- Build in CI from a tagged commit, not on a personal laptop
- Fixed dependencies and tools
- Inspect the final package for secrets, tests and unnecessary files

## Level 3: let users verify

- Publish SHA-256 checksums
- Sign releases or publish provenance with the tools the registry supports
- Publish an SBOM in SPDX or CycloneDX format
- Explain verification with commands that have been tested

A checksum stored beside the file detects damage. If an attacker controls that page, they can replace both, so a signature adds more protection.

## Before publishing

Check the version, changelog, licence, contents, clean installation and how to withdraw a bad release.

## Report

Give current level, most serious gap, next step and a release checklist for the project.

## Rules

- Never publish, sign or create a tag without permission.
- Never ask for the signing key.
- An SBOM lists components. It does not prove that they are safe.
