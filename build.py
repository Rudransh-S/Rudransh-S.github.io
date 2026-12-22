"""Prepare Quarto sources in isolation, then refresh only managed public files."""
import datetime
import json
import re
import shutil
import subprocess
import sys
import tempfile
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs"
BASE = "https://rudransh-s.github.io"


def read(name):
    return json.loads((ROOT / "content" / (name + ".json")).read_text())


profile = read("profile")
name = esc(profile["name"])
projects = {}
for source in sorted((ROOT / "content/projects").glob("*.md")):
    text = source.read_text().strip()
    data, end = json.JSONDecoder().raw_decode(text)
    if not data.get("published", True):
        continue
    slug = data.get("slug", source.stem)
    if not re.fullmatch("[a-z0-9-]+", slug) or slug in projects:
        raise ValueError(f"Invalid or duplicate slug: {slug}")
    projects[slug] = dict(data, url=f"/projects/{slug}/", body=text[end:].strip())


def link(url, label, attrs=""):
    return f'<a href="{esc(url)}" {attrs}>{label}</a>'


def meta(*items):
    return " · ".join(esc(str(i)) for i in items if i)


def paragraphs(lines):
    return "".join(f"<p>{esc(line)}</p>" for line in lines)


def section(title, body):
    return f"<section><h2>{title}</h2>{body}</section>" if body else ""


def social():
    data = read("social")
    links = []
    if data["email"]:
        links.append(link("mailto:" + data["email"], "Email"))
    else:
        links.append('<span role="link" aria-disabled="true" title="Email address unavailable">Email</span>')
    links += [link(data[k], k) for k in ("LinkedIn", "GitHub") if data.get(k)]
    cv = data.get("cv")
    if cv and (OUT / cv.lstrip("/")).is_file():
        links.append(link(cv, "CV", 'target="_blank" rel="noopener"'))
    else:
        links.append('<span role="link" aria-disabled="true" title="CV unavailable">CV</span>')
    return '<div class="links">' + "".join(links) + "</div>"


def details(p):
    return meta(p.get("organisation"), p.get("date"), p.get("status"))


def listing(featured=False):
    key = "featured_order" if featured else "order"
    def newest_first(project):
        date = project.get("date", "").rsplit("–", 1)[-1].strip()
        year = month = 0
        if date.isdigit():
            year = int(date)
        elif date:
            parsed = datetime.datetime.strptime(date, "%B %Y")
            year, month = parsed.year, parsed.month
        return -year, -month, project.get(key, 999)

    rows = []
    for p in sorted(projects.values(), key=newest_first):
        if featured and not p.get("featured"):
            continue
        title = esc(p["title"])
        heading = "h3" if featured else "h2"
        thumb = ""
        if p.get("thumbnail"):
            thumb = link(p["url"], f'<img loading="lazy" src="{esc(p["thumbnail"])}" alt="{title}">')
        domains = "" if featured else meta(*p.get("categories", []))
        rows.append(f"""<article class="entry">{thumb}
        <div><{heading}>{link(p['url'], title)}</{heading}>
        <div class="meta">{details(p)}</div></div>
        <div><p>{esc(p['summary'])}</p><div class="domains">{domains}</div>
        {link(p['url'], 'Read more →', f'aria-label="Read more about {title}"')}</div></article>""")
    return "".join(rows)


def home():
    html = f"""<div class="intro"><div><h1>{name}</h1>
    {paragraphs(profile['intro'])}{social()}</div>
    <div class="portrait"><img src="{esc(profile['photo'])}" alt="{name}" width="720" height="922"></div></div>"""
    html += section("Research Interests", paragraphs(read("interests")))
    html += section("Selected Work", listing(True) + link("/projects/", "View all projects →"))
    edu = read("education")
    rank = edu.get("rank")
    marks = meta(edu.get("cgpa") and "CGPA: " + edu["cgpa"], rank and f"Department rank: {rank}")
    html += section("Education", f"""<h3>{esc(edu['institution'])}</h3>
    <div class="meta">{esc(edu['dates'])}</div><p>{esc(edu['degree'])}</p>{marks}""")
    updates = [f'<div class="row"><div class="meta">{esc(d)}</div><div>{esc(t)}</div></div>' for d,t in read("updates")]
    more = "<details><summary>Show more</summary>" + "".join(updates[5:]) + "</details>" if len(updates)>5 else ""
    html += section("Recent Updates", "".join(updates[:5]) + more)
    return html + section("Beyond Robotics", esc(profile.get("beyond", "")))


def media(item):
    src = esc(item["src"])
    caption = esc(item.get("caption", ""))
    if item.get("video"):
        poster = f' poster="{esc(item["poster"])}"' if item.get("poster") else ""
        content = f'<video controls playsinline{poster} preload="metadata" aria-label="{caption}" src="{src}"></video>'
    else:
        content = link(item["src"], f'<img loading="lazy" src="{src}" alt="{esc(item["alt"])}">')
    return f"<figure>{content}<figcaption>{caption}</figcaption></figure>"


