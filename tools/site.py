#!/usr/bin/env python3
"""Add visualizers to the site and rebuild its home page. Standard library only.

  python3 tools/site.py add page.html --topic graphs --slug redundant-connection \\
      --title "Redundant Connection" --idea "One plain sentence." \\
      [--tags "union find,cycle"] [--link https://leetcode.com/problems/...] \\
      [--question question.html] [--date 2026-12-27] [--replace]
  python3 tools/site.py many list.json   add or update many at once
  python3 tools/site.py build     rebuild index.html and README.md
  python3 tools/site.py check     verify catalog and files agree
"""
import argparse, datetime, html, json, re, sys
from html.parser import HTMLParser
from pathlib import Path

SITE = "https://space-fighter.github.io/DSA-VIZUALIZER/"
ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog.json"
TOPICS = {  # folder: heading, in home page order
    "arrays": "Arrays", "strings": "Strings", "sorting": "Sorting", "searching": "Searching",
    "linked-lists": "Linked lists", "stacks-queues": "Stacks and queues", "recursion": "Recursion",
    "trees": "Trees", "heaps": "Heaps", "graphs": "Graphs", "union-find": "Union find",
    "dynamic-programming": "Dynamic programming", "greedy": "Greedy",
    "bit-manipulation": "Bits and number theory", "math": "Math", "misc": "Everything else",
}
BAR = ('<!--site-bar--><style>html{padding-top:40px!important}label,select{max-width:100%;min-width:0}'
       '@media(max-width:480px){label:has(select){flex-wrap:wrap}}</style>'
       '<a href="../../" style="position:absolute;z-index:99;top:0;left:0;width:100%;height:40px;box-sizing:border-box;'
       'padding:10px max(16px,env(safe-area-inset-left));font:600 14px/20px system-ui,sans-serif;color:#a8dbf3;'
       'background:#17202a;text-decoration:none">&larr; DSA Viz</a><!--/site-bar-->')
# Browser tab icon: the "man technologist" emoji, on every page of the site
ICON = ("<link rel=\"icon\" href=\"data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>"
        "<text x='50' y='78' font-size='80' text-anchor='middle'>%F0%9F%91%A8%E2%80%8D%F0%9F%92%BB</text></svg>\">")
VOID = set("area base br col embed hr img input link meta source track wbr".split())


class Finder(HTMLParser):
    """Finds the character range inside the element with a given id."""
    def __init__(self, text, want):
        super().__init__(convert_charrefs=False)
        self.want, self.tag, self.depth, self.start, self.end = want, None, 0, None, None
        self.lines = [0]
        for m in re.finditer("\n", text):
            self.lines.append(m.end())
        self.feed(text)

    def at(self):
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def handle_starttag(self, tag, attrs):
        if self.start is None:
            if dict(attrs).get("id") == self.want and tag not in VOID:
                self.tag, self.depth, self.start = tag, 1, self.at() + len(self.get_starttag_text())
        elif self.end is None and tag == self.tag:
            self.depth += 1

    def handle_endtag(self, tag):
        if self.start is not None and self.end is None and tag == self.tag:
            self.depth -= 1
            if not self.depth:
                self.end = self.at()


def with_icon(page):
    page = re.sub(r'<link rel="icon" href="data:[^"]*">\n?', "", page)
    return re.sub(r"(</title>)", lambda m: m[1] + "\n" + ICON, page, count=1)


def load():
    return json.loads(CATALOG.read_text("utf8")) if CATALOG.exists() else []


