# Config Security Review

A Claude skill that reviews your project's configuration files, explains security mistakes in plain language and suggests fixes.

[Leer en español](README.es.md)

> Early-stage project. It catches common mistakes and does not replace a professional audit.

## What it checks

| Files | Examples |
| --- | --- |
| Dockerfile | Running as root, secrets in the image, unpinned versions |
| Docker Compose | Privileged containers, Docker socket access, public database ports |
| GitHub Actions | Script injection, unsafe checkouts, excessive permissions |
| nginx | Directory listing, obsolete TLS |
| `sshd_config` | Root login, empty passwords, password login |
| `.env` and text files | Missing `.gitignore` entry, AWS keys, GitHub tokens, private keys |

The checker only reads files, makes no network requests and never prints the secrets it finds. When you use it through Claude, Claude also reads the files it reviews, so remove real secrets first.

## Install in Claude Code

Download this repository, open a terminal in its folder and run:

```bash
mkdir -p ~/.claude/skills
cp -r skills/config-security-review ~/.claude/skills/
```

Then ask: *"Review the security of this project's configuration."*

## Use without Claude

You need Python 3.9 or later and no other packages.

```bash
python3 skills/config-security-review/scripts/check.py path/to/project
```

Add `--json` for JSON output, or `--fail-on high` to make a CI job fail on serious findings.

Try it on the included example, which is insecure on purpose:

```bash
python3 skills/config-security-review/scripts/check.py examples/insecure
```

## Limitations

It matches patterns line by line, so it can miss problems or report false positives. It does not scan dependencies, application code or Git history.

## Contributing

Bug reports and new checks are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
