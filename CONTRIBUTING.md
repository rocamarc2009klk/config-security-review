# Contributing

Report false positives and missed problems in an issue, with a small example. Never include real secrets, personal data or private configuration.

To change a skill or script:

1. Keep it defensive. Contributions that attack systems are not accepted.
2. Keep scripts read-only, offline and free of external packages.
3. For each new check, add one test that triggers it and one safe case that does not.
4. Run `python3 -m unittest discover -s tests`.
5. Open a pull request that explains the change and links to a reliable source.
