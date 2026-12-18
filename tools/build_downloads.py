#!/usr/bin/env python3
"""Build the whole book as one PDF and one EPUB.

Usage:
    python3 tools/build_downloads.py

Output: build/cis137-textbook.pdf and build/cis137-textbook.epub. Copy
both to docs/cis137/ in the jor2050111.github.io repo to publish them.

Why this exists: readers without steady internet need the book offline,
and the Open Textbook Library lists only books with a portable file. The
website stays the current version, so the title page says so.

Why one script for both: the website's Markdown uses features pandoc does
not know (admonitions, snippets, Mermaid fences, links between files).
This script rewrites those once and hands the same text to both formats,
so the two files cannot drift from each other or from the chapters.

Needs pandoc, Google Chrome, and internet access for the Mermaid library
and the chapter infographics.
"""

import datetime
import html
import re
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "book"
OUT = ROOT / "build"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SITE = "https://jor2050111.github.io/cis137/"
VERSION = "1.0"
TITLE = "Artificial Intelligence Fundamentals"
MERMAID = "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"
# Chapter infographics live on the course site, where the Canvas pages load
# the same files. A line that holds only one of them is a picture.
PICTURE = re.compile(
    r"!\[([^\]]+)\]\((https://jor2050111\.github\.io/img/cis137/"
    r"([\w-]+\.png))\)$")

# Order and Part names follow the nav in zensical.toml.
PARTS = [
    ("Before You Start", ["index", "getting-started", "fluency-contract"]),
    ("Part I: Foundations of AI and Generative Tools",
     ["chapters/chapter-01", "chapters/chapter-02", "chapters/chapter-03"]),
    ("Part II: Prompt Engineering",
     ["chapters/chapter-04", "chapters/chapter-05", "chapters/chapter-06"]),
    ("Part III: AI Regulation and Ethics",
     ["chapters/chapter-07", "chapters/chapter-08", "chapters/chapter-09"]),
    ("Part IV: Selecting and Applying AI Tools",
     ["chapters/chapter-10", "chapters/chapter-11", "chapters/chapter-12"]),
    ("Reference", ["glossary", "skills-lab-rubric", "about-this-book"]),
]
FILES = [name for _, names in PARTS for name in names]

PANDOC_FROM = (
    "markdown+lists_without_preceding_blankline+fenced_divs"
    "+autolink_bare_uris-smart-citations-tex_math_dollars-raw_tex"
    "-implicit_figures-subscript-superscript-example_lists-fancy_lists"
    "-yaml_metadata_block"
)

CSS = """
@page { size: Letter; margin: 0.9in 0.9in 0.95in;
  @bottom-center { content: counter(page); font: 9pt Helvetica, Arial;
    color: #4a5a6a; } }
@page :first { @bottom-center { content: ""; } }
html { font: 10.5pt/1.5 "Helvetica Neue", Helvetica, Arial, sans-serif;
  color: #14263a; }
body { margin: 0; max-width: none; }
h1, h2, h3, h4, h5 { color: #002e5d; line-height: 1.25;
  break-after: avoid; }
h1 { font-size: 24pt; break-before: page; border-bottom: 3pt solid #ffc845;
  padding-bottom: 8pt; }
h2 { font-size: 19pt; break-before: page; }
h1 + h2 { break-before: auto; }
h3 { font-size: 15pt; margin-top: 22pt; }
h4 { font-size: 12.5pt; } h5, h6 { font-size: 11pt; }
a { color: #025a8c; }
code { font: 9pt/1.45 Menlo, Consolas, monospace; background: #f3f1ea;
  padding: 0 2pt; overflow-wrap: anywhere; }
pre { background: #f7f5ef; border: 0.75pt solid #cfc9b8; padding: 8pt 10pt;
  white-space: pre-wrap; overflow-wrap: anywhere; }
pre code { background: none; padding: 0; white-space: pre-wrap; }
table { width: 100%; border-collapse: collapse; font-size: 9.5pt;
  margin: 10pt 0; }
th, td { border: 0.75pt solid #b9c4cf; padding: 4pt 6pt; text-align: left;
  vertical-align: top; overflow-wrap: anywhere; }
th { background: #e3ecf5; } tr { break-inside: avoid; }
blockquote { margin: 8pt 0; padding: 2pt 12pt;
  border-left: 3pt solid #7c3626; background: #fbf7f1; }
.callout { border-left: 3pt solid #0374b5; background: #eff6fa;
  padding: 2pt 12pt; margin: 12pt 0; break-inside: avoid; }
.diagram { text-align: center; break-inside: avoid; margin: 12pt 0; }
.diagram img, .diagram svg { max-width: 80%; max-height: 6.2in; }
.picture { text-align: center; break-inside: avoid; margin: 12pt 0; }
.picture img { max-width: 100%; max-height: 6.2in; }
dt { font-weight: 700; color: #7c3626; margin-top: 8pt;
  break-after: avoid; } dd { margin-left: 16pt; }
hr { border: 0; border-top: 0.75pt solid #cfc9b8; margin: 18pt 0; }
#title-block-header { display: none; }
.titlepage { text-align: left; padding-top: 2.2in; }
.titlepage .t { font-size: 34pt; font-weight: 700; color: #002e5d;
  line-height: 1.1; border-bottom: 5pt solid #ffc845; padding-bottom: 14pt; }
#TOC { break-before: page; columns: 2; column-gap: 24pt;
  font-size: 8.5pt; line-height: 1.4; } #TOC ul { list-style: none; padding-left: 14pt; }
#TOC > ul { padding-left: 0; } #TOC a { text-decoration: none; }
"""


