# Topic: 1.2.1 REST APIs
# Run: uv run stage-01/1.2.1-rest-apis/todo_rest.py
# Use case: a tiny todo API. The script starts the server, calls it, then stops.
# Only Python standard library, so you can see what REST really is.
import json
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

todos = [{"id": 1, "title": "Learn REST"}]  # our "database"


class Handler(BaseHTTPRequestHandler):
    def _reply(self, status: int, body: dict | list) -> None:
        data = json.dumps(body).encode()
        self.send_response(status)  # status code: 200, 201, 404 ...
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):  # GET = read data
        if self.path == "/todos":
            self._reply(200, todos)
        elif self.path.startswith("/todos/"):
            todo_id = int(self.path.split("/")[-1])
            found = [t for t in todos if t["id"] == todo_id]
            self._reply(200, found[0]) if found else self._reply(404, {"error": "not found"})
        else:
            self._reply(404, {"error": "unknown path"})

    def do_POST(self):  # POST = create data
        size = int(self.headers["Content-Length"])
        body = json.loads(self.rfile.read(size))
        todo = {"id": len(todos) + 1, "title": body["title"]}
        todos.append(todo)
        self._reply(201, todo)  # 201 = Created

    def log_message(self, *args):  # keep the console clean
        pass


def call(method: str, path: str, body: dict | None = None) -> None:
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(
        f"http://127.0.0.1:8765{path}", data=data, method=method,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req) as res:
            print(method, path, "->", res.status, json.loads(res.read()))
    except urllib.error.HTTPError as error:
        print(method, path, "->", error.code, json.loads(error.read()))


def main() -> None:
    server = HTTPServer(("127.0.0.1", 8765), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

    call("GET", "/todos")
    call("POST", "/todos", {"title": "Learn FastAPI"})
    call("GET", "/todos/2")
    call("GET", "/todos/99")
    server.shutdown()


if __name__ == "__main__":
    main()
