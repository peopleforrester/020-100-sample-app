# ABOUTME: Minimal Flask application for Demo 020-100 advanced buildspec.
# ABOUTME: Provides health-check and greeting endpoints for build verification.
from flask import Flask, jsonify


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)

    @app.route("/")
    def index():
        return jsonify({"message": "Hello from Demo 020-100!", "status": "ok"})

    @app.route("/health")
    def health():
        return jsonify({"healthy": True})

    return app


if __name__ == "__main__":
    application = create_app()
    application.run(host="0.0.0.0", port=5000)