def slug(text):
    """Match the website's heading anchors so links carry over."""
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[`*]", "", text).lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.ASCII).strip()
    return re.sub(r"[\s-]+", "-", text).strip("-")


def key(name):
    return name.split("/")[-1]


class Book:
    def __init__(self, work):
        self.work = work
        self.ids = set()
        self.links = []
        self.diagrams = 0
        self.pictures = 0
        self.picture_pages = []

    def link(self, current, match):
        """Point a link between two book files at a place in this file."""
        text, target = match.group(1), match.group(2)
        if re.match(r"(https?:|mailto:)", target):
            return match.group(0)
        path, _, anchor = target.partition("#")
        if path:
            base = (BOOK / current).parent
            name = str((base / path).resolve().relative_to(BOOK))
            name = name.removesuffix(".md")
            if name not in FILES:
                sys.exit(f"{current}: link leaves the book: {target}")
        else:
            name = current
        goal = key(name) + (f"--{anchor}" if anchor else "")
        self.links.append((current, goal))
        return f"[{text}](#{goal})"

    def diagram(self, name, source):
        """Draw one Mermaid diagram as an SVG and return an image tag."""
        self.diagrams += 1
        alt = re.search(r"accDescr: (.+)", source).group(1).strip()
        page = self.work / "diagram.html"
        page.write_text(
            "<!doctype html><meta charset=utf-8><body>"
            f"<pre class=mermaid>{html.escape(source)}</pre>"
            f"<script src='{MERMAID}'></script><script>"
            "mermaid.initialize({startOnLoad:true,theme:'base',"
            "themeVariables:{primaryColor:'#e3ecf5',"
            "primaryBorderColor:'#0374b5',primaryTextColor:'#14263a',"
            "lineColor:'#14263a',fontSize:'15px',"
            "fontFamily:'Helvetica, Arial, sans-serif'},"
            "flowchart:{htmlLabels:false}});</script>",
            encoding="utf-8")
        dom = subprocess.run(
            [CHROME, "--headless", "--disable-gpu",
             "--virtual-time-budget=15000", "--dump-dom", page.as_uri()],
            capture_output=True, text=True, check=True).stdout
        found = re.search(r"<svg.*?</svg>", dom, re.S)
        if not found or "Syntax error" in dom:
            sys.exit(f"{name}: a diagram did not render")
        svg = found.group(0)
        # An <img> needs a real size, and XML rejects HTML's <br>.
        _, _, width, height = re.search(
            r'viewBox="([\d.-]+) ([\d.-]+) ([\d.]+) ([\d.]+)"',
            svg).groups()
        head = re.sub(r'\s(width|height|style)="[^"]*"', "",
                      svg[:svg.index(">")])
        svg = (f'{head} width="{width}" height="{height}"'
               + svg[svg.index(">"):].replace("<br>", "<br/>"))
        # Mermaid puts <p> inside <span> in its labels. Browsers forgive it,
        # but EPUB readers parse strictly and epubcheck calls it an error.
        svg = svg.replace("<p>", '<span style="display: block">')
        svg = svg.replace("</p>", "</span>")
        if "xmlns=" not in head:
            svg = svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"',
                              1)
        out = self.work / f"{key(name)}-diagram.svg"
        out.write_text(svg, encoding="utf-8")
        return f"::: {{.diagram}}\n![{alt}]({out})\n:::"

    def picture(self, name, alt, url, filename):
        """Save one infographic beside the book so both files carry it."""
        self.pictures += 1
        self.picture_pages.append(name)
        out = self.work / filename
        try:
            with urllib.request.urlopen(url, timeout=60) as reply:
                data = reply.read()
        except OSError as problem:
            sys.exit(f"{name}: could not fetch {url}: {problem}")
        if not data.startswith(b"\x89PNG"):
            sys.exit(f"{name}: {url} is not a PNG file")
        out.write_bytes(data)
        return f"::: {{.picture}}\n![{alt}]({out})\n:::\n"

    def convert(self, name):
        text = (BOOK / f"{name}.md").read_text(encoding="utf-8")
        # The home page repeats the contract that gets its own chapter here.
        text = re.sub(r'(?m)^--8<-- ".*"\n', "", text)
        text = re.sub(r"<!-- --8<--.*?-->\n?", "", text)
        out, lines, i = [], text.split("\n"), 0
        while i < len(lines):
            line = lines[i]
            fence = re.match(r"(\s*)(`{3,})(\w*)", line)
            if fence:
                end = next(j for j in range(i + 1, len(lines))
                           if lines[j].strip() == fence.group(2))
                block = lines[i:end + 1]
                if fence.group(3) == "mermaid":
                    out.append(self.diagram(name, "\n".join(block[1:-1])))
                else:
                    out += block
                i = end + 1
                continue
            picture = PICTURE.match(line)
            if picture:
                out.append(self.picture(name, *picture.groups()))
                i += 1
                continue
            callout = re.match(r'!!! (\w+) "(.+)"', line)
            if callout:
                body, i = [], i + 1
                while i < len(lines) and (lines[i].startswith("    ")
                                          or not lines[i].strip()):
                    body.append(lines[i][4:])
                    i += 1
                inside = self.inline(name, "\n".join(body).strip())
                out += ["::: {.callout}", f"**{callout.group(2)}**", "",
                        inside, ":::", ""]
                continue
            heading = re.match(r"(#+) (.+)", line)
            if heading:
                level, words = len(heading.group(1)), heading.group(2)
                ident = key(name) + ("" if level == 1
                                     else f"--{slug(words)}")
                base, n = ident, 0
                while ident in self.ids:
                    n += 1
                    ident = f"{base}_{n}"
                self.ids.add(ident)
                # Chrome leaves a sliver of a heading icon on the page
                # before when the heading moves to a new page.
                words = re.sub(r"\s*[\u2300-\u27bf\ufe0f"
                               r"\U0001f000-\U0001faff]+$", "", words)
                words = self.inline(name, words)
                out += ["", f"{'#' * (level + 1)} {words} {{#{ident}}}", ""]
            else:
                out.append(self.inline(name, line))
            i += 1
        return "\n".join(out)

    def inline(self, name, text):
        """Fix links, leaving anything inside inline code alone."""
        pieces = re.split(r"(`[^`\n]+`)", text)
        for n in range(0, len(pieces), 2):
            pieces[n] = re.sub(
                r"(?<!!)\[([^\]\n]*)\]\(([^)\s]+)\)",
                lambda m: self.link(name, m), pieces[n])
        joined = "".join(pieces)
        # A link whose text holds code was split above, so catch it here.
        return re.sub(
            r"(?<!!)\[((?:[^\[\]\n]|`[^`]*`)*`(?:[^\[\]\n])*)\]"
            r"\((?!#|http|mailto)([^)\s]+)\)",
            lambda m: self.link(name, m), joined)


