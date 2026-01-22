import unittest
import sys
from pathlib import Path

# Add app to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.models import ExecutionRequest, ExecutionResult, HealthResponse


class TestExecutionRequest(unittest.TestCase):
    """Test ExecutionRequest model."""

    def test_valid_request(self):
        """Test valid execution request."""
        req = ExecutionRequest(code="print(2+2)")
        is_valid, error = req.validate()
        self.assertTrue(is_valid)
        self.assertIsNone(error)

    def test_empty_code(self):
        """Test empty code rejection."""
        req = ExecutionRequest(code="")
        is_valid, error = req.validate()
        self.assertFalse(is_valid)
        self.assertIsNotNone(error)

    def test_non_string_code(self):
        """Test non-string code rejection."""
        req = ExecutionRequest(code=123)  # type: ignore
        is_valid, error = req.validate()
        self.assertFalse(is_valid)


class TestExecutionResult(unittest.TestCase):
    """Test ExecutionResult model."""

    def test_result_to_dict(self):
        """Test conversion to dictionary."""
        result = ExecutionResult(
            success=True,
            stdout="output",
            stderr="",
            execution_time=0.1234,
        )
        result_dict = result.to_dict()

        self.assertEqual(result_dict["success"], True)
        self.assertEqual(result_dict["stdout"], "output")
        self.assertEqual(result_dict["stderr"], "")
        self.assertEqual(result_dict["execution_time"], 0.1234)

    def test_result_with_error(self):
        """Test result with error."""
        result = ExecutionResult(
            success=False,
            stdout="",
            stderr="NameError: x is not defined",
            execution_time=0.05,
            error_type="NameError",
        )
        result_dict = result.to_dict()

        self.assertEqual(result_dict["success"], False)
        self.assertEqual(result_dict["error_type"], "NameError")


class TestHealthResponse(unittest.TestCase):
    """Test HealthResponse model."""

    def test_health_response_to_dict(self):
        """Test health response conversion."""
        health = HealthResponse(
            status="healthy",
            timestamp="2026-01-22T10:00:00.000000",
        )
        health_dict = health.to_dict()

        self.assertEqual(health_dict["status"], "healthy")
        self.assertEqual(health_dict["version"], "1.0.0")


if __name__ == "__main__":
    unittest.main()
