#!/usr/bin/env python3
"""Describe a suspicious .eml file without opening links or attachments."""
import argparse
import hashlib
import json
import re
import sys
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

RISKY = {".exe", ".scr", ".js", ".vbs", ".bat", ".cmd", ".ps1", ".lnk", ".iso", ".img", ".hta",
         ".html", ".htm", ".svg", ".docm", ".xlsm", ".zip", ".rar", ".7z"}
URL = re.compile(r"https?://[^\s<>\"']+", re.I)
DOMAIN = re.compile(r"^(?:https?://)?((?:[\w-]+\.)+[a-z]{2,})(?:[/:?#]|$)", re.I)


def defang(text):
    return re.sub(r"http", "hxxp", text, flags=re.I).replace(".", "[.]")


def host_of(url):
    try:
        return (urlsplit(url).hostname or "").lower()
    except ValueError:
        return ""


def domain_of(header):
    return parseaddr(str(header or ""))[1].rpartition("@")[2].lower()


def related(first, second):
    """True when the domains are equal or one is a subdomain of the other."""
    return first == second or first.endswith("." + second) or second.endswith("." + first)


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found, self.href, self.text = [], None, []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.close_link()
            self.href, self.text = dict(attrs).get("href") or "", []

    def handle_data(self, data):
        if self.href is not None:
            self.text.append(data)

    def handle_endtag(self, tag):
        if tag == "a":
            self.close_link()

    def close_link(self):
        if self.href:
            self.found.append((self.href.strip(), " ".join("".join(self.text).split())))
        self.href = None


def body_text(part):
    data = part.get_payload(decode=True) or b""
    try:
        return data.decode(part.get_content_charset() or "utf-8", errors="replace")
    except LookupError:
        return data.decode("utf-8", errors="replace")


def inspect(raw):
    message = BytesParser(policy=policy.default).parsebytes(raw)
    links, attachments, signs = [], [], []
    for part in message.walk():
        if part.is_multipart():
            continue
        name = part.get_filename()
        if name or part.get_content_disposition() == "attachment":
            data = part.get_payload(decode=True) or b""
            risky = Path(name or "").suffix.lower() in RISKY
            attachments.append({"name": name, "type": part.get_content_type(), "bytes": len(data),
                                "sha256": hashlib.sha256(data).hexdigest(), "risky_type": risky})
            if risky:
                signs.append(f"Attachment type often used in attacks: {name}")
        elif part.get_content_type() == "text/html":
            parser = Links()
            parser.feed(body_text(part))
            parser.close()
            parser.close_link()
            links += parser.found
        elif part.get_content_type() == "text/plain":
            links += [(url, "") for url in URL.findall(body_text(part))]

    shown_links = []
    for url, label in dict.fromkeys(links):
        host, shown = host_of(url), DOMAIN.match(label)
        mismatch = bool(host and shown and not related(host, shown.group(1).lower()))
        if mismatch:
            signs.append(f"Link shows {defang(shown.group(1))} but goes to {defang(host)}")
        if "xn--" in host:
            signs.append(f"Link uses an internationalised domain: {defang(host)}")
        shown_links.append({"url": defang(url), "label": defang(label), "mismatch": mismatch})

    sender = domain_of(message["From"])
    for header in ("Reply-To", "Return-Path"):
        other = domain_of(message[header])
        if sender and other and not related(sender, other):
            signs.append(f"{header} domain {defang(other)} differs from From domain {defang(sender)}")

    results = [" ".join(str(v).split()) for v in message.get_all("Authentication-Results", [])]
    for check, outcome in re.findall(r"\b(spf|dkim|dmarc)=(\w+)", " ".join(results), re.I):
        if outcome.lower() in ("fail", "softfail", "permerror"):
            signs.append(f"{check.upper()} result: {outcome.lower()}")
    return {
        "headers": {h: defang(str(message[h])) for h in
                    ("From", "Reply-To", "Return-Path", "To", "Subject", "Date") if message[h]},
        "authentication_results": results,
        "links": shown_links,
        "attachments": attachments,
        "signs": list(dict.fromkeys(signs)),
        "note": "Signs are not proof. No signs does not mean the message is safe.",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="email saved as .eml")
    args = parser.parse_args(argv)
    try:
        raw = Path(args.file).read_bytes()
    except OSError as error:
        print(f"Could not read the message: {error}", file=sys.stderr)
        return 2
    print(json.dumps(inspect(raw), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
