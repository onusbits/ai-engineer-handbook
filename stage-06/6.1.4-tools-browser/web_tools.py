"""Browser-style tool: fetch a web page and return clean text (allowed sites only).

Full browser (click, login) venumna Playwright use pannuvom; adhu later.
"""
import urllib.parse
import urllib.request
from html.parser import HTMLParser

ALLOWED_HOSTS = {"example.com", "en.wikipedia.org"}   # allowlist: vera site-a model open panna mudiyaadhu


class TextExtractor(HTMLParser):
    # HTML-lerndhu visible text mattum edukkum (script, style vendaam)
    def __init__(self):
        super().__init__()
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        self.skip += tag in ("script", "style")

    def handle_endtag(self, tag):
        self.skip -= tag in ("script", "style")

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.parts.append(data.strip())


def html_to_text(html):
    parser = TextExtractor()
    parser.feed(html)
    return " ".join(parser.parts)


def fetch_page(url):
    host = urllib.parse.urlparse(url).hostname
    if host not in ALLOWED_HOSTS:
        return {"error": f"site not allowed: {host}. Allowed: {sorted(ALLOWED_HOSTS)}"}
    request = urllib.request.Request(url, headers={"User-Agent": "hotel-assistant-lab/1.0"})
    with urllib.request.urlopen(request, timeout=10) as response:
        html = response.read().decode("utf-8", errors="ignore")
    return {"url": url, "text": html_to_text(html)[:2000]}     # 2000 chars limit: context nirambaadhu


DECLARATIONS = [{
    "type": "function",
    "name": "fetch_page",
    "description": "Open a web page from an allowed site and return its text. Allowed sites: example.com, en.wikipedia.org.",
    "parameters": {
        "type": "object",
        "properties": {"url": {"type": "string", "description": "Full URL starting with https://"}},
        "required": ["url"],
    },
}]

FUNCTIONS = {"fetch_page": fetch_page}