def run(args):
    done = subprocess.run(args, capture_output=True, text=True)
    if done.returncode:
        sys.exit(done.stderr[-2000:])
    if done.stderr.strip() and args[0] == "pandoc":
        print(done.stderr.strip()[:1500])


def main():
    OUT.mkdir(exist_ok=True)
    today = datetime.date.today()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        book = Book(work)
        body = []
        for part, names in PARTS:
            body.append(f"# {part} {{#{slug(part)}}}\n")
            body += [book.convert(name) for name in names]
        missing = [(f, g) for f, g in book.links if g not in book.ids]
        if missing:
            sys.exit(f"links with no target: {missing}")
        print(f"{len(book.links)} internal links, "
              f"{book.diagrams} diagrams, {book.pictures} pictures")
        chapters = [name for _, names in PARTS for name in names
                    if "chapter-" in name]
        uneven = [name for name in chapters
                  if book.picture_pages.count(name) != 1]
        if uneven:
            sys.exit(f"chapters without exactly one infographic: {uneven}")
        source = work / "book.md"
        whole = "\n\n".join(body)
        source.write_text(whole, encoding="utf-8")
        note = (f"Version {VERSION}, built {today:%B} {today.day}, "
                f"{today.year}. AI tools change faster than any file. The "
                f"current version is always at {SITE}")
        # The scope sentences match LICENSE and the About page.
        rights = ("Copyright 2026 Jorge Vega, Phoenix College. Licensed "
                  "under CC BY-NC-SA 4.0, "
                  "https://creativecommons.org/licenses/by-nc-sa/4.0/ "
                  "The captured sample responses are quoted output from AI "
                  "models. The author does not claim them. See About This "
                  "Book.")
        common = ["pandoc", str(source), "-f", PANDOC_FROM, "--toc",
                  "--toc-depth=3", "--syntax-highlighting=none",
                  "--metadata", f"title=CIS137: {TITLE}",
                  "--metadata", "author=Jorge Vega",
                  "--metadata", "lang=en-US"]
        epub_css = work / "epub.css"
        epub_css.write_text(re.sub(r"@page.*?\} \}\n", "", CSS, flags=re.S)
                            .replace("break-before: page;", ""),
                            encoding="utf-8")
        css = work / "print.html"
        css.write_text(f"<style>{CSS}</style>", encoding="utf-8")
        front = work / "front.html"
        front.write_text(
            "<div class=titlepage><p>CIS137</p>"
            f"<p class=t>{TITLE}</p><p>Jorge Vega<br>Phoenix College</p>"
            f"<p>{html.escape(note)}</p><p>{html.escape(rights)}</p></div>",
            encoding="utf-8")
        page = work / "book.html"
        run(common + ["-t", "html5", "-s", "-H", str(css), "-B", str(front),
                      "-o", str(page)])
        # Read the rendered page, where a picture is an img element however
        # the Markdown spelled it, and a picture inside a code sample is not.
        loose = re.findall(r'<img\b[^>]*\bsrc="(https?://[^"]+)"',
                           page.read_text(encoding="utf-8"))
        if loose:
            sys.exit(f"pictures on the web were not saved into the book: "
                     f"{loose}")
        run(common + ["-t", "epub3", "--split-level=2",
                      "--css", str(epub_css),
                      "--metadata", f"rights={rights}",
                      "--metadata", "publisher=Phoenix College",
                      "--metadata", f"date={today.isoformat()}",
                      "--metadata", f"description={note}",
                      "--metadata", "accessModes=textual",
                      "--metadata", "accessModes=visual",
                      "-o", str(OUT / "cis137-textbook.epub")])
        run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
             "--generate-pdf-document-outline",
             f"--print-to-pdf={OUT / 'cis137-textbook.pdf'}", page.as_uri()])
    for name in ("cis137-textbook.pdf", "cis137-textbook.epub"):
        size = (OUT / name).stat().st_size / 1e6
        print(f"build/{name}: {size:.1f} MB")


if __name__ == "__main__":
    main()
