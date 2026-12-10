"""Minimal Flask application exposing a hello‑world endpoint.

The application defines a single route ``/hello`` that returns a JSON
payload ``{"message": "Hello, world!"}``.  The module can be run directly
with ``python app.py`` which will start the development server on
localhost:5000.

The code is intentionally simple to keep the focus on the CI/CD
pipeline and unit tests.
"""

from flask import Flask, jsonify

# Create a Flask application instance
app = Flask(__name__)

@app.route("/hello", methods=["GET"])
def hello():
    """Return a simple JSON greeting.

    Returns:
        Response: JSON response containing the greeting message.
    """
    return jsonify({"message": "Hello, world!"})

if __name__ == "__main__":
    # Run the app in debug mode for local development
    app.run(debug=True)
