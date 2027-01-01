---
name: secrets-management-plan
description: Designs how a project should store, deliver, rotate and revoke passwords, API keys and certificates. Use when secrets are in .env files, shared by chat or used by several people and servers.
---

# Secrets management plan

Choose a system the team will really use, then move one secret at a time.

## Steps

1. Make an inventory with names and owners only, never values: purpose, where it is used, permissions, age and how to replace it.
2. Ask about team size, hosting and budget.
3. Remove the need for a secret where possible. Managed identities and short-lived credentials are better than a stored key.
4. Recommend one place as the source of truth:

   | Situation | Reasonable option |
   | --- | --- |
   | One person, local development | Ignored `.env` file plus a password manager |
   | Small team on a hosting platform | The platform's encrypted variables |
   | Cloud infrastructure | The provider's secret manager |
   | Several clouds or strict needs | A dedicated secret manager that someone can maintain |

5. Plan the migration and rotation.

## Migration for each secret

1. Create a new value with the minimum permissions.
2. Store it and give access to the specific application.
3. Update the application and check that it works.
4. Revoke the old value.
5. Check that nothing still tries to use it.

## Operating rules

- Use different values for development and production.
- Replace a secret when someone with access leaves or there is a suspicion of exposure.
- Record access without recording the value.
- Give two trusted people an emergency route.
- Keep `.env.example` with names and harmless examples.

## Rules

- Never ask the user to paste a real secret.
- Environment variables are convenient, but processes and error reports can expose them.
- Do not revoke a production key before its replacement works, unless it has been exposed.
