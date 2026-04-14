from __future__ import annotations

import html
import os
import re
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

import markdown
from jinja2 import Template


ROOT = Path("/home/cwmin/Dropbox/llm_wiki")
WIKI_DIR = ROOT / "wiki"
OUTPUT_DIR = ROOT / "wiki_html"
ASSETS_DIR = OUTPUT_DIR / "assets"


PAGE_TEMPLATE = Template(
    """<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{{ page.title }} · LLM Wiki</title>
    <meta name="description" content="{{ page.description }}">
    <link rel="stylesheet" href="{{ root_prefix }}assets/site.css">
    <script defer src="{{ root_prefix }}assets/site.js"></script>
  </head>
  <body>
    <div class="site-shell">
      <aside class="left-sidebar" data-sidebar>
        <div class="brand-row">
          <a class="brand" href="{{ root_prefix }}index.html">LLM Wiki</a>
          <button class="mobile-nav-toggle" type="button" data-nav-toggle>Menu</button>
        </div>
        <p class="brand-subtitle">Quartz-like static view over the local markdown wiki.</p>
        <label class="search-label" for="nav-filter">Explore</label>
        <input id="nav-filter" class="nav-filter" type="search" placeholder="Filter pages" data-nav-filter>
        <nav class="tree-nav">
          {{ nav_html }}
        </nav>
      </aside>

      <main class="main-pane">
        <header class="page-header">
          <div class="breadcrumbs">{{ breadcrumb_html }}</div>
          <h1>{{ page.title }}</h1>
          {% if page.section %}
          <p class="page-kicker">{{ page.section }}</p>
          {% endif %}
        </header>

        <article class="content">
          {{ page.content_html }}
        </article>

        {% if backlinks %}
        <section class="backlinks">
          <h2>Linked Mentions</h2>
          <ul>
            {% for link in backlinks %}
            <li><a href="{{ link.href }}">{{ link.title }}</a></li>
            {% endfor %}
          </ul>
        </section>
        {% endif %}
      </main>

      <aside class="right-sidebar">
        <section class="toc-card">
          <h2>On This Page</h2>
          {% if page.toc_html %}
          {{ page.toc_html }}
          {% else %}
          <p class="muted">No headings on this page.</p>
          {% endif %}
        </section>
      </aside>
    </div>
  </body>
</html>
"""
)


