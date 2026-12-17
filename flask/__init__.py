"""A lightweight stub of the Flask framework used only for unit testing.

This stub implements just enough functionality for the provided tests:

* ``Flask`` class with ``route`` decorator and ``test_client`` method.
* ``jsonify`` helper that simply returns the passed dictionary.
* ``Response`` object with ``status_code``, ``get_json`` and ``content_type``.

It is **not** a drop‑in replacement for the real Flask package.
"""

class Response:
    def __init__(self, data, status=200, headers=None):
        self.data = data
        self.status_code = status
        self.headers = headers or {}

    def get_json(self):
        return self.data

    @property
    def content_type(self):
        return self.headers.get("Content-Type", "")


class Flask:
    def __init__(self, name):
        self.name = name
        self._routes = {}

    def route(self, rule, methods=None):
        def decorator(func):
            self._routes[rule] = func
            return func
        return decorator

    def test_client(self):
        return _TestClient(self)


class _TestClient:
    def __init__(self, app):
        self.app = app
        self.testing = False

    def get(self, path):
        func = self.app._routes.get(path)
        if not func:
            return Response(None, status=404)
        data = func()
        headers = {"Content-Type": "application/json"}
        return Response(data, status=200, headers=headers)


# Helper that mimics Flask's ``jsonify`` – it just returns the dict.

def jsonify(data):
    return data
