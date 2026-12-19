"""Regression tests for required PayVault security configuration."""

import os
from pathlib import Path
import secrets
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
KEY_NAMES = ("SECRET_KEY", "ADMIN_KEY")


def run_backend_import(overrides: dict[str, str | None]) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    for key_name in KEY_NAMES:
        env.pop(key_name, None)
    env["PYTHON_DOTENV_DISABLED"] = "1"
    env["DATABASE_URL"] = "sqlite://"
    for name, value in overrides.items():
        if value is None:
            env.pop(name, None)
        else:
            env[name] = value
    return subprocess.run(
        [sys.executable, "-c", "import backend_main; print('import-ok')"],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


class RequiredSecurityConfigurationTests(unittest.TestCase):
    def test_backend_rejects_missing_empty_and_short_required_keys(self) -> None:
        for key_name in KEY_NAMES:
            other_key = "ADMIN_KEY" if key_name == "SECRET_KEY" else "SECRET_KEY"
            for label, value in (
                ("missing", None),
                ("empty", ""),
                ("short", "x" * 31),
            ):
                with self.subTest(key=key_name, case=label):
                    overrides = {other_key: secrets.token_urlsafe(48), key_name: value}
                    result = run_backend_import(overrides)
                    self.assertNotEqual(
                        result.returncode,
                        0,
                        f"{key_name} {label} unexpectedly allowed backend startup",
                    )
                    self.assertIn(key_name, result.stderr)

    def test_backend_imports_with_two_strong_keys(self) -> None:
        result = run_backend_import({
            "SECRET_KEY": secrets.token_urlsafe(48),
            "ADMIN_KEY": secrets.token_urlsafe(48),
        })
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("import-ok", result.stdout)


if __name__ == "__main__":
    unittest.main()