SITE_CSS = """
:root {
  --bg: #f7f4ed;
  --panel: rgba(255, 255, 255, 0.78);
  --panel-solid: #fffdf8;
  --line: #dfd7c8;
  --text: #1f1e1a;
  --muted: #706a5f;
  --accent: #0e6b5c;
  --accent-soft: rgba(14, 107, 92, 0.1);
  --heading: #172018;
  --shadow: 0 18px 45px rgba(38, 30, 18, 0.08);
  --code-bg: #f0ebe1;
}

* { box-sizing: border-box; }

html { scroll-behavior: smooth; }

body {
  margin: 0;
  color: var(--text);
  background:
    radial-gradient(circle at top left, rgba(204, 141, 67, 0.12), transparent 34%),
    radial-gradient(circle at right 10%, rgba(39, 101, 83, 0.1), transparent 28%),
    linear-gradient(180deg, #fbf8f2 0%, var(--bg) 100%);
  font-family: "Source Serif 4", Georgia, "Times New Roman", serif;
}

a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }

.site-shell {
  min-height: 100vh;
  display: grid;
  grid-template-columns: 18rem minmax(0, 1fr) 16rem;
  gap: 1.25rem;
  padding: 1.25rem;
}

.left-sidebar,
.right-sidebar,
.main-pane {
  min-width: 0;
}

.left-sidebar,
.toc-card,
.main-pane {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 22px;
  box-shadow: var(--shadow);
  backdrop-filter: blur(12px);
}

.left-sidebar {
  position: sticky;
  top: 1.25rem;
  align-self: start;
  max-height: calc(100vh - 2.5rem);
  overflow: auto;
  padding: 1.1rem 1rem 1.2rem;
}

.main-pane {
  padding: 2.1rem 2.4rem 2.6rem;
}

.right-sidebar {
  position: sticky;
  top: 1.25rem;
  align-self: start;
}

.toc-card {
  padding: 1rem 1rem 1.15rem;
}

.brand-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.75rem;
}

.brand {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--heading);
}

.brand-subtitle,
.muted,
.page-kicker,
.breadcrumbs {
  color: var(--muted);
}

.brand-subtitle {
  margin: 0.5rem 0 1rem;
  font-size: 0.95rem;
  line-height: 1.45;
}

.search-label {
  display: block;
  margin-bottom: 0.45rem;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--muted);
}

.nav-filter {
  width: 100%;
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 0.7rem 0.8rem;
  background: rgba(255,255,255,0.72);
  font: inherit;
}

.tree-nav { margin-top: 1rem; }
.tree-nav ul {
  list-style: none;
  margin: 0;
  padding-left: 0.95rem;
}

.tree-nav > ul { padding-left: 0; }

.tree-folder {
  margin-top: 0.8rem;
  color: var(--heading);
  font-weight: 700;
  font-size: 0.88rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.tree-file {
  display: block;
  padding: 0.34rem 0.45rem;
  margin: 0.1rem 0;
  border-radius: 10px;
  color: var(--text);
  font-size: 0.98rem;
  line-height: 1.35;
}

.tree-file:hover {
  background: var(--accent-soft);
  text-decoration: none;
}

.tree-file.current {
  background: linear-gradient(90deg, var(--accent-soft), rgba(14, 107, 92, 0.02));
  color: var(--heading);
  font-weight: 700;
}

.page-header h1 {
  margin: 0.35rem 0 0.4rem;
  color: var(--heading);
  font-size: clamp(2rem, 3vw, 2.8rem);
  line-height: 1.08;
  text-wrap: balance;
}

.breadcrumbs {
  font-size: 0.95rem;
}

.breadcrumbs a {
  color: var(--muted);
}

.page-kicker {
  margin: 0 0 1.5rem;
  font-size: 1rem;
}

.content {
  font-size: 1.06rem;
  line-height: 1.78;
}

.content h2,
.content h3,
.content h4 {
  color: var(--heading);
  margin-top: 2rem;
  margin-bottom: 0.7rem;
  scroll-margin-top: 1rem;
}

.content h2 { font-size: 1.55rem; }
.content h3 { font-size: 1.26rem; }
.content p { margin: 0.85rem 0; }

.content ul,
.content ol {
  padding-left: 1.35rem;
  margin: 0.8rem 0 1rem;
}

.content li { margin: 0.32rem 0; }

.content code {
  background: var(--code-bg);
  border: 1px solid rgba(91, 81, 65, 0.09);
  border-radius: 7px;
  padding: 0.14rem 0.38rem;
  font-size: 0.92em;
  font-family: "JetBrains Mono", "SFMono-Regular", Consolas, monospace;
}

.content pre {
  background: #1f231f;
  color: #f7f4ed;
  border-radius: 16px;
  padding: 1rem 1.1rem;
  overflow: auto;
}

.content pre code {
  background: transparent;
  border: 0;
  color: inherit;
  padding: 0;
}

.content blockquote {
  margin: 1rem 0;
  padding: 0.2rem 1rem;
  border-left: 4px solid rgba(14, 107, 92, 0.35);
  background: rgba(255,255,255,0.34);
  border-radius: 0 12px 12px 0;
}

.content table {
  width: 100%;
  border-collapse: collapse;
  margin: 1rem 0 1.25rem;
  font-size: 0.95rem;
}

.content th,
.content td {
  border: 1px solid var(--line);
  padding: 0.6rem 0.7rem;
  text-align: left;
  vertical-align: top;
}

.content th {
  background: rgba(14, 107, 92, 0.06);
}

.toc-card h2,
.backlinks h2 {
  margin: 0 0 0.7rem;
  font-size: 1rem;
  color: var(--heading);
}

.toc-card ul {
  list-style: none;
  margin: 0;
  padding-left: 0.85rem;
}

.toc-card > ul,
.toc-card > div > ul {
  padding-left: 0;
}

.toc-card li {
  margin: 0.35rem 0;
  font-size: 0.92rem;
  line-height: 1.35;
}

.backlinks {
  margin-top: 2.4rem;
  padding-top: 1.3rem;
  border-top: 1px solid var(--line);
}

.mobile-nav-toggle {
  display: none;
  border: 1px solid var(--line);
  background: var(--panel-solid);
  border-radius: 999px;
  padding: 0.45rem 0.8rem;
  font: inherit;
}

.is-hidden {
  display: none !important;
}

@media (max-width: 1100px) {
  .site-shell {
    grid-template-columns: 16rem minmax(0, 1fr);
  }

  .right-sidebar {
    display: none;
  }
}

@media (max-width: 860px) {
  .site-shell {
    grid-template-columns: 1fr;
    padding: 0.8rem;
  }

  .left-sidebar {
    position: static;
    max-height: none;
    display: none;
  }

  .left-sidebar.open {
    display: block;
  }

  .mobile-nav-toggle {
    display: inline-flex;
  }

  .main-pane {
    padding: 1.3rem 1rem 1.8rem;
  }
}
"""


