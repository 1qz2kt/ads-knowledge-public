"""Test helpers: load tools by file path (tools/select.py must not shadow stdlib select)
and serve fixtures over a local http.server thread. No network is used."""
import http.server  # noqa: F401  (import stdlib select/selectors before anything else)
import importlib.util
import os
import sqlite3
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(HERE), "tools")
FIX = os.path.join(HERE, "fixtures")


def load_tool(name):
    """Import tools/<name>.py under the alias tool_<name>."""
    alias = "tool_" + name
    if alias in sys.modules:
        return sys.modules[alias]
    spec = importlib.util.spec_from_file_location(alias, os.path.join(TOOLS, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[alias] = mod
    spec.loader.exec_module(mod)
    return mod


def read_fixture(name):
    with open(os.path.join(FIX, name), "rb") as fh:
        return fh.read()


class State:
    def __init__(self):
        self.pages = {}  # path -> dict(body, type, etag)
        self.log = []  # (path, status, conditional)
        self.active = {}
        self.max_active = 0
        self.lock = threading.Lock()


class Handler(http.server.BaseHTTPRequestHandler):
    state = None

    def log_message(self, *a):
        pass

    def do_GET(self):
        st = self.state
        with st.lock:
            st.active[self.client_address[0]] = st.active.get(self.client_address[0], 0) + 1
            st.max_active = max(st.max_active, st.active[self.client_address[0]])
        time.sleep(0.02)
        try:
            self._serve(st)
        finally:
            with st.lock:
                st.active[self.client_address[0]] -= 1

    def _serve(self, st):
        path = self.path.split("?")[0]
        cond = bool(self.headers.get("If-None-Match") or self.headers.get("If-Modified-Since"))
        if path == "/robots.txt":
            return self._send(200, b"User-agent: *\nDisallow: /private/\n", "text/plain", path, cond)
        if path == "/redir":
            self.send_response(301)
            self.send_header("Location", "/page2.html")
            self.send_header("Content-Length", "0")
            self.end_headers()
            st.log.append((path, 301, cond))
            return
        page = st.pages.get(path)
        if page is None:
            return self._send(404, b"not found", "text/plain", path, cond)
        if cond and self.headers.get("If-None-Match") == page["etag"]:
            self.send_response(304)
            self.send_header("ETag", page["etag"])
            self.end_headers()
            st.log.append((path, 304, cond))
            return
        self._send(200, page["body"], page["type"], path, cond, etag=page["etag"])

    def _send(self, code, body, ctype, path, cond, etag=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        if etag:
            self.send_header("ETag", etag)
            self.send_header("Last-Modified", "Wed, 01 Jan 2026 00:00:00 GMT")
        self.end_headers()
        self.wfile.write(body)
        self.state.log.append((path, code, cond))


class FixtureServer:
    def __init__(self):
        self.state = State()
        handler = type("H", (Handler,), {"state": self.state})
        self.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    def __enter__(self):
        self.thread.start()
        self.base = "http://127.0.0.1:%d" % self.httpd.server_address[1]
        return self

    def __exit__(self, *a):
        self.httpd.shutdown()
        self.httpd.server_close()

    def put(self, path, body, ctype="text/html; charset=utf-8", etag=None):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.state.pages[path] = {"body": body, "type": ctype, "etag": etag or '"%x"' % hash(body)}


def make_pdf_bytes():
    import fitz
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((72, 72), "Quarterly report: the budget cap is 250 dollars per day.")
    page.insert_text((72, 100), "Approval is required before any increase.")
    data = doc.tobytes()
    doc.close()
    return data


def make_corpus(path, texts):
    """Build a corpus.sqlite directly from {url: text} (no network)."""
    crawl = load_tool("crawl")
    kit = sys.modules["kitlib"]
    con = sqlite3.connect(path)
    con.executescript(crawl.SCHEMA)
    run = con.execute("insert into runs(started, finished) values('t','t')").lastrowid
    for url, text in texts.items():
        text = kit.norm_text(text)
        con.execute("insert into pages(url,final_url,status,title,chars,is_stub,run_id,content_hash) values(?,?,?,?,?,0,?,?)",
                    (url, url, 200, url, len(text), run, kit.content_hash(text)))
        crawl.store_text(con, url, text)
    con.commit()
    con.close()