def add(a):
    if a.topic not in TOPICS:
        sys.exit(f"Unknown topic {a.topic!r}. Use one of: {', '.join(TOPICS)}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.slug):
        sys.exit("The slug must be lowercase words joined by hyphens.")
    if a.link and not a.link.startswith("https://"):
        sys.exit("The link must start with https://")
    items = load()
    old = next((x for x in items if x["slug"] == a.slug), None)
    if old and not a.replace:
        sys.exit(f"{a.slug} already exists. Pick a new slug, or pass --replace to update it.")
    page = Path(a.page).read_text("utf8")
    q = Finder(page, a.question_id)
    if a.question:
        if q.end is None:
            sys.exit(f"No element with id={a.question_id!r} to put the question in.")
        page = page[:q.start] + "\n" + Path(a.question).read_text("utf8") + "\n" + page[q.end:]
    elif q.end is not None:
        sys.exit("This page has a Question tab. Pass --question with the problem restated in our own words.")
    page = re.sub(r"<!--site-bar-->.*?<!--/site-bar-->", "", page, flags=re.S)
    page, n = re.subn(r"(<body[^>]*>)", lambda m: m[1] + BAR, page, count=1)
    if not n:
        sys.exit("The page has no <body> tag.")
    if old:
        items.remove(old)
        if old["topic"] != a.topic:
            (ROOT / old["topic"] / a.slug / "index.html").unlink(missing_ok=True)
    out = ROOT / a.topic / a.slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, "utf8")
    items.append({"slug": a.slug, "topic": a.topic, "title": a.title, "idea": a.idea,
                  "tags": [t.strip() for t in a.tags.split(",") if t.strip()], "link": a.link,
                  "date": a.date or (old or {}).get("date") or datetime.date.today().isoformat()})
    items.sort(key=lambda x: (list(TOPICS).index(x["topic"]), x["title"].lower()))
    CATALOG.write_text(json.dumps(items, indent=1, ensure_ascii=False) + "\n", "utf8")
    build()
    print(f"Added {out.relative_to(ROOT)}")


def many(a):
    global build
    real, build = build, lambda: None
    for x in json.loads(Path(a.file).read_text("utf8")):
        add(argparse.Namespace(**{"tags": "", "link": "", "question": "", "date": "", "question_id": "question", "replace": True, **x}))
    build = real
    build()


