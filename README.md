# Cybersecurity Packs for Claude

Six packs with 61 defensive cybersecurity skills for students, developers and small teams without a security specialist.

[![Tests](https://github.com/rocamarc2009klk/config-security-review/actions/workflows/test.yml/badge.svg)](https://github.com/rocamarc2009klk/config-security-review/actions/workflows/test.yml)

[Leer en español](README.es.md)

> Early-stage project made with the help of Claude. It does not replace a professional audit.

## Example

Checking the insecure example included in this project gives:

```text
[HIGH] Dockerfile:3 A secret appears to be written into the image.
  Fix: Pass it at run time, or use a build secret mount.
[HIGH] docker-compose.yml:5 Container has almost full control of the host.
  Fix: Remove privileged and add only the capabilities it needs.
[MEDIUM] Dockerfile:2 The final image appears to run as root.
  Fix: Create an unprivileged user and add a USER line.
[MEDIUM] docker-compose.yml:9 Database port is published on every network interface.
  Fix: Remove the port, or bind it to 127.0.0.1.
[LOW] Dockerfile:2 Base image has no fixed version.
  Fix: Use a specific version tag or a digest.
5 finding(s). No findings does not mean the project is secure.
```

Did something fail or give a false positive? [Tell us in an issue](https://github.com/rocamarc2009klk/config-security-review/issues/new/choose).

## Packs

| Pack | Skills | What it is for |
| --- | --- | --- |
| `cybersecurity-pack` | 11 | Start here. Review projects, analyse logs and emails, and handle incidents. |
| [`blue-team-pack`](packs/blue-team-pack/README.md) | 10 | Detect, investigate and report security incidents. |
| [`secure-development-pack`](packs/secure-development-pack/README.md) | 10 | Design, review and test application security. |
| [`cloud-devops-pack`](packs/cloud-devops-pack/README.md) | 10 | Secure cloud accounts, containers, pipelines and releases. |
| [`personal-privacy-pack`](packs/personal-privacy-pack/README.md) | 10 | Protect accounts, devices, purchases and personal data. |
| [`study-career-pack`](packs/study-career-pack/README.md) | 10 | Learn cybersecurity and prepare for a first job. |

## Skills in the starter pack

| Skill | What it does | Includes a script |
| --- | --- | --- |
| `config-security-review` | Finds risky settings in Docker, GitHub Actions, nginx, SSH and `.env` files | Yes |
| `secure-code-review` | Reviews application code and shows corrected versions | No |
| `dependency-review` | Decides which vulnerable packages to update first | No |
| `http-headers-review` | Checks a website's security headers and cookies | Yes |
| `linux-hardening` | Plans safe improvements for a Linux machine | No |
| `threat-modeling` | Finds security risks in a design | No |
| `log-triage` | Looks for signs of attack in SSH and web logs | Yes |
| `phishing-analysis` | Examines a suspicious email without opening its links | Yes |
| `incident-response` | Guides the first steps after an incident | No |
| `secret-leak-response` | Helps when a key or password is published by mistake | No |
| `security-study-coach` | Plans, quizzes and hints for learning security | No |

## Install in Claude Code

```
/plugin marketplace add rocamarc2009klk/config-security-review
/plugin install cybersecurity-pack@rocamarc-security
```

To install another pack, change its name in the second line, for example `blue-team-pack@rocamarc-security`. Install only the ones you need.

To install a single skill, download this repository and copy its folder from `skills/` or `packs/<pack>/skills/` to `~/.claude/skills/`.

Then ask in your own words, for example:

- *"Review the security of this project's configuration."*
- *"Was my server attacked? Here is auth.log."*
- *"Is this email phishing?"*
- *"I'm stuck on a Bandit level. Give me a hint, not the answer."*

## Use the scripts without Claude

They need Python 3.9 or later and no other packages. They only read the files you give them and make no network requests.

```bash
python3 skills/config-security-review/scripts/check.py examples/insecure
python3 skills/log-triage/scripts/log_summary.py auth.log
python3 skills/phishing-analysis/scripts/inspect_eml.py message.eml
python3 skills/http-headers-review/scripts/check_headers.py headers.txt
```

The project in `examples/insecure` is insecure on purpose.

## Privacy

When you use a skill, Claude reads the files it works with. Remove passwords, keys and personal data that are not needed.

## Limitations

The scripts look for known patterns, so they can miss problems or report false positives. Use these skills only on systems and files you own or are allowed to review.

## Contributing

Bug reports and improvements are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
