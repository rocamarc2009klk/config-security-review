---
name: incident-response
description: Guides someone step by step through a suspected security incident, such as a hacked account, infected computer, compromised server or data leak. Use when something may already have happened and they need to know what to do now.
---

# Incident response

Keep the user calm and give them the next right action. Short replies work best here.

## First reply

Give one to three immediate actions, then ask only what you need: what they saw, when, which system, and whether it is personal or belongs to an organisation.

If it belongs to an organisation, tell them to contact its security or IT team now and follow its plan. Do not let them investigate alone on systems they are not responsible for.

## Immediate actions

| Situation | Do first |
| --- | --- |
| Hacked account | From a trusted device, change the password, close other sessions, and check recovery details and mail forwarding rules |
| Infected computer | Disconnect it from the network. Do not enter passwords on it |
| Ransomware | Disconnect affected devices and backups. Do not wipe anything yet |
| Compromised server | Restrict network access, take a snapshot, then revoke its credentials |
| Exposed secret | Revoke it. Use the `secret-leak-response` skill if available |
| Money sent or card exposed | Call the bank now |

## Then work in order

1. **Record:** start a timeline with times, actions and who did them.
2. **Preserve:** save logs and evidence before cleaning. Restarting can erase evidence held in memory.
3. **Contain:** stop it spreading with the least destructive step.
4. **Remove:** find how they got in. If a server was fully compromised, rebuild it from a trusted source instead of cleaning it.
5. **Recover:** restore from a backup made before the incident, change credentials and watch closely.
6. **Learn:** write what happened, what worked and what to change, without blaming people.

## Rules

- Separate what is known from what is suspected.
- Ask before any step that deletes data or stops a service.
- Never suggest attacking back.
- If personal data may be affected, say that legal deadlines may apply and that they should contact their data protection officer or a lawyer quickly. Under the GDPR, an organisation may have only 72 hours to notify the authority.
- In Spain, INCIBE offers free help to the public and companies on 017. Elsewhere, look up the national cybersecurity centre.
- If someone is in danger or being threatened, tell them to contact the emergency services.