SITE_JS = """
document.addEventListener("DOMContentLoaded", () => {
  const filterInput = document.querySelector("[data-nav-filter]");
  if (filterInput) {
    filterInput.addEventListener("input", () => {
      const q = filterInput.value.trim().toLowerCase();
      document.querySelectorAll(".tree-file").forEach((link) => {
        const match = link.textContent.toLowerCase().includes(q);
        link.classList.toggle("is-hidden", !match);
      });
    });
  }

  const toggle = document.querySelector("[data-nav-toggle]");
  const sidebar = document.querySelector("[data-sidebar]");
  if (toggle && sidebar) {
    toggle.addEventListener("click", () => {
      sidebar.classList.toggle("open");
    });
  }
});
"""


@dataclass
class Page:
    source_path: Path
    route: str
    url_path: str
    title: str
    description: str
    section: str
    markdown_text: str
    content_html: str
    toc_html: str


def discover_markdown_pages() -> List[Path]:
    return sorted(WIKI_DIR.rglob("*.md"))


def slugify(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9\\s-]", "", text)
    text = re.sub(r"[\\s-]+", "-", text)
    return text or "section"


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def first_paragraph(markdown_text: str) -> str:
    for block in markdown_text.split("\n\n"):
        stripped = block.strip()
        if not stripped or stripped.startswith("#"):
            continue
        return " ".join(stripped.split())
    return "Local wiki page"


def extract_title(markdown_text: str, source_path: Path) -> str:
    for line in markdown_text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return source_path.stem.replace("-", " ").replace("_", " ")


def rewrite_markdown_links(markdown_text: str, source_path: Path) -> str:
    def replace(match: re.Match[str]) -> str:
        label = match.group(1)
        target = match.group(2).strip()
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return match.group(0)
        if target.endswith(".md"):
            resolved = (source_path.parent / target).resolve()
            try:
                rel_to_wiki = resolved.relative_to(WIKI_DIR.resolve())
            except ValueError:
                return match.group(0)
            new_target = os.path.relpath(
                (Path(source_path.relative_to(WIKI_DIR)).parent / rel_to_wiki).with_suffix(".html"),
                Path(source_path.relative_to(WIKI_DIR)).parent,
            )
            return f"[{label}]({new_target})"
        return match.group(0)

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", replace, markdown_text)


def markdown_to_html(markdown_text: str) -> tuple[str, str]:
    md = markdown.Markdown(
        extensions=["extra", "toc", "sane_lists", "fenced_code"],
        extension_configs={"toc": {"permalink": False}},
        output_format="html5",
    )
    html_content = md.convert(markdown_text)
    toc_html = md.toc
    return html_content, toc_html


def build_pages() -> List[Page]:
    pages: List[Page] = []
    for source_path in discover_markdown_pages():
        raw_markdown = read_text(source_path)
        rewritten = rewrite_markdown_links(raw_markdown, source_path)
        content_html, toc_html = markdown_to_html(rewritten)
        content_html = re.sub(r"^<h1[^>]*>.*?</h1>\s*", "", content_html, count=1, flags=re.S)
        route = str(source_path.relative_to(WIKI_DIR))
        page = Page(
            source_path=source_path,
            route=route,
            url_path=str(Path(route).with_suffix(".html")),
            title=extract_title(raw_markdown, source_path),
            description=first_paragraph(raw_markdown),
            section=source_path.parent.name.capitalize() if source_path.parent != WIKI_DIR else "Home",
            markdown_text=raw_markdown,
            content_html=content_html,
            toc_html=toc_html,
        )
        pages.append(page)
    return pages


