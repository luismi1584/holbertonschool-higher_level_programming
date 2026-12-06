#!/usr/bin/python3
"""Implement a simple HTTP API server."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class SimpleAPIHandler(BaseHTTPRequestHandler):
    """Handle HTTP GET requests for the API."""

    def do_GET(self):
        """Return a response based on the requested endpoint."""
        status = 200
        content_type = "text/plain"

        if self.path == "/":
            body = "Hello, this is a simple API!"

        elif self.path == "/data":
            content_type = "application/json"
            body = json.dumps({
                "name": "John",
                "age": 30,
                "city": "New York"
            })

        elif self.path == "/status":
            body = "OK"

        elif self.path == "/info":
            content_type = "application/json"
            body = json.dumps({
                "version": "1.0",
                "description": "A simple API built with http.server"
            })

        else:
            status = 404
            body = "Endpoint not found"

        response = body.encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), SimpleAPIHandler)
    server.serve_forever()
