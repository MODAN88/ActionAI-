from flask import Flask
from app.routes import execution_bp
from app.utils import get_logger

logger = get_logger(__name__)


def create_app() -> Flask:
    """
    Create and configure the Flask application.

    Returns:
        Configured Flask app instance
    """
    app = Flask(__name__)

    # Configuration
    app.config["JSON_SORT_KEYS"] = False

    # Register blueprints
    app.register_blueprint(execution_bp)

    logger.info("Flask app created and configured")

    @app.route("/")
    def index():
        """Root endpoint."""
        return {
            "message": "Python Execution Agent API",
            "version": "1.0.0",
            "endpoints": {
                "POST /api/execute": "Execute Python code",
                "GET /api/health": "Health check",
            },
        }

    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        return {"error": "Endpoint not found"}, 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        """Handle 405 errors."""
        return {"error": "Method not allowed"}, 405

    return app
