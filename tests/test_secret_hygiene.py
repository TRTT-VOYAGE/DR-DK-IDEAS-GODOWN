"""Unit tests for the supplementary secret hygiene scanner."""
import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "security" / "scan_tracked_files.py"
SPEC = importlib.util.spec_from_file_location("secret_hygiene", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class SecretHygieneTests(unittest.TestCase):
    def test_detects_synthetic_github_token(self):
        sample = "token = '" + "ghp" + "_" + ("A" * 36) + "'"
        self.assertTrue(any(pattern.search(sample) for pattern in MODULE.PATTERNS))

    def test_detects_synthetic_private_key_header(self):
        sample = ("-----" + "BEGIN PRIVATE KEY" + "-----")
        self.assertTrue(any(pattern.search(sample) for pattern in MODULE.PATTERNS))

    def test_does_not_flag_plain_idea_text(self):
        sample = "A reader that summarizes dated primary-source news."
        self.assertFalse(any(pattern.search(sample) for pattern in MODULE.PATTERNS))

    def test_flags_credential_file_names(self):
        self.assertIn("credentials.json", MODULE.FORBIDDEN_NAMES)
        self.assertIn(".pem", MODULE.FORBIDDEN_SUFFIXES)


if __name__ == "__main__":
    unittest.main()
