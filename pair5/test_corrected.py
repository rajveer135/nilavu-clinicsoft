import os
import unittest
from unittest.mock import patch

from corrected import patient_key


class PatientKeyTests(unittest.TestCase):

    def setUp(self):
        self.secret = "fictional-test-secret-for-pair5"
        os.environ["PATIENT_KEY_SECRET"] = self.secret

    def test_same_input_same_key(self):
        first = patient_key(
            "Test Patient", "2000-01-01", "9000000000"
        )
        second = patient_key(
            "Test Patient", "2000-01-01", "9000000000"
        )
        self.assertEqual(first, second)

    def test_normalized_input_same_key(self):
        first = patient_key(
            "Test Patient", "2000-01-01", "9000000000"
        )
        second = patient_key(
            "  TEST   PATIENT ", "2000-01-01", "900-000-0000"
        )
        self.assertEqual(first, second)

    def test_changed_input_different_key(self):
        first = patient_key(
            "Test Patient", "2000-01-01", "9000000000"
        )
        second = patient_key(
            "Test Patient", "2000-01-01", "9111111111"
        )
        self.assertNotEqual(first, second)

    def test_missing_secret_rejected(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError):
                patient_key(
                    "Test Patient", "2000-01-01", "9000000000"
                )

    def test_invalid_date_rejected(self):
        with self.assertRaises(ValueError):
            patient_key(
                "Test Patient", "invalid-date", "9000000000"
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
