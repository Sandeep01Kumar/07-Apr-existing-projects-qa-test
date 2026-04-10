"""Flask application replacing the Node.js HTTP server (server.js).

This module implements a minimal Flask web server that provides exact behavioral
parity with the original Node.js server: it responds to every HTTP request on
127.0.0.1:3000 with HTTP 200, Content-Type: text/plain, and body 'Hello, World!\n'.
"""

from flask import Flask, Response

# Create the Flask application instance.
app = Flask(__name__)


@app.route('/', defaults={'path': ''}, methods=[
    'GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'OPTIONS', 'HEAD'
])
@app.route('/<path:path>', methods=[
    'GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'OPTIONS', 'HEAD'
])
def catch_all(path):
    """Handle every incoming request regardless of URL path or HTTP method.

    This catch-all route replicates the behavior of the original Node.js
    http.createServer callback, which responds identically to all requests
    with a plain-text 'Hello, World!' message.

    Args:
        path: The URL path captured by the route converter. This parameter
              is accepted but intentionally unused, matching the original
              server's behavior of ignoring the request path entirely.

    Returns:
        A Flask Response with status 200, content type 'text/plain',
        and body 'Hello, World!\n' (14 bytes including trailing newline).
    """
    return Response('Hello, World!\n', status=200, content_type='text/plain')


if __name__ == '__main__':
    # Bind to 127.0.0.1:3000, matching the original Node.js server's
    # server.listen(3000, '127.0.0.1') binding exactly.
    app.run(host='127.0.0.1', port=3000)
