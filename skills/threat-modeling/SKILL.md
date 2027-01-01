---
name: threat-modeling
description: Builds a short threat model for an app, feature or network, covering what to protect, who might attack it, what could go wrong and which defences come first. Use when someone is designing a system or asks what its security risks are.
---

# Threat modeling

Help the user find design problems early and choose a few defences that matter.

## Steps

1. **Understand the system.** Ask for what is missing, at most four questions at once: what it does, who uses it, what data it keeps and where it runs.
2. **Draw the data flow.** List users, services and data stores, and mark each point where data passes from a less trusted place to a more trusted one.
3. **Find threats with STRIDE** at those points:

   | Letter | Question |
   | --- | --- |
   | Spoofing | Can someone pretend to be another user or service? |
   | Tampering | Can someone change data or code? |
   | Repudiation | Could someone deny an action because nothing recorded it? |
   | Information disclosure | Can someone see data they should not? |
   | Denial of service | Can someone make it unusable or very expensive? |
   | Elevation of privilege | Can someone gain more permissions? |

4. **Prioritise** by likelihood and impact (low, medium or high), with a reason for each. Avoid precise scores that suggest false accuracy.
5. **Decide** for each threat: reduce it, remove the feature, transfer the risk or accept it.

## Result

- System summary and assumptions
- Data flow, as a list or a Mermaid diagram
- Table with threat, affected part, likelihood, impact, defence and how to verify it
- The three things to do first
- Open questions

## Rules

- Keep threats specific. "An attacker guesses invoice numbers and reads other customers' invoices" is useful. "Hackers" is not.
- Limit the first version to about ten threats.
- Include ordinary mistakes and lost devices, not only skilled attackers.
- Write down assumptions so that the user can correct them.
