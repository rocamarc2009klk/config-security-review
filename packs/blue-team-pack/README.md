# Blue Team Pack

Detect, investigate and report security incidents. Part of the [cybersecurity packs for Claude](https://github.com/rocamarc2009klk/config-security-review).

## Install in Claude Code

```
/plugin marketplace add rocamarc2009klk/config-security-review
/plugin install blue-team-pack@rocamarc-security
```

## Skills

| Skill | What it does |
| --- | --- |
| [`windows-event-triage`](skills/windows-event-triage/SKILL.md) | Interprets Windows security and system events to find suspicious logins, new accounts, new services or cleared logs |
| [`sigma-rule-writer`](skills/sigma-rule-writer/SKILL.md) | Writes and improves Sigma detection rules from a described behaviour or sample log, with false positives and test cases |
| [`network-capture-review`](skills/network-capture-review/SKILL.md) | Reviews a pcap or pcapng network capture the user is allowed to inspect, summarising hosts, protocols, DNS and unusual connections |
| [`alert-triage`](skills/alert-triage/SKILL.md) | Helps decide whether a security alert is real, harmless or needs escalation, using a consistent set of questions |
| [`threat-hunting-plan`](skills/threat-hunting-plan/SKILL.md) | Turns a concern about attackers into a testable threat hunt with a hypothesis, data sources, queries and an end point |
| [`ioc-extractor`](skills/ioc-extractor/SKILL.md) | Extracts IP addresses, domains, URLs, file hashes and CVE numbers from reports or logs, and writes them in a safe form |
| [`suspicious-process-review`](skills/suspicious-process-review/SKILL.md) | Examines an unknown process, service or startup item on the user's own Windows, Linux or macOS computer and explains whether it is normal |
| [`account-compromise-review`](skills/account-compromise-review/SKILL.md) | Reviews sign-in history and settings of a cloud or email account to work out whether someone else got in and what they could reach |
| [`backup-recovery-check`](skills/backup-recovery-check/SKILL.md) | Checks whether backups would really allow recovery after ransomware, a broken disk or a mistake, and prepares a restore test |
| [`incident-report-writer`](skills/incident-report-writer/SKILL.md) | Writes a clear security incident report from notes, tickets and timelines, for managers or technical teams |

Early-stage skills made with the help of Claude. Use them only on systems and data you own or are allowed to review.
