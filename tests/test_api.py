import unittest
import json
import sys
from pathlib import Path

# Add app to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app import create_app


class TestExecutionAPI(unittest.TestCase):
    """Test execution API endpoints."""

    def setUp(self):
        """Set up test client."""
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_root_endpoint(self):
        """Test root endpoint returns info."""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("message", data)
        self.assertIn("endpoints", data)

    def test_health_check(self):
        """Test health check endpoint."""
        response = self.client.get("/api/health")

        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["status"], "healthy")
        self.assertIn("timestamp", data)
        self.assertEqual(data["version"], "1.0.0")

    def test_execute_simple_code(self):
        """Test executing simple code."""
        response = self.client.post(
            "/api/execute",
            data=json.dumps({"code": "print(2+2)"}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertTrue(data["success"])
        self.assertEqual(data["stdout"].strip(), "4")
        self.assertEqual(data["stderr"], "")

    def test_execute_code_with_error(self):
        """Test code execution with runtime error."""
        response = self.client.post(
            "/api/execute",
            data=json.dumps({"code": "x = 1 / 0"}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertFalse(data["success"])
        self.assertIn("ZeroDivisionError", data["stderr"])

    def test_execute_missing_code_field(self):
        """Test missing code field."""
        response = self.client.post(
            "/api/execute",
            data=json.dumps({}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertFalse(data["success"])
        self.assertIn("code", data["error"].lower())

    def test_execute_empty_code(self):
        """Test empty code rejection."""
        response = self.client.post(
            "/api/execute",
            data=json.dumps({"code": ""}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertFalse(data["success"])

    def test_execute_non_json_content_type(self):
        """Test non-JSON content type rejection."""
        response = self.client.post(
            "/api/execute",
            data="not json",
            content_type="text/plain",
        )

        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertFalse(data["success"])
        self.assertIn("application/json", data["error"].lower())

    def test_execute_with_multiple_outputs(self):
        """Test code with multiple print statements."""
        code = """
print("Line 1")
print("Line 2")
print("Line 3")
"""
        response = self.client.post(
            "/api/execute",
            data=json.dumps({"code": code}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertTrue(data["success"])
        self.assertIn("Line 1", data["stdout"])
        self.assertIn("Line 2", data["stdout"])
        self.assertIn("Line 3", data["stdout"])

    def test_execute_with_stderr(self):
        """Test code that writes to stderr."""
        code = """
import sys
print("To stdout")
print("To stderr", file=sys.stderr)
"""
        response = self.client.post(
            "/api/execute",
            data=json.dumps({"code": code}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertTrue(data["success"])
        self.assertIn("To stdout", data["stdout"])
        self.assertIn("To stderr", data["stderr"])

    def test_404_endpoint(self):
        """Test 404 handling."""
        response = self.client.get("/api/nonexistent")
        self.assertEqual(response.status_code, 404)

    def test_405_method_not_allowed(self):
        """Test method not allowed."""
        response = self.client.get("/api/execute")  # GET instead of POST
        self.assertEqual(response.status_code, 405)


if __name__ == "__main__":
    unittest.main()
