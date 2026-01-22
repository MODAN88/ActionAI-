import subprocess
import time
import sys
import tempfile
from pathlib import Path
from typing import Optional
from app.models import ExecutionResult
from app.utils import get_logger

logger = get_logger(__name__)


class PythonExecutor:
    """
    Safe Python code executor using subprocess isolation.
    - Uses subprocess to isolate code execution
    - Enforces timeout to prevent infinite loops
    - Captures stdout and stderr
    - Handles exceptions gracefully
    """

    def __init__(self, timeout: float = 5.0, max_output_size: int = 1024 * 100):
        """
        Initialize the executor.

        Args:
            timeout: Execution timeout in seconds
            max_output_size: Maximum output size in bytes (default: 100KB)
        """
        self.timeout = timeout
        self.max_output_size = max_output_size

    def execute(self, code: str) -> ExecutionResult:
        """
        Execute Python code safely in an isolated subprocess.

        Args:
            code: Python code to execute

        Returns:
            ExecutionResult with success status, output, and timing info
        """
        start_time = time.time()
        logger.info(f"Executing code snippet (timeout: {self.timeout}s)")

        try:
            # Write code to temporary file for safer execution
            with tempfile.NamedTemporaryFile(
                mode="w", suffix=".py", delete=False, encoding="utf-8"
            ) as temp_file:
                temp_file.write(code)
                temp_file_path = temp_file.name

            try:
                # Execute in subprocess for isolation
                result = subprocess.run(
                    [sys.executable, temp_file_path],
                    capture_output=True,
                    timeout=self.timeout,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                )

                execution_time = time.time() - start_time
                logger.info(
                    f"Code executed successfully in {execution_time:.4f}s "
                    f"(return code: {result.returncode})"
                )

                # Truncate output if it exceeds max size
                stdout = self._truncate_output(result.stdout)
                stderr = self._truncate_output(result.stderr)

                return ExecutionResult(
                    success=result.returncode == 0,
                    stdout=stdout,
                    stderr=stderr,
                    execution_time=execution_time,
                    error_type=None if result.returncode == 0 else "RuntimeError",
                )

            finally:
                # Clean up temporary file
                Path(temp_file_path).unlink(missing_ok=True)

        except subprocess.TimeoutExpired:
            execution_time = time.time() - start_time
            logger.warning(f"Code execution timeout after {self.timeout}s")
            return ExecutionResult(
                success=False,
                stdout="",
                stderr=f"Execution timeout: Code exceeded {self.timeout}s time limit",
                execution_time=execution_time,
                error_type="TimeoutError",
            )

        except Exception as e:
            execution_time = time.time() - start_time
            error_message = str(e)
            logger.error(f"Execution failed with error: {error_message}")
            return ExecutionResult(
                success=False,
                stdout="",
                stderr=error_message,
                execution_time=execution_time,
                error_type=type(e).__name__,
            )

    def _truncate_output(self, output: str) -> str:
        """
        Truncate output if it exceeds max size.

        Args:
            output: Output string to truncate

        Returns:
            Truncated output with warning if truncated
        """
        if len(output) > self.max_output_size:
            truncated = output[: self.max_output_size]
            return (
                truncated
                + f"\n... [output truncated, exceeds {self.max_output_size} bytes]"
            )
        return output
