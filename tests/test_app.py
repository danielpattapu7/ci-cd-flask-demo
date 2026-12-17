"""Unit tests for the Flask hello‑world endpoint.

The tests use Flask's built‑in test client to make requests to the
``/hello`` route and verify the JSON response and status code.
"""

import unittest
from app import app


class HelloWorldTestCase(unittest.TestCase):
    """Test suite for the ``/hello`` endpoint."""

    def setUp(self):
        # Configure the Flask test client
        self.client = app.test_client()
        self.client.testing = True

    def test_hello_status_code(self):
        """The endpoint should return HTTP 200."""
        response = self.client.get("/hello")
        self.assertEqual(response.status_code, 200)

    def test_hello_response_json(self):
        """The response should be JSON with the expected message."""
        response = self.client.get("/hello")
        data = response.get_json()
        self.assertIsInstance(data, dict)
        self.assertIn("message", data)
        self.assertEqual(data["message"], "Hello, world!")

    def test_hello_content_type(self):
        """The Content‑Type header should be ``application/json``."""
        response = self.client.get("/hello")
        self.assertEqual(response.content_type, "application/json")


if __name__ == "__main__":
    unittest.main()
