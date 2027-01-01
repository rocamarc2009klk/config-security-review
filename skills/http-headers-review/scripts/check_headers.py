#!/usr/bin/env python3
"""Review saved HTTP response headers. Makes no requests and never prints cookie values."""
import argparse
import json
import re
import sys
from pathlib import Path


def parse(text):
    """Return the headers of the last response, so redirects are left out."""
    headers = []
    for line in text.splitlines():
        if re.match(r"HTTP/\d", line, re.I):
            headers = []
        elif ":" in line.lstrip(":"):
            name, _, value = line.partition(":")
            headers.append((name.strip().lower(), value.strip()))
    return headers


def review(text):
    headers = parse(text)
    values = {}
    for name, value in headers:
        values.setdefault(name, []).append(value)
    out = []

    def add(severity, rule, message):
        out.append({"severity": severity, "rule": rule, "message": message})

    hsts = " ".join(values.get("strict-transport-security", []))
    age = re.search(r"max-age\s*=\s*\"?(\d+)", hsts, re.I)
    if not age or int(age.group(1)) == 0:
        add("medium", "hsts-missing", "Browsers are not told to always use HTTPS.")
    elif int(age.group(1)) < 15552000:
        add("low", "hsts-short", "HSTS lasts less than 180 days.")

    policies = values.get("content-security-policy", [])
    directives = {}
    for directive in ";".join(policies).split(";"):
        words = directive.lower().split()
        if words:
            directives.setdefault(words[0], words[1:])
    if not policies:
        add("medium", "csp-missing", "No enforced Content-Security-Policy.")
    else:
        scripts = directives.get("script-src", directives.get("default-src"))
        if scripts is None:
            add("medium", "csp-no-script-rule", "CSP does not limit where scripts come from.")
        elif "'unsafe-inline'" in scripts and not any(
                s.startswith(("'nonce-", "'sha256-", "'sha384-", "'sha512-")) for s in scripts):
            add("medium", "csp-unsafe-inline", "CSP allows inline scripts.")
    frame = " ".join(values.get("x-frame-options", [])).upper()
    if "frame-ancestors" not in directives and frame not in ("DENY", "SAMEORIGIN"):
        add("medium", "framing-allowed", "Other sites can show this page inside a frame.")

    if "nosniff" not in " ".join(values.get("x-content-type-options", [])).lower():
        add("low", "nosniff-missing", "Browsers may guess file types.")
    if "referrer-policy" not in values:
        add("low", "referrer-policy-missing", "No explicit Referrer-Policy.")
    for name in ("server", "x-powered-by"):
        if re.search(r"\d+\.\d+", " ".join(values.get(name, []))):
            add("low", "version-exposed", f"The {name} header shows a software version.")
    if "*" in values.get("access-control-allow-origin", []):
        add("low", "cors-any-origin", "Any site can read this response. Fine only for public data.")

    for cookie in values.get("set-cookie", []):
        pair, *attributes = cookie.split(";")
        flags = {a.strip().partition("=")[0].lower() for a in attributes}
        missing = [f for f in ("Secure", "HttpOnly", "SameSite") if f.lower() not in flags]
        if missing:
            name = pair.partition("=")[0].strip() if "=" in pair else "(unnamed)"
            add("medium", "cookie-flags", f"Cookie {name} lacks {', '.join(missing)}.")
    return {"headers_read": len(headers), "findings": out if headers else []}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="file with the response headers")
    args = parser.parse_args(argv)
    try:
        text = Path(args.file).read_text(encoding="utf-8", errors="replace")
    except OSError as error:
        print(f"Could not read the headers: {error}", file=sys.stderr)
        return 2
    result = review(text)
    if not result["headers_read"]:
        print("No HTTP headers found in the file.", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