def raw(html):
    return "\n\n```{=html}\n" + html + "\n```\n\n"


def article(p):
    links = "".join(link(url, esc(label)) for label,url in p.get("links", {}).items() if url)
    top = f"""<h1>{esc(p['title'])}</h1><div class="meta">{details(p)}</div>
    <p class="lead">{esc(p['summary'])}</p><div class="links">{links}</div>"""
    if p.get("cover"):
        top += media(p["cover"])
    if p.get("technologies"):
        top += f'<p class="domains">{meta(*p["technologies"])}</p>'
    gallery = section("Gallery and Demonstrations", "".join(map(media, p.get("gallery", []))))
    return raw(top) + p["body"] + raw(gallery + link("/projects/", "← Back to projects"))


def build(stage):
    shutil.copy(ROOT / "_render.yml", stage / "_quarto.yml")
    template = (ROOT / "page.html").read_text()
    routes = []

    def page(url, title, description, body, picture=profile["photo"]):
        path = url.lstrip("/") + ("index.html" if url.endswith("/") else "")
        routes.append(path)
        target = stage / Path(path).with_suffix(".qmd")
        target.parent.mkdir(parents=True, exist_ok=True)
        heading = esc(title) + " | " + name
        head = f"""<title>{heading}</title>
<meta name="description" content="{esc(description)}">
<meta property="og:title" content="{heading}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{esc(BASE + picture)}">
<meta property="og:url" content="{BASE + url}">
<link rel="canonical" href="{BASE + url}">
<link rel="icon" href="/assets/favicon.svg">
<link rel="stylesheet" href="/styles.css">"""
        if url.endswith(".html"):
            head += '<meta name="robots" content="noindex">'
        if url == "/project.html":
            head += '<meta http-equiv="refresh" content="0;url=/projects/">'
        if url == "/notes.html":
            head += '<meta http-equiv="refresh" content="0;url=/">'
        nav = ""
        for href, label in [("/", "Home"), ("/projects/", "Projects")]:
            active = url == href or (label == "Projects" and url.startswith(href))
            nav += link(href, label, 'aria-current="page"' if active else "")
        kind = "detail" if url.count("/") > 2 else ""
        start = f"""<header><div class="wrap"><div class="brand">{name}</div>
        <nav aria-label="Main">{nav}</nav></div></header><main class="wrap {kind}">"""
        end = f"</main><footer><div class='wrap'>© {datetime.date.today().year} {name}</div></footer>"
        target.write_text(raw(start) + body + raw(end))
        target.with_suffix(".head").write_text(head)

    page("/", "Robotics at IIT Delhi", profile["description"], (ROOT/"index.qmd").read_text().replace("{{home}}",raw(home())))
    page("/projects/", "Projects", "Robotics, mechanical design and electronics projects by " + profile["name"],
         (ROOT/"project.qmd").read_text().replace("{{catalogue}}",raw(listing())))
    for p in projects.values():
        page(p["url"], p["title"], p["summary"], article(p), p.get("thumbnail") or profile["photo"])
    page("/404.html", "Page not found", "This address could not be found.", "# Page not found\n\n[Home](/) or [browse projects](/projects/).")
    page("/notes.html", "Site notes", "Return to the homepage.", "# Site notes\n\n[Home](/)")
    page("/project.html", "Project archive", "The catalogue has moved.", "# Projects\n\n[Visit the catalogue](/projects/).")
    (stage / "page.html").write_text(template)
    subprocess.run(["quarto", "render"], cwd=stage, check=True)
    for path in routes:
        html = (stage/"_site"/path).read_text()
        head = (stage/path).with_suffix(".head").read_text()
        target = OUT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        # Keep only the rendered content, excluding Quarto's optional head libraries.
        body = html.split("<body>", 1)[1].split("</body>", 1)[0]
        target.write_text(template.replace("<!--metadata-->", head).replace("$body$", body.strip()))
    for old in (OUT/"projects").glob("*/index.html"):
        if str(old.relative_to(OUT)) not in routes and "<!--portfolio-->" in old.read_text():
            old.unlink()
    shutil.copy(ROOT/"styles.css", OUT)
    urls = "".join(f"<url><loc>{BASE}/{path[:-10]}</loc></url>\n" for path in routes if path.endswith("index.html"))
    (OUT/"sitemap.xml").write_text(f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    (OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")


if __name__ == "__main__":
    if sys.argv[1:] == ["--preview"]:
        # Quarto serves _site. Keep preview writes separate from the published tree.
        OUT = ROOT / "_site"
        shutil.copytree(ROOT / "docs/assets", OUT / "assets", dirs_exist_ok=True)
    with tempfile.TemporaryDirectory() as directory:
        build(Path(directory))
