import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "config-security-review" / "scripts"))
import check  # noqa: E402


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def rules(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return {r["rule"] for r in check.scan(self.root)}

    def test_bad_dockerfile(self):
        text = "FROM python\nENV API_KEY=abc\nADD https://example.com/a /a\nRUN curl https://example.com/i | sh\n"
        self.assertEqual(self.rules("Dockerfile", text), {
            "docker-unpinned-image", "docker-secret-in-image", "docker-add-url",
            "docker-pipe-to-shell", "docker-runs-as-root"})

    def test_good_multistage_dockerfile(self):
        text = "FROM registry.local:5000/python:3.12 AS base\nFROM base\nUSER app\n"
        self.assertEqual(self.rules("Dockerfile", text), set())

    def test_user_does_not_carry_between_stages(self):
        text = "FROM python:3.12 AS a\nUSER app\nFROM python:3.12\n"
        self.assertEqual(self.rules("Dockerfile", text), {"docker-runs-as-root"})

    def test_bad_compose(self):
        text = ("services:\n  db:\n    privileged: true\n    network_mode: host\n    ports:\n"
                "      - \"5432:5432\"\n    volumes:\n      - /var/run/docker.sock:/var/run/docker.sock\n")
        self.assertEqual(self.rules("docker-compose.yml", text), {
            "compose-privileged", "compose-host-network", "compose-public-database",
            "compose-docker-socket"})

    def test_local_database_port_is_fine(self):
        self.assertEqual(self.rules("compose.yaml", "ports:\n  - \"127.0.0.1:5432:5432\"\n"), set())

    def test_bad_workflow(self):
        text = ("on: pull_request_target\npermissions: write-all\njobs:\n  a:\n    steps:\n"
                "      - uses: someone/tool@v1\n      - uses: actions/checkout@v4\n        with:\n"
                "          ref: ${{ github.event.pull_request.head.sha }}\n      - run: |\n"
                "          echo \"${{ github.event.pull_request.title }}\"\n")
        self.assertEqual(self.rules(".github/workflows/ci.yml", text), {
            "actions-write-all", "actions-unpinned", "actions-untrusted-checkout",
            "actions-script-injection"})

    def test_title_in_env_is_fine(self):
        text = ("jobs:\n  a:\n    steps:\n      - run: echo \"$TITLE\"\n        env:\n"
                "          TITLE: ${{ github.event.issue.title }}\n")
        self.assertEqual(self.rules(".github/workflows/ci.yml", text), set())

    def test_nginx(self):
        self.assertEqual(self.rules("nginx/site.conf", "autoindex on;\nssl_protocols TLSv1 TLSv1.2;\n"),
                         {"nginx-directory-listing", "nginx-old-tls"})

    def test_modern_tls_is_fine(self):
        self.assertEqual(self.rules("nginx.conf", "ssl_protocols TLSv1.2 TLSv1.3;\n"), set())

    def test_sshd_ignores_comments(self):
        self.assertEqual(self.rules("sshd_config", "PermitRootLogin yes\n#PasswordAuthentication yes\n"),
                         {"ssh-root-login"})

    def test_sshd_x11(self):
        self.assertEqual(self.rules("sshd_config", "X11Forwarding yes\n"), {"ssh-x11-forwarding"})
        self.assertEqual(self.rules("sshd_config", "X11Forwarding no\n"), set())

    def test_env_needs_gitignore(self):
        self.assertEqual(self.rules("app/.env", "A=1\n"), {"env-not-ignored"})
        self.assertEqual(self.rules(".gitignore", ".env\n"), set())

    def test_env_example_is_fine(self):
        self.assertEqual(self.rules(".env.example", "A=\n"), set())

    def test_secret_found_but_never_printed(self):
        secret = "AKIA" + "A" * 16  # Built here so that no key-like text is in the repo.
        self.assertEqual(self.rules("notes.txt", secret), {"secret-in-file"})
        for extra in ([], ["--json"]):
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                check.main([str(self.root), *extra])
            self.assertNotIn(secret, output.getvalue())

    def test_fail_on(self):
        self.rules("sshd_config", "PasswordAuthentication yes\n")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(check.main([str(self.root), "--fail-on", "high"]), 0)
            self.assertEqual(check.main([str(self.root), "--fail-on", "medium"]), 1)


if __name__ == "__main__":
    unittest.main()
