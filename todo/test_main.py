import json
import os
import subprocess
import sys
import tempfile
import unittest


class TodoCliTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.file = os.path.join(self.temp.name, "tasks.json")
        self.script = os.path.join(os.path.dirname(__file__), "main.py")

    def tearDown(self):
        self.temp.cleanup()

    def run_cli(self, *args, check=True):
        return subprocess.run(
            [sys.executable, self.script, "--file", self.file, *args],
            capture_output=True,
            text=True,
            check=check,
        )

    def test_add_list_and_done(self):
        added = json.loads(self.run_cli("add", "Buy milk").stdout)
        self.assertEqual(added["title"], "Buy milk")
        self.assertFalse(added["done"])

        with open(self.file, encoding="utf-8") as file:
            self.assertEqual(len(json.load(file)), 1)

        self.assertEqual(json.loads(self.run_cli("list").stdout), [added])
        completed = json.loads(self.run_cli("done", str(added["id"])).stdout)
        self.assertTrue(completed["done"])
        self.assertTrue(json.loads(self.run_cli("list").stdout)[0]["done"])

    def test_missing_task_fails(self):
        result = self.run_cli("done", "99", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not found", result.stderr)


if __name__ == "__main__":
    unittest.main()
