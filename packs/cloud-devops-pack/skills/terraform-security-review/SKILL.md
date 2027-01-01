---
name: terraform-security-review
description: Reviews Terraform or OpenTofu code and plans for public exposure, weak permissions, secrets in state and destructive changes. Use before applying infrastructure changes or when someone shares .tf files.
---

# Terraform security review

Catch costly mistakes before they reach real infrastructure.

## Steps

1. Read the modules, variables and environment-specific values together. A safe default can be changed elsewhere.
2. If the user can provide a plan, review it, because it shows what will really happen. `terraform show` displays a saved plan, which may contain secrets.
3. Look first for **destroy** and **replace**, especially for databases and storage.
4. Check the security points below.
5. If installed, run `terraform fmt -check`, `terraform validate` and the project's scanner. Initialising can download providers, so say so first.

## Security points

- Administration ports or databases open to `0.0.0.0/0` or `::/0`
- Public storage and disabled encryption
- Wildcard permissions
- Logging, backups or deletion protection turned off
- Passwords in `.tf` files or in versioned `.tfvars` files
- State stored locally or without access control, encryption and locking
- Modules and providers without a fixed version
- Commands run through provisioners

Marking a variable as `sensitive` hides it on screen. It can still be stored in state.

## Report

Begin with **safe to apply**, **fix first** or **cannot tell**. Put destructive changes first, then findings with file, line, risk and corrected code.

## Rules

- Never run `apply`, `destroy`, `import` or state changes without explicit approval of that exact plan.
- Do not paste state files into the conversation.
- A scanner warning can be a deliberate choice. Ask for the reason and record it in the code.
