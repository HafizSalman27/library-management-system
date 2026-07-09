import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import student


class StudentControllerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.tmpdir.name) / "students.json"
        self.controller = student.StudentController(str(self.data_file))

    def tearDown(self) -> None:
        self.tmpdir.cleanup()

    def test_student_signup_and_login_work(self) -> None:
        with patch("builtins.input", side_effect=["202", "Alice", "pw", "CS", "A"]):
            self.controller.student_signup()

        with patch("builtins.input", side_effect=["202", "pw"]):
            logged_in = self.controller.student_login()

        self.assertIsNotNone(logged_in)
        self.assertEqual(logged_in["name"], "Alice")


if __name__ == "__main__":
    unittest.main()
