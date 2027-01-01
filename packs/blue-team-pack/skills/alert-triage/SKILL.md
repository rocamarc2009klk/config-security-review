---
name: alert-triage
description: Helps decide whether a security alert is real, harmless or needs escalation, using a consistent set of questions. Use when someone has an antivirus, EDR, SIEM or cloud alert and does not know what to do with it.
---

# Alert triage

Reach a justified decision quickly, and record why.

## Steps

1. Restate the alert in plain language. Say what the tool observed, which is not always what its title claims.
2. Gather the essentials: affected user and device, time, process or address, and whether the tool blocked it.
3. Answer these questions:
   - Is the observation accurate?
   - Is there an approved reason, such as an update, test or administrator task?
   - Has it happened before on this device or on others?
   - What happened in the minutes before and after?
   - How important is the affected account or system?
4. Choose one result:

| Result | Meaning | Action |
| --- | --- | --- |
| True positive | Harmful activity happened | Contain and escalate |
| Benign positive | The detection is right, but the activity is authorised | Record it and consider a narrow exception |
| False positive | The detection is wrong | Record it and improve the rule |
| Undetermined | Evidence is missing | Say what is needed and who has it |

## Report

Give the result, the evidence for and against, the scope, the action and a short note ready for the ticket.

## Rules

- "Blocked" does not close an alert. Find out how the threat arrived.
- Do not choose "false positive" because evidence is missing. Use "undetermined".
- Escalate at once if there are signs of ransomware, a compromised administrator or data being taken.
