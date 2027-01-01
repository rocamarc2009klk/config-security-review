---
name: ioc-extractor
description: Extracts IP addresses, domains, URLs, file hashes and CVE numbers from reports or logs, and writes them in a safe form. Use when someone pastes a threat report or alert and wants a clean list of indicators.
---

# Ioc extractor

Produce a clean list of indicators with context, ready for review.

## Steps

1. Save the text to a file and run:

   ```
   python3 <skill-folder>/scripts/extract_iocs.py <report.txt>
   ```

   It works offline, accepts text written with `hxxp` or `[.]`, and prints addresses in a form that cannot be clicked.
2. Read the source around each result. A report also mentions legitimate sites, the publisher's own domain and victims.
3. Sort the results into **malicious according to the source**, **mentioned only for context** and **unclear**.
4. Add the source, its date and the role of each indicator, such as download server or phishing page.

## Judging indicators

- File hashes are precise but change easily.
- Domains and URLs lose value with time.
- IP addresses are often shared by many websites. Blocking one can break legitimate services.
- Version numbers can look like IP addresses. Check them.

## Result

Give a table with type, value, role, source and date. Offer CSV if the user will import it.

## Rules

- Never visit an indicator or look it up in an online service without permission. A lookup can reveal the investigation.
- Do not recommend automatic blocking of the whole list.
- Extraction finds patterns. It does not prove that something is malicious.
