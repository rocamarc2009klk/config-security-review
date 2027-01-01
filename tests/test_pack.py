import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def load(skill, script):
    spec = importlib.util.spec_from_file_location(script, SKILLS / skill / "scripts" / f"{script}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


logs = load("log-triage", "log_summary")
mail = load("phishing-analysis", "inspect_eml")
http = load("http-headers-review", "check_headers")
iocs = load("../packs/blue-team-pack/skills/ioc-extractor", "extract_iocs")
PACKS = sorted((ROOT / "packs").iterdir())


class StructureTests(unittest.TestCase):
    def test_every_skill_is_valid(self):
        self.assertEqual(len(list(SKILLS.iterdir())), 11)
        self.assertEqual(len(PACKS), 5)
        folders = list(SKILLS.iterdir())
        for pack in PACKS:
            found = list((pack / "skills").iterdir())
            self.assertTrue(10 <= len(found) <= 12)
            folders += found
        self.assertEqual(len({f.name for f in folders}), len(folders))
        for folder in folders:
            with self.subTest(folder.name):
                text = (folder / "SKILL.md").read_text()
                front = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---\n", text)
                self.assertIsNotNone(front)
                self.assertEqual(front.group(1), folder.name)
                self.assertLessEqual(len(front.group(2)), 1024)
                self.assertNotIn(": ", front.group(2))  # Would break the YAML header.
                for script in re.findall(r"<skill-folder>/(\S+\.py)", text):
                    self.assertTrue((folder / script).is_file())

    def test_readmes_list_every_skill(self):
        for name in ("README.md", "README.es.md"):
            text = (ROOT / name).read_text()
            for folder in SKILLS.iterdir():
                self.assertIn(f"`{folder.name}`", text)

    def test_manifests_match(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        self.assertEqual(plugin["name"], market["plugins"][0]["name"])
        self.assertEqual({p["name"] for p in market["plugins"][1:]}, {p.name for p in PACKS})
        for entry in market["plugins"]:
            manifest = json.loads((ROOT / entry["source"] / ".claude-plugin/plugin.json").read_text())
            self.assertEqual(manifest["name"], entry["name"])
        self.assertIn(f"## {plugin['version']}", (ROOT / "CHANGELOG.md").read_text())


class LogTests(unittest.TestCase):
    fail = "Jan  1 10:00:00 srv sshd[1]: Failed password for invalid user admin from 203.0.113.5 port 22 ssh2"
    ok = "Jan  1 10:01:00 srv sshd[1]: Accepted password for root from 203.0.113.5 port 22 ssh2"

    def test_success_after_failures(self):
        result = logs.summarise([self.fail] * 5 + [self.ok])["ssh"]
        self.assertEqual(result["failed"], 5)
        self.assertEqual(result["success_after_failures"][0]["user"], "root")

    def test_normal_login_is_not_flagged(self):
        self.assertEqual(logs.summarise([self.fail, self.ok])["ssh"]["success_after_failures"], [])
        self.assertEqual(logs.summarise([self.ok] + [self.fail] * 9)["ssh"]["success_after_failures"], [])

    def test_web_probes(self):
        line = '203.0.113.9 - - [01/Jan/2027:10:00:00 +0000] "GET {} HTTP/1.1" {} 12 "-" "x"'
        result = logs.summarise([line.format("/%252e%252e/etc/passwd", 404), line.format("/.env", 200),
                                 line.format("/index.html", 200), "garbage"])
        self.assertEqual(result["web"]["probe_count"], 2)
        self.assertEqual(result["web"]["probes"][0]["target"], "/.env")
        self.assertEqual(result["unparsed_lines"], 1)


class MailTests(unittest.TestCase):
    def test_suspicious_message(self):
        raw = (b"From: Bank <help@bank.example>\r\nReply-To: a@evil.test\r\nSubject: Urgent\r\n"
               b"Authentication-Results: mx.example; spf=fail; dkim=none; dmarc=fail\r\n"
               b"MIME-Version: 1.0\r\nContent-Type: multipart/mixed; boundary=b\r\n\r\n--b\r\n"
               b"Content-Type: text/html\r\n\r\n<a href='https://evil.test/x'>www.bank.example</a>\r\n"
               b"--b\r\nContent-Type: application/octet-stream\r\n"
               b"Content-Disposition: attachment; filename=\"bill.pdf.exe\"\r\n\r\nabc\r\n--b--\r\n")
        result = mail.inspect(raw)
        self.assertEqual(len(result["signs"]), 5)
        self.assertTrue(result["links"][0]["mismatch"])
        self.assertNotIn("https://", json.dumps(result))

    def test_ordinary_message(self):
        raw = (b"From: a@shop.example\r\nReply-To: b@mail.shop.example\r\nContent-Type: text/html\r\n\r\n"
               b"<a href='https://www.shop.example/a'>shop.example</a>")
        self.assertEqual(mail.inspect(raw)["signs"], [])


class IndicatorTests(unittest.TestCase):
    def test_extracts_and_defangs(self):
        text = ("Seen at hxxps://evil[.]example/a.php?x=1, from 8[.]8[.]8[.]8 and 10.0.0.5. "
                "See cve-2024-12345, payload.exe and bad-site.test. Hash " + "a" * 64)
        result = iocs.extract(text)
        self.assertEqual(result["urls"], ["hxxps://evil[.]example/a[.]php?x=1"])
        self.assertEqual(result["domains"], ["evil[.]example", "bad-site[.]test"])
        self.assertEqual(result["public_ips"], ["8[.]8[.]8[.]8"])
        self.assertEqual(result["non_public_ips"], ["10[.]0[.]0[.]5"])
        self.assertEqual(result["cves"], ["CVE-2024-12345"])
        self.assertEqual(result["sha256"], ["a" * 64])
        self.assertEqual(result["md5"], [])

    def test_ordinary_text(self):
        result = iocs.extract("Version 1.2.3.4.5 and 999.1.1.1 in notes.txt. Write to ana@mail.example.")
        for key in ("urls", "domains", "public_ips", "non_public_ips"):
            self.assertEqual(result[key], [])


class HeaderTests(unittest.TestCase):
    def rules(self, text):
        return {f["rule"] for f in http.review(text)["findings"]}

    def test_strong_headers(self):
        self.assertEqual(self.rules(
            "HTTP/2 200\nStrict-Transport-Security: max-age=31536000\n"
            "Content-Security-Policy: default-src 'self'; frame-ancestors 'none'\n"
            "X-Content-Type-Options: nosniff\nReferrer-Policy: no-referrer\n"
            "Set-Cookie: id=x; Secure; HttpOnly; SameSite=Lax\n"), set())

    def test_weak_headers_hide_cookie_value(self):
        text = ("HTTP/1.1 200 OK\nServer: nginx/1.18.0\nAccess-Control-Allow-Origin: *\n"
                "Content-Security-Policy: script-src 'self' 'unsafe-inline'\nSet-Cookie: id=topsecret\n")
        self.assertEqual(self.rules(text), {
            "hsts-missing", "csp-unsafe-inline", "framing-allowed", "nosniff-missing",
            "referrer-policy-missing", "version-exposed", "cors-any-origin", "cookie-flags"})
        self.assertNotIn("topsecret", json.dumps(http.review(text)))

    def test_only_last_response_counts(self):
        text = "HTTP/1.1 301 Moved\nX-Powered-By: PHP/5.1\n\nHTTP/2 200\nReferrer-Policy: no-referrer\n"
        self.assertEqual(http.review(text)["headers_read"], 1)
        self.assertNotIn("version-exposed", self.rules(text))


if __name__ == "__main__":
    unittest.main()
