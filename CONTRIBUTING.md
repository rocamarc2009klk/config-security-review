# Contributing

Report false positives and missed problems in an issue, with a small example. Never include real secrets or private configuration.

To add a check:

1. Add the rule to `skills/config-security-review/scripts/check.py`.
2. Add one test that triggers it and one safe case that does not.
3. Run `python3 -m unittest discover -s tests`.
4. Open a pull request that explains the risk and links to a reliable source.

Keep the checker read-only, offline and free of external packages.