def layout():
    """The home page groups, in the order of the notes: tools/notes.txt.
    # page   ## toggle   ### toggle inside it   #### one more level   --- a gap   and one slug per line.
    --- some text   puts the text on top of the box that follows.
    end closes the innermost toggle, end all goes back to the page."""
    items = {x["slug"]: x for x in load()}
    pages, used = [], set()
    marks = {"## ": "h3", "### ": "h4", "#### ": "h5"}
    for ln in (ROOT / "tools" / "notes.txt").read_text("utf8").splitlines():
        ln = ln.strip()
        head = ln.split(" ")[0] + " "
        if head == "# ":
            pages.append((ln[2:], []))
        elif head in marks:
            pages[-1][1].append((marks[head], ln[len(head):]))
        elif ln in ("---", "end", "end all"):
            pages[-1][1].append(({"---": "gap"}.get(ln, ln), ""))
        elif ln.startswith("--- "):
            pages[-1][1].append(("gap", ln[4:]))
        elif ln in items:
            pages[-1][1].append(("item", items[ln]))
            used.add(ln)
    rest = [x for x in items.values() if x["slug"] not in used]
    if rest:
        pages.append(("More visualizers", []))
        for k, name in TOPICS.items():
            xs = [x for x in rest if x["topic"] == k]
            if xs:
                pages[-1][1].append(("h3", name))
                pages[-1][1].extend(("item", x) for x in xs)
    return [(re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"), name, rows)
            for name, rows in pages if any(k == "item" for k, _ in rows)]


def build():
    items, e = load(), html.escape
    pages = layout()
    body = []

    def li(x, path):
        s = " ".join([x["title"], x["idea"], *x["tags"], *path]).lower()
        return (f'<li data-s="{e(s)}"><a class="t" href="{x["topic"]}/{x["slug"]}/">{e(x["title"])}</a><p>{e(x["idea"])}</p>'
                f'<div class="m">{"".join(f"<span>{e(t)}</span>" for t in x["tags"])}'
                + (f'<a href="{e(x["link"])}" rel="noopener">Original problem<i class="vh"> for {e(x["title"])}</i></a>' if x["link"] else "")
                + "</div></li>")

    def toggle(rows, path, key, depth):
        """Rows to nested toggles. Problems between two gaps in the notes share a box."""
        parts, n, i, lst, gap, label = [[]], 0, 0, [], False, ""

        def add(text):
            nonlocal gap, label
            if gap and parts[-1]:
                parts.append([])
            gap = False
            if label:
                parts[-1].append(f'<p class="bl">{e(label)}</p>')
                label = ""
            parts[-1].append(text)

        def flush():
            if lst:
                add("<ul>" + "".join(lst) + "</ul>")
                lst.clear()
        while i < len(rows):
            kind, x = rows[i]
            i += 1
            if kind == "item":
                lst.append(li(x, path))
                n += 1
            elif kind == "gap":
                flush()
                gap, label = True, x
            elif kind[0] == "h":
                flush()
                j, open_ = i, 1
                while j < len(rows):
                    k2 = rows[j][0]
                    if k2 == "end all" or k2[0] == "h" and k2 <= kind:
                        break
                    if k2[0] == "h":
                        open_ += 1
                    if k2 == "end":
                        open_ -= 1
                        if not open_:
                            break
                    j += 1
                sub, late = rows[i:j], False
                while sub and sub[-1][0] == "gap":  # a gap before the next heading belongs outside
                    sub.pop()
                    late = True
                kk = key + "/" + re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")
                inner, m = toggle(sub, [*path, x], kk, depth + 1)
                if m:
                    n += m
                    add(f'<details class="tg" data-k="{e(kk)}"><summary><h{depth}>{e(x)}</h{depth}><small>{m}</small></summary><div class="in">{inner}</div></details>')
                gap = gap or late
                i = j
        flush()
        if len(parts) == 1:
            return "".join(parts[0]), n
        return "".join(f'<div class="{"box" if any(t.startswith("<ul>") for t in q) else "seg"}">{"".join(q)}</div>' for q in parts), n
    for k, name, rows in pages:
        inner, n = toggle(rows, [name], k, 3)
        body.append(f'<details class="pg tg" id="{k}" data-k="{k}"><summary><h2>{e(name)}</h2><small>{n}</small></summary><div class="in">{inner}</div></details>')
    nav = "".join(f'<a href="#{k}">{e(name)}</a>' for k, name, _ in pages)
    page = (ROOT / "tools" / "home.html").read_text("utf8")
    for key, val in {"NAV": nav, "BODY": "\n".join(body), "COUNT": str(len(items))}.items():
        page = page.replace("{{" + key + "}}", val)
    (ROOT / "index.html").write_text(with_icon(page), "utf8")
    for x in items:
        f = ROOT / x["topic"] / x["slug"] / "index.html"
        old = f.read_text("utf8")
        if with_icon(old) != old:
            f.write_text(with_icon(old), "utf8")
    md = ["# DSA Viz", "",
          "Step through data structure and algorithm solutions one line at a time.", "",
          f"**Open the site: {SITE}**", "",
          f"{len(items)} visualizers, grouped like my notes and searchable by problem, topic or technique.", ""]
    for k, name, rows in pages:
        md += [f"## {name}", ""]
        for kind, x in rows:
            if kind[0] == "h":
                md += ["", "#" * int(kind[1]) + " " + x, ""]
            elif kind == "gap":
                md += ["", f"**{x}**" if x else "<br>", ""]
            elif kind == "item":
                md.append(f'- [{x["title"]}]({SITE}{x["topic"]}/{x["slug"]}/): {x["idea"]}')
        md.append("")
    md += ["## Adding one", "", "```", "python3 tools/site.py add page.html --topic graphs --slug my-problem \\",
           '  --title "My Problem" --idea "One plain sentence."', "```", "",
           "Then put its slug in `tools/notes.txt`, under the group it belongs to, and run `python3 tools/site.py build`.", "",
           "## The skill", "",
           "[`skills/dsa-code-stepper/SKILL.md`](skills/dsa-code-stepper/SKILL.md) holds the full instructions for making these pages. Give it to any AI coding agent to build a new visualizer in the same style.", "",
           "`index.html` and this file are generated from `catalog.json` and `tools/notes.txt`; do not edit them by hand.", ""]
    (ROOT / "README.md").write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(md)), "utf8")


def check():
    want = {f'{x["topic"]}/{x["slug"]}/index.html' for x in load()}
    have = {p.relative_to(ROOT).as_posix() for p in ROOT.glob("*/*/index.html")}
    if want != have:
        sys.exit(f"Missing files: {sorted(want - have)}\nNot in catalog: {sorted(have - want)}")
    placed = {ln.strip() for ln in (ROOT / "tools/notes.txt").read_text().splitlines()}
    lost = sorted(x["slug"] for x in load() if x["slug"] not in placed)
    if lost:
        sys.exit(f"Give these a place in a chapter of tools/notes.txt: {lost}")
    print(f"{len(want)} visualizers, all present")


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
s = p.add_subparsers(dest="cmd", required=True)
n = s.add_parser("add")
n.add_argument("page")
for f in ("topic", "slug", "title", "idea"):
    n.add_argument("--" + f, required=True)
for f in ("tags", "link", "question", "date"):
    n.add_argument("--" + f, default="")
n.add_argument("--question-id", default="question")
n.add_argument("--replace", action="store_true")
s.add_parser("build"); s.add_parser("check"); s.add_parser("many").add_argument("file")
a = p.parse_args()
{"add": lambda: add(a), "many": lambda: many(a), "build": build, "check": check}[a.cmd]()
