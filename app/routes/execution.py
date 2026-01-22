from flask import Blueprint, request, jsonify
from app.models import ExecutionRequest, HealthResponse
from app.services import PythonExecutor
from app.utils import get_logger
from datetime import datetime

logger = get_logger(__name__)
execution_bp = Blueprint("execution", __name__, url_prefix="/api")

# Initialize executor with timeout and max output size
executor = PythonExecutor(timeout=5.0, max_output_size=1024 * 100)


@execution_bp.route("/execute", methods=["POST"])
def execute_code():
    """
    Execute Python code and return stdout, stderr, and timing info.

    Expected JSON payload:
    {
        "code": "print(2+2)"
    }

    Returns:
    {
        "success": true,
        "stdout": "4",
        "stderr": "",
        "execution_time": 0.0234,
        "error_type": null
    }
    """
    try:
        # Parse JSON request
        if not request.is_json:
            logger.warning("Received non-JSON request to /execute")
            return (
                jsonify(
                    {
                        "error": "Content-Type must be application/json",
                        "success": False,
                    }
                ),
                400,
            )

        data = request.get_json()

        # Validate request structure
        if "code" not in data:
            logger.warning("Missing 'code' field in request")
            return (
                jsonify({"error": "Missing 'code' field in request body", "success": False}),
                400,
            )

        # Create and validate execution request
        exec_request = ExecutionRequest(code=data["code"])
        is_valid, error_msg = exec_request.validate()

        if not is_valid:
            logger.warning(f"Invalid request: {error_msg}")
            return jsonify({"error": error_msg, "success": False}), 400

        # Execute code
        logger.info(f"Executing code: {len(exec_request.code)} bytes")
        result = executor.execute(exec_request.code)

        return jsonify(result.to_dict()), 200

    except Exception as e:
        logger.error(f"Unexpected error in /execute endpoint: {str(e)}")
        return (
            jsonify(
                {
                    "error": "Internal server error",
                    "details": str(e),
                    "success": False,
                }
            ),
            500,
        )


@execution_bp.route("/health", methods=["GET"])
def health_check():
    """
    Health check endpoint.

    Returns:
    {
        "status": "healthy",
        "timestamp": "2026-01-22T10:30:45.123456",
        "version": "1.0.0"
    }
    """
    try:
        health = HealthResponse(
            status="healthy",
            timestamp=datetime.utcnow().isoformat(),
        )
        logger.info("Health check performed")
        return jsonify(health.to_dict()), 200

    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return (
            jsonify(
                {
                    "status": "unhealthy",
                    "timestamp": datetime.utcnow().isoformat(),
                    "error": str(e),
                }
            ),
            500,
        )
