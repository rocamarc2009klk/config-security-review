#!/usr/bin/env python3
"""Extract indicators from text. Offline, read-only, standard library only."""
import argparse
import ipaddress
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

URL = re.compile(r"https?://[^\s<>\"'`]+", re.I)
IPV4 = re.compile(r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w]|\.\d)")
DOMAIN = re.compile(r"(?<![\w@./-])(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+(?:xn--[a-z0-9-]+|[a-z]{2,24})(?![\w-])", re.I)
HASHES = {"md5": 32, "sha1": 40, "sha256": 64}
CVE = re.compile(r"\bCVE-\d{4}-\d{4,}\b", re.I)
# Common file endings that look like domains. ".com" and ".zip" can be either, so they are kept.
FILES = {"exe", "dll", "txt", "log", "pdf", "doc", "docx", "xls", "xlsx", "js", "php", "html", "json",
         "xml", "bat", "ps1", "vbs", "png", "jpg", "jpeg", "gif", "csv", "yml", "yaml", "conf", "tmp"}


def refang(text):
    text = re.sub(r"\bhxxp", "http", text, flags=re.I)
    return re.sub(r"\[\.\]|\(\.\)|\[dot\]", ".", text, flags=re.I).replace("[:]", ":")


def defang(value):
    return re.sub(r"^http", "hxxp", value, flags=re.I).replace(".", "[.]")


def unique(values):
    return list(dict.fromkeys(values))


def extract(text):
    text = refang(text)
    urls = unique(u.rstrip(".,;:!?)]}") for u in URL.findall(text))
    public, internal, domains = [], [], []

    def add_address(value):
        try:
            address = ipaddress.ip_address(value)
        except ValueError:
            return False
        (public if address.is_global else internal).append(str(address))
        return True

    for url in urls:
        try:
            host = urlsplit(url).hostname
        except ValueError:
            continue
        if host and not add_address(host):
            domains.append(host.lower())
    rest = URL.sub(" ", text)
    for value in IPV4.findall(rest):
        add_address(value)
    for match in DOMAIN.findall(rest):
        if match.rsplit(".", 1)[1].lower() not in FILES:
            domains.append(match.lower())
    result = {
        "urls": [defang(u) for u in urls],
        "domains": [defang(d) for d in unique(domains)],
        "public_ips": [defang(a) for a in unique(public)],
        "non_public_ips": [defang(a) for a in unique(internal)],
    }
    for name, size in HASHES.items():
        pattern = rf"(?<![0-9a-f])[0-9a-f]{{{size}}}(?![0-9a-f])"
        result[name] = unique(h.lower() for h in re.findall(pattern, text, re.I))
    result["cves"] = unique(c.upper() for c in CVE.findall(text))
    result["note"] = "Patterns only. IPv6 is read only inside URLs. Being listed is not proof of harm."
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="text file to read")
    args = parser.parse_args(argv)
    try:
        text = Path(args.file).read_text(encoding="utf-8", errors="replace")
    except OSError as error:
        print(f"Could not read the file: {error}", file=sys.stderr)
        return 2
    print(json.dumps(extract(text), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