def resolve_md_link(source_page: Page, target: str) -> str | None:
    if not target.endswith(".md") or target.startswith(("http://", "https://", "mailto:", "#")):
        return None
    resolved = (source_page.source_path.parent / target).resolve()
    try:
        return str(resolved.relative_to(WIKI_DIR.resolve()))
    except ValueError:
        return None


def build_backlinks(pages: List[Page]) -> Dict[str, List[str]]:
    backlinks: Dict[str, List[str]] = {page.route: [] for page in pages}
    page_by_route = {page.route: page for page in pages}

    for page in pages:
        for _, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", page.markdown_text):
            route = resolve_md_link(page, target)
            if route and route in page_by_route and page.route not in backlinks[route]:
                backlinks[route].append(page.route)

    return backlinks


def href_between(from_url: str, to_url: str) -> str:
    return os.path.relpath(to_url, start=str(Path(from_url).parent))


def build_breadcrumb_html(page: Page) -> str:
    parts = Path(page.url_path).parts
    if len(parts) == 1:
        return '<a href="index.html">Home</a>'

    crumbs = [('<a href="%s">Home</a>' % href_between(page.url_path, "index.html"))]
    for part in parts[:-1]:
        crumbs.append(html.escape(part.replace("-", " ").replace("_", " ").title()))
    crumbs.append(html.escape(page.title))
    return " / ".join(crumbs)


def build_nav_html(current_page: Page, pages: List[Page]) -> str:
    grouped: Dict[str, List[Page]] = {}
    for page in pages:
        key = page.source_path.parent.relative_to(WIKI_DIR).as_posix()
        grouped.setdefault(key, []).append(page)

    bits = ["<ul>"]
    root_pages = grouped.pop(".", [])
    for page in root_pages:
        css = "tree-file"
        if page.route == current_page.route:
            css += " current"
        href = href_between(current_page.url_path, page.url_path)
        bits.append(
            f'<li><a class="{css}" href="{html.escape(href)}" data-page-title="{html.escape(page.title.lower())}">{html.escape(page.title)}</a></li>'
        )

    for group in sorted(grouped):
        bits.append("<li>")
        bits.append(f'<div class="tree-folder">{html.escape(group)}</div>')
        bits.append("<ul>")
        for page in grouped[group]:
            css = "tree-file"
            if page.route == current_page.route:
                css += " current"
            href = href_between(current_page.url_path, page.url_path)
            bits.append(
                f'<li><a class="{css}" href="{html.escape(href)}" data-page-title="{html.escape(page.title.lower())}">{html.escape(page.title)}</a></li>'
            )
        bits.append("</ul>")
        bits.append("</li>")
    bits.append("</ul>")
    return "".join(bits)


def render_site() -> None:
    pages = build_pages()
    backlinks = build_backlinks(pages)
    page_map = {page.route: page for page in pages}

    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    (ASSETS_DIR / "site.css").write_text(SITE_CSS.strip() + "\n", encoding="utf-8")
    (ASSETS_DIR / "site.js").write_text(SITE_JS.strip() + "\n", encoding="utf-8")

    for page in pages:
        output_path = OUTPUT_DIR / page.url_path
        output_path.parent.mkdir(parents=True, exist_ok=True)

        root_prefix = os.path.relpath(OUTPUT_DIR, start=output_path.parent)
        if root_prefix == ".":
            root_prefix = ""
        else:
            root_prefix += "/"

        backlink_entries = []
        for route in backlinks.get(page.route, []):
            other = page_map[route]
            backlink_entries.append(
                {
                    "title": other.title,
                    "href": href_between(page.url_path, other.url_path),
                }
            )

        html_output = PAGE_TEMPLATE.render(
            page=page,
            root_prefix=root_prefix,
            nav_html=build_nav_html(page, pages),
            breadcrumb_html=build_breadcrumb_html(page),
            backlinks=backlink_entries,
        )
        output_path.write_text(html_output, encoding="utf-8")


if __name__ == "__main__":
    render_site()
