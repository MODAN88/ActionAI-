from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class ExecutionRequest:
    """Model for Python code execution request."""
    code: str

    def validate(self) -> tuple[bool, Optional[str]]:
        """Validate the execution request."""
        if not self.code:
            return False, "Code cannot be empty"
        if not isinstance(self.code, str):
            return False, "Code must be a string"
        return True, None


@dataclass
class ExecutionResult:
    """Model for Python code execution result."""
    success: bool
    stdout: str
    stderr: str
    execution_time: float
    error_type: Optional[str] = None

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "success": self.success,
            "stdout": self.stdout,
            "stderr": self.stderr,
            "execution_time": round(self.execution_time, 4),
            "error_type": self.error_type,
        }


@dataclass
class HealthResponse:
    """Model for health check response."""
    status: str
    timestamp: str
    version: str = "1.0.0"

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "status": self.status,
            "timestamp": self.timestamp,
            "version": self.version,
        }
