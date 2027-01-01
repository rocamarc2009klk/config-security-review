#!/usr/bin/env python3
"""Summarise SSH and web server logs. Read-only, offline, standard library only."""
import argparse
import gzip
import json
import re
import sys
from collections import Counter
from urllib.parse import unquote

SSH_FAIL = re.compile(r"sshd\S*: Failed \S+ for (?:invalid user )?(.*) from (\S+) port \d+")
SSH_OK = re.compile(r"sshd\S*: Accepted (\S+) for (\S+) from (\S+) port \d+")
SSH_ANY = re.compile(r"\bsshd\S*: ")
WEB = re.compile(r'^(\S+) \S+ \S+ \[([^\]]+)\] "(\S+) (\S+)[^"]*" (\d{3}) (\S+)')
PROBES = [
    ("sensitive file", re.compile(r"/\.(env|git|aws|ssh)\b", re.I)),
    ("path traversal", re.compile(r"\.\./|\.\.\\")),
    ("SQL injection", re.compile(r"\bunion\b.{0,20}\bselect\b|'\s*or\s+'?1'?\s*=", re.I)),
    ("script injection", re.compile(r"<script", re.I)),
]


def open_log(path):
    opener = gzip.open if str(path).endswith(".gz") else open
    return opener(path, "rt", encoding="utf-8", errors="replace")


def summarise(lines, threshold=5, top=10):
    failures, users, statuses, denied = Counter(), Counter(), Counter(), Counter()
    after_failures, probes = [], []
    accepted = unparsed = total = 0
    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        total += 1
        if match := SSH_FAIL.search(line):
            user, address = match.groups()
            failures[address] += 1
            users[user] += 1
        elif match := SSH_OK.search(line):
            method, user, address = match.groups()
            accepted += 1
            if failures[address] >= threshold:
                after_failures.append({"address": address, "user": user, "method": method,
                                       "failures_before": failures[address], "line": line})
        elif match := WEB.match(line):
            address, when, method, target, status, size = match.groups()
            statuses[status] += 1
            if status in ("401", "403", "404"):
                denied[address] += 1
            decoded = unquote(unquote(target)).replace("+", " ")
            kinds = [name for name, pattern in PROBES if pattern.search(decoded)]
            if kinds:
                probes.append({"address": address, "time": when, "method": method, "target": target,
                               "status": int(status), "size": size, "kinds": kinds})
        elif not SSH_ANY.search(line):
            unparsed += 1
    # Answered probes come first because they need checking most.
    probes.sort(key=lambda p: not 200 <= p["status"] < 300)
    return {
        "total_lines": total,
        "unparsed_lines": unparsed,
        "ssh": {"failed": sum(failures.values()), "accepted": accepted,
                "top_failing_addresses": failures.most_common(top),
                "top_targeted_users": users.most_common(top),
                "success_after_failures": after_failures},
        "web": {"statuses": dict(sorted(statuses.items())),
                "top_denied_addresses": denied.most_common(top),
                "probe_count": len(probes), "probes": probes[:top * 5]},
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", help="log files, oldest first")
    parser.add_argument("--threshold", type=int, default=5,
                        help="failures before a success is reported (default 5)")
    parser.add_argument("--json", action="store_true", help="compact JSON output")
    args = parser.parse_args(argv)

    def lines():
        for path in args.files:
            with open_log(path) as handle:
                yield from handle

    try:
        result = summarise(lines(), args.threshold)
    except (OSError, EOFError) as error:
        print(f"Could not read the log: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=None if args.json else 2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
