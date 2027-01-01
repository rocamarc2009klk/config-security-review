---
name: http-headers-review
description: Reviews a website's HTTP response headers and cookies for missing protections such as HSTS, Content-Security-Policy and Secure cookies, and suggests safe values. Use when someone asks about security headers, cookie flags or a poor header scan score.
---

# HTTP headers review

Explain which browser protections a site is missing and how to add them without breaking it.

## Steps

1. Ask the user for the response headers of a site they run. They can get them with:

   ```
   curl -sSI https://example.com
   ```

   Ask them to remove cookie values before sharing. If the site rejects HEAD requests, use `curl -sS -D - -o /dev/null https://example.com`.
2. Save the headers to a file and run:

   ```
   python3 <skill-folder>/scripts/check_headers.py <headers.txt>
   ```

   It reads only that file, makes no requests and never prints cookie values.
3. Ask what the page does, because a login page needs stricter settings than a public image.
4. Give fixes for the server or framework they use.

## Order of fixes

1. **Cookies:** session cookies need `Secure`, `HttpOnly` and a `SameSite` value. Cookies that page scripts must read cannot use `HttpOnly`.
2. **Simple headers:** `X-Content-Type-Options: nosniff` and `Referrer-Policy: strict-origin-when-cross-origin`.
3. **HSTS:** start with a short `max-age`, such as 300, and raise it after checking that everything works over HTTPS. Add `includeSubDomains` only when every subdomain supports HTTPS. Warn that `preload` is hard to undo.
4. **CSP:** start with `Content-Security-Policy-Report-Only`, review what would be blocked, then enforce it. Avoid `unsafe-inline` for scripts, and prefer nonces or hashes.

## Rules

- Missing headers are weaknesses, not proof that a site can be hacked. Say so.
- Do not recommend `X-XSS-Protection`. Browsers have dropped it.
- Headers can differ between pages. Say which page was reviewed.
