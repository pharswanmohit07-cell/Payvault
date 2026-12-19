"""Regression tests for PayVault's required secrets and admin authentication."""

import os
from pathlib import Path
import secrets
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
KEY_NAMES = ("SECRET_KEY", "ADMIN_KEY")


def run_backend_code(code: str, overrides: dict[str, str | None]) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    for key_name in KEY_NAMES:
        env.pop(key_name, None)
    env["PYTHON_DOTENV_DISABLED"] = "1"
    env["DATABASE_URL"] = "sqlite://"
    env["ENABLE_DEMO_ACCOUNTS"] = "false"
    for name, value in overrides.items():
        if value is None:
            env.pop(name, None)
        else:
            env[name] = value
    return subprocess.run(
        [sys.executable, "-c", code],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def run_backend_import(overrides: dict[str, str | None]) -> subprocess.CompletedProcess[str]:
    return run_backend_code("import backend_main; print('import-ok')", overrides)


class RequiredSecurityConfigurationTests(unittest.TestCase):
    def test_backend_rejects_missing_empty_and_short_required_keys(self) -> None:
        for key_name in KEY_NAMES:
            other_key = "ADMIN_KEY" if key_name == "SECRET_KEY" else "SECRET_KEY"
            for label, value in (("missing", None), ("empty", ""), ("short", "x" * 31)):
                with self.subTest(key=key_name, case=label):
                    result = run_backend_import({
                        other_key: secrets.token_urlsafe(48),
                        key_name: value,
                    })
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn(key_name, result.stderr)

    def test_backend_imports_with_two_strong_keys(self) -> None:
        result = run_backend_import({
            "SECRET_KEY": secrets.token_urlsafe(48),
            "ADMIN_KEY": secrets.token_urlsafe(48),
        })
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("import-ok", result.stdout)

    def test_demo_account_flag_cannot_enable_preset_accounts(self) -> None:
        result = run_backend_import({
            "SECRET_KEY": secrets.token_urlsafe(48),
            "ADMIN_KEY": secrets.token_urlsafe(48),
            "ENABLE_DEMO_ACCOUNTS": "true",
        })
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ENABLE_DEMO_ACCOUNTS=false", result.stderr)

    def test_wrong_admin_key_is_rejected_without_disclosing_configured_key(self) -> None:
        code = """
import os
from fastapi import HTTPException
import backend_main

try:
    wrong_candidate = "bad"
    backend_main.admin_list_users(admin_key=wrong_candidate, db=None)
except HTTPException as exc:
    assert exc.status_code == 403
    assert os.environ["ADMIN_KEY"] not in str(exc.detail)
    print("admin-key-rejected")
else:
    raise AssertionError("Wrong admin key was accepted")
"""
        result = run_backend_code(code, {
            "SECRET_KEY": secrets.token_urlsafe(48),
            "ADMIN_KEY": secrets.token_urlsafe(48),
        })
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("admin-key-rejected", result.stdout)


if __name__ == "__main__":
    unittest.main()
