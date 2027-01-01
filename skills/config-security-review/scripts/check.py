#!/usr/bin/env python3
"""Find common security mistakes in configuration files.

Read-only, no network access, standard library only.
Secret values are never included in the output.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "__pycache__", "dist", "build"}
MAX_BYTES = 1_000_000
LEVELS = {"low": 1, "medium": 2, "high": 3}

SECRETS = [
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b")),
    ("private key", re.compile(r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----")),
]
DB_PORTS = {"3306", "5432", "6379", "9200", "27017"}


def finding(severity, rule, line, message, fix):
    return {"severity": severity, "rule": rule, "line": line, "message": message, "fix": fix}


def active_lines(text):
    """Yield (number, line), leaving out blank lines and full-line comments."""
    for number, line in enumerate(text.splitlines(), 1):
        if line.strip() and not line.lstrip().startswith("#"):
            yield number, line


def check_secrets(text):
    return [
        finding("high", "secret-in-file", number, f"Possible {name} stored in the file.",
                "Revoke and replace it, then load it from a secret manager or environment variable.")
        for number, line in enumerate(text.splitlines(), 1)
        for name, pattern in SECRETS
        if pattern.search(line)
    ]


def check_dockerfile(text):
    out, stages, user, last_from = [], set(), None, 1
    for number, line in active_lines(text):
        source = re.match(r"\s*FROM\s+(?:--\S+\s+)*(\S+)(?:\s+AS\s+(\S+))?", line, re.I)
        if source:
            image, stage = source.groups()
            user, last_from = None, number
            known = image.lower() in stages or image == "scratch" or "$" in image
            tag = image.rsplit("/", 1)[-1].partition(":")[2]
            if not known and "@" not in image and tag in ("", "latest"):
                out.append(finding("low", "docker-unpinned-image", number,
                                   "Base image has no fixed version.",
                                   "Use a specific version tag or a digest."))
            if stage:
                stages.add(stage.lower())
        named_user = re.match(r"\s*USER\s+(\S+)", line, re.I)
        if named_user:
            user = named_user.group(1).split(":")[0]
        if re.match(r"\s*(ENV|ARG)\s+\w*(PASSWORD|SECRET|TOKEN|API_?KEY)\w*(\s*=\s*|\s+)[^\s$]", line, re.I):
            out.append(finding("high", "docker-secret-in-image", number,
                               "A secret appears to be written into the image.",
                               "Pass it at run time, or use a build secret mount."))
        if re.match(r"\s*ADD\s+(?:--\S+\s+)*https?://", line, re.I):
            out.append(finding("medium", "docker-add-url", number,
                               "ADD downloads a remote file.",
                               "Download it in a RUN step and verify its checksum."))
        if re.search(r"\b(curl|wget)\b[^|]*\|\s*(sudo\s+)?(ba)?sh\b", line):
            out.append(finding("medium", "docker-pipe-to-shell", number,
                               "A downloaded script runs without being verified.",
                               "Download it, verify its checksum, then run it."))
    if user in (None, "root", "0"):
        out.append(finding("medium", "docker-runs-as-root", last_from,
                           "The final image appears to run as root.",
                           "Create an unprivileged user and add a USER line."))
    return out


def check_compose(text):
    out = []
    for number, line in active_lines(text):
        if re.search(r"^\s*privileged:\s*[\"']?true\b", line, re.I):
            out.append(finding("high", "compose-privileged", number,
                               "Container has almost full control of the host.",
                               "Remove privileged and add only the capabilities it needs."))
        if "/docker.sock" in line:
            out.append(finding("high", "compose-docker-socket", number,
                               "Access to the Docker socket can give control of the host.",
                               "Remove the mount, or use a restricted socket proxy."))
        if re.search(r"^\s*network_mode:\s*[\"']?host\b", line):
            out.append(finding("medium", "compose-host-network", number,
                               "Container shares the host's network.",
                               "Use a bridge network and publish only the required ports."))
        port = re.match(r"\s*-\s*[\"']?(?:0\.0\.0\.0:)?\d+:(\d+)(?:/tcp)?[\"']?\s*(?:#.*)?$", line)
        if port and port.group(1) in DB_PORTS:
            out.append(finding("medium", "compose-public-database", number,
                               "Database port is published on every network interface.",
                               "Remove the port, or bind it to 127.0.0.1."))
    return out


def check_workflow(text):
    out, run_indent = [], None
    lines = list(active_lines(text))
    target = any(re.search(r"\bpull_request_target\b", line) for _, line in lines)
    untrusted = re.compile(
        r"\$\{\{[^}]*github\.(head_ref|event\.(issue|pull_request|comment|review|discussion)"
        r"\.(title|body|head\.ref))")
    for number, line in lines:
        indent = len(line) - len(line.lstrip())
        run = re.match(r"(\s*(?:-\s+)?)run:", line)
        if run:
            run_indent = len(run.group(1))
        elif run_indent is not None and indent <= run_indent:
            run_indent = None
        if run_indent is not None and untrusted.search(line):
            out.append(finding("high", "actions-script-injection", number,
                               "Text controlled by outsiders is inserted into a shell command.",
                               "Put it in an env variable and use the quoted variable."))
        if target and re.search(r"ref:.*github\.(head_ref|event\.pull_request\.head)", line):
            out.append(finding("high", "actions-untrusted-checkout", number,
                               "pull_request_target checks out code from the pull request.",
                               "Use pull_request, or do not run that code with secrets available."))
        if re.search(r"^\s*permissions:\s*write-all\b", line):
            out.append(finding("medium", "actions-write-all", number,
                               "Workflow token can write to everything.",
                               "Grant only the permissions each job needs."))
        action = re.search(r"uses:\s*[\"']?([\w.-]+)/[\w./-]+@([^\s\"'#]+)", line)
        if action and action.group(1) not in ("actions", "github") \
                and not re.fullmatch(r"[0-9a-f]{40}", action.group(2)):
            out.append(finding("low", "actions-unpinned", number,
                               "Third-party action can change without notice.",
                               "Pin it to a full commit SHA."))
    return out


def check_nginx(text):
    rules = [
        (r"^\s*autoindex\s+on\s*;", "medium", "nginx-directory-listing",
         "Visitors can list the folder's files.", "Set autoindex off."),
        (r"^\s*ssl_protocols\b[^;]*\b(SSLv[23]|TLSv1(\.1)?)(?=[\s;])", "medium", "nginx-old-tls",
         "Obsolete encryption protocols are enabled.", "Use ssl_protocols TLSv1.2 TLSv1.3;"),
        (r"^\s*server_tokens\s+on\s*;", "low", "nginx-version-exposed",
         "nginx shows its version.", "Set server_tokens off."),
    ]
    return match_rules(text, rules)


def check_sshd(text):
    rules = [
        (r"^\s*PermitRootLogin\s+yes\b", "high", "ssh-root-login",
         "Root can log in directly.", "Set PermitRootLogin no."),
        (r"^\s*PermitEmptyPasswords\s+yes\b", "high", "ssh-empty-passwords",
         "Accounts without a password can log in.", "Set PermitEmptyPasswords no."),
        (r"^\s*PasswordAuthentication\s+yes\b", "medium", "ssh-password-login",
         "Password login allows guessing attacks.",
         "Set up and test SSH keys first, then set PasswordAuthentication no."),
        (r"^\s*X11Forwarding\s+yes\b", "low", "ssh-x11-forwarding",
         "Graphical forwarding is on.", "Set X11Forwarding no unless you use it."),
    ]
    return match_rules(text, rules)


def match_rules(text, rules):
    return [finding(severity, rule, number, message, fix)
            for number, line in active_lines(text)
            for pattern, severity, rule, message, fix in rules
            if re.search(pattern, line, re.I)]


def check_env(path, root):
    """Report a .env file that no .gitignore between it and root mentions."""
    folder = path.parent
    while True:
        ignore = folder / ".gitignore"
        if ignore.is_file() and not ignore.is_symlink():
            entries = {e.strip().lstrip("/") for e in ignore.read_text(errors="replace").splitlines()}
            if entries & {path.name, ".env*", "*.env", "**/.env"} or \
                    (path.name != ".env" and ".env.*" in entries):
                return []
        if folder == root or folder == folder.parent:
            break
        folder = folder.parent
    return [finding("high", "env-not-ignored", 1,
                    f"{path.name} is not listed in .gitignore.",
                    "Add it to .gitignore and check whether it was already committed.")]


def checks_for(path):
    name = path.name.lower()
    if name == "dockerfile" or name.startswith("dockerfile.") or name.endswith(".dockerfile"):
        yield check_dockerfile
    if re.fullmatch(r"(docker-)?compose([.-][\w.-]+)?\.ya?ml", name):
        yield check_compose
    if path.suffix in (".yml", ".yaml") and path.parent.parts[-2:] == (".github", "workflows"):
        yield check_workflow
    if path.suffix == ".conf" and ("nginx" in str(path).lower()):
        yield check_nginx
    if name == "sshd_config":
        yield check_sshd


def scan(root):
    root = Path(root).resolve()
    results = []
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for filename in sorted(files):
            path = Path(folder) / filename
            try:
                if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_BYTES:
                    continue
                data = path.read_bytes()
                if b"\0" in data:
                    continue
                text = data.decode("utf-8", errors="replace")
                found = check_secrets(text)
                for check in checks_for(path):
                    found += check(text)
                if re.fullmatch(r"\.env(\.\w+)?", filename) and \
                        not filename.endswith((".example", ".sample", ".template")):
                    found += check_env(path, root)
            except OSError as error:
                print(f"Could not read {path}: {error.strerror}", file=sys.stderr)
                continue
            for item in found:
                results.append({"file": path.relative_to(root).as_posix(), **item})
    return sorted(results, key=lambda r: (-LEVELS[r["severity"]], r["file"], r["line"]))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("path", help="project folder to review")
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    parser.add_argument("--fail-on", choices=LEVELS, help="exit with 1 at this severity or above")
    args = parser.parse_args(argv)
    if not Path(args.path).is_dir():
        parser.error("path must be an existing folder")
    results = scan(args.path)
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print(f"[{r['severity'].upper()}] {r['file']}:{r['line']} {r['message']}\n  Fix: {r['fix']}")
        print(f"{len(results)} finding(s). No findings does not mean the project is secure.")
    return int(bool(args.fail_on) and any(LEVELS[r["severity"]] >= LEVELS[args.fail_on] for r in results))


if __name__ == "__main__":
    sys.exit(main())
