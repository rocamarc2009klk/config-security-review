---
name: sigma-rule-writer
description: Writes and improves Sigma detection rules from a described behaviour or sample log, with false positives and test cases. Use when someone wants a detection rule for a SIEM or asks to review a Sigma rule.
---

# Sigma rule writer

Write detections that catch a behaviour and that an analyst can maintain.

## Steps

1. Define the behaviour in one sentence. Detect what the attacker must do, not only a file name that is easy to change.
2. Confirm the log source and that it records the needed fields. Ask for one sanitised sample event if possible.
3. Write the rule:

   ```yaml
   title: Security Log Cleared
   id: <new UUID>
   status: experimental
   description: Detects clearing of the Windows Security log
   logsource:
     product: windows
     service: security
   detection:
     selection:
       EventID: 1102
     condition: selection
   falsepositives:
     - Planned maintenance by an administrator
   level: high
   ```

4. Give at least one event that must match and one similar, legitimate event that must not.
5. Suggest validating with `sigma check` and converting with `sigma convert` for the user's backend.

## Quality checks

- Field names match the chosen log source.
- Filters are narrow. A broad exclusion gives attackers a place to hide.
- The level reflects both impact and how often false positives are expected.
- ATT&CK tags are included only when they clearly apply.

## Rules

- Keep `status: experimental` until the rule has been tested on real data.
- Generate a real UUID with a tool. Do not make one up by hand.
- Do not claim that a rule works in a SIEM where it has not been run.
