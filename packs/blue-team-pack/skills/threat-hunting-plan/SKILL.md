---
name: threat-hunting-plan
description: Turns a concern about attackers into a testable threat hunt with a hypothesis, data sources, queries and an end point. Use when someone wants to search their own environment for threats that did not raise an alert.
---

# Threat hunting plan

Plan a hunt that can be finished and that leaves something useful even if nothing is found.

## Steps

1. Ask which systems they run, which logs they keep, for how long, and what worries them most.
2. Write a hypothesis that could be proved wrong. For example: "If someone is using stolen VPN credentials, we will see logins from networks that the user has never used."
3. List the data needed and check that it exists. If it does not, the first result of the hunt is that gap.
4. Define normal first. Measure what usual activity looks like before looking for oddities.
5. Write queries in the user's own tool, starting broad and then narrowing.
6. Set a time limit and the conditions for stopping or escalating.

## Plan format

- Hypothesis and why it matters here
- Related ATT&CK technique, checked against the official site
- Systems, period and data sources
- Queries and expected normal results
- What would support or weaken the hypothesis
- Time limit, owner and who to contact if something is found

## After the hunt

Turn useful queries into detections, record gaps in logging and note which explanations were ruled out.

## Rules

- Hunt only in environments the user is authorised to examine.
- "Nothing found" means nothing was found in this data and period. It does not mean there is no intruder.
- If an intrusion is found, stop hunting and begin the incident response process.
