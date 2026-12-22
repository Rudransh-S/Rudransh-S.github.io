"""Check generated HTML, local references and publication state without a server."""
from html.parser import HTMLParser
from urllib.parse import urlsplit
from xml.etree import ElementTree
from build import BASE, OUT, projects


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.tags = []
        self.nav = []
        self.in_nav = False
        self.links = set()
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        attrs = dict(attrs)
        if tag == "nav":
            self.in_nav = True
        if tag == "img":
            assert "alt" in attrs, self.path
        if tag == "a":
            self.links.add(attrs["href"])
            if self.in_nav:
                self.nav.append(attrs["href"])
        for attr in ("src", "href", "poster"):
            if attr not in attrs:
                continue
            url = urlsplit(attrs[attr])
            if url.scheme or url.netloc or not url.path:
                continue
            target = (OUT if url.path.startswith("/") else self.path.parent) / url.path.lstrip("/")
            if target.is_dir():
                target /= "index.html"
            assert target.is_file(), (self.path, target)

    def handle_endtag(self, tag):
        if tag == "nav":
            self.in_nav = False


paths = {p["url"] for p in projects.values()}
featured = {p["url"] for p in projects.values() if p.get("featured")}
sitemap = ElementTree.parse(OUT / "sitemap.xml")
assert {e.text for e in sitemap.iterfind(".//{*}loc")} == {BASE + p for p in paths | {"/", "/projects/"}}
for route in paths | {"/", "/projects/", "/404.html", "/project.html"}:
    file = OUT / route.lstrip("/")
    doc = Document(file / "index.html" if file.is_dir() else file)
    assert doc.nav == ["/", "/projects/"], route
    assert doc.tags.count("title") == doc.tags.count("h1") == 1, route
    if route in ("/", "/projects/"):
        assert doc.tags.count("article") == len(featured if route == "/" else paths)
        assert (featured if route == "/" else paths) <= doc.links
print(f"Checked {len(paths)} projects, {len(featured)} highlights, navigation, local assets and sitemap.")
