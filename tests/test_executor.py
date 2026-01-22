import unittest
import sys
from pathlib import Path

# Add app to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.services import PythonExecutor


class TestPythonExecutor(unittest.TestCase):
    """Test PythonExecutor service."""

    def setUp(self):
        """Set up test executor."""
        self.executor = PythonExecutor(timeout=5.0)

    def test_simple_execution(self):
        """Test simple code execution."""
        result = self.executor.execute("print(2+2)")

        self.assertTrue(result.success)
        self.assertEqual(result.stdout.strip(), "4")
        self.assertEqual(result.stderr, "")

    def test_execution_with_error(self):
        """Test execution with runtime error."""
        result = self.executor.execute("x = 1 / 0")

        self.assertFalse(result.success)
        self.assertIn("ZeroDivisionError", result.stderr)
        self.assertEqual(result.error_type, "RuntimeError")

    def test_execution_with_undefined_variable(self):
        """Test execution with undefined variable."""
        result = self.executor.execute("print(undefined_var)")

        self.assertFalse(result.success)
        self.assertIn("NameError", result.stderr)

    def test_timeout_execution(self):
        """Test execution timeout."""
        executor = PythonExecutor(timeout=1.0)
        code = """
import time
time.sleep(2)
print("This should not print")
"""
        result = executor.execute(code)

        self.assertFalse(result.success)
        self.assertEqual(result.error_type, "TimeoutError")
        self.assertIn("timeout", result.stderr.lower())

    def test_output_truncation(self):
        """Test output truncation for large outputs."""
        executor = PythonExecutor(max_output_size=50)
        code = 'print("a" * 100)'
        result = executor.execute(code)

        self.assertTrue(result.success)
        self.assertIn("[output truncated", result.stdout)
        self.assertLessEqual(len(result.stdout), 200)  # Allow some overhead

    def test_execution_with_imports(self):
        """Test execution with standard library imports."""
        code = """
import json
data = {"key": "value"}
print(json.dumps(data))
"""
        result = self.executor.execute(code)

        self.assertTrue(result.success)
        self.assertIn("value", result.stdout)

    def test_execution_time_tracking(self):
        """Test execution time is tracked."""
        result = self.executor.execute("import time; time.sleep(0.1); print('done')")

        self.assertTrue(result.success)
        self.assertGreater(result.execution_time, 0.1)
        self.assertLess(result.execution_time, 1.0)


if __name__ == "__main__":
    unittest.main()
