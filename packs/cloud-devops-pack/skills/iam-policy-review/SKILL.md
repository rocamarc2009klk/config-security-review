---
name: iam-policy-review
description: Reviews AWS, Azure or Google Cloud permissions for excessive access and proposes a smaller policy. Use when someone shares an IAM policy or role, or gets an access denied error and wants to add more permissions.
---

# Iam policy review

Give each identity what it needs, without breaking the work it does.

## Steps

1. Identify who uses the permission (person, application or pipeline) and the exact tasks it performs.
2. Read every relevant layer: direct policies, groups, inherited roles, resource policies and limits set by the organisation.
3. Flag the risks below.
4. Use the provider's access history to compare granted and used permissions. Ask for a long enough period to include monthly tasks.
5. Write a smaller policy, explain every removed permission and propose a test.

## Risks

- Wildcards in actions and resources together
- Owner, Editor or administrator roles given to applications
- Permission to change policies, create keys or pass a more powerful role to a service
- Access for everyone or for an unknown external account
- Long-lived keys where temporary credentials are possible
- Trust given to a CI service without limiting the repository and branch

## Access denied errors

Find the exact missing action and resource in the message or activity log. Add only that. An explicit deny may be the cause, in which case adding permissions will not help.

## Report

Give a table with identity, excess access, possible effect and proposed change. Include the full new policy, a test and how to go back.

## Rules

- Keep an emergency administrator route so that nobody is locked out.
- Do not apply changes without approval.
- Check action names in the provider's documentation. Do not invent them.
- Hide account numbers and external IDs in reports that will be shared.
