#!/usr/bin/env python3
"""Lint a README against the structural rules in references/readme-playbook.md.

Usage: readme_lint.py [path/to/README.md]   (default: ./README.md)
       readme_lint.py README.md --before OLD_README.md   (a rewrite: what was not carried over)
       readme_lint.py --self-test
Prints ERROR/WARN lines; exit 1 if any ERROR, else 0. Stdlib only.
"""

from __future__ import annotations

import re
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

FENCE_RE = re.compile(r"^(```|~~~)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)")
# Hero stacks write the title as <h1 align="center">; it is still the H1.
HTML_HEADING_RE = re.compile(r"^\s*<h([1-6])\b[^>]*>(.*)", re.I)
MD_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(\s*(?:<([^>]+)>|([^)\s]+))[^)]*\)")
HTML_IMAGE_RE = re.compile(r"<(img|source)\b[^>]*>", re.I)
ATTR_RE = re.compile(r"""\b(src|srcset|alt)\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
# A badge is an image served by a badge/status service - screenshots don't count.
BADGE_URL_RE = re.compile(
    r"(shields\.io|badge\.svg|badgen\.net|/badge/|codecov\.io|"
    r"coveralls\.io|img\.shields|/actions/workflows/[^)]*badge)",
    re.I,
)
# Deploy/store buttons are remote by nature, like badges; they are not hotlinked screenshots.
BUTTON_URL_RE = re.compile(r"/button\b|deploy[-_]?button|/badges?/|app-?store|play\.google", re.I)
# The logo or icon in the hero is identity, not the opening visual.
ICON_URL_RE = re.compile(r"(^|/)(icon|logo)[^/]*$", re.I)
# Text first: a table (its delimiter row) or a flow line (a blockquote with an arrow)
# is visual structure, as a diagram or a screenshot is.
TEXT_VISUAL_RE = re.compile(r"^(?=.*\|)[ \t|:-]*-{3,}[ \t|:-]*$|^[ \t]*>.*→", re.M)
ALERT_RE = re.compile(r"^\s*>\s*\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]", re.I)
GITHUB_HOST_RE = re.compile(r"(^|\.)(github\.com|githubusercontent\.com)$", re.I)
PLACEHOLDER_ANGLE_RE = re.compile(
    r"<[a-z][a-z0-9-]*(?:-[a-z0-9]+)+>|<(?:placeholder|your-[a-z-]+)>", re.I
)
LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+?)\)")
HREF_RE = re.compile(r"""<a\b[^>]*\bhref\s*=\s*["']([^"']+)["']""", re.I)  # hero nav rows, captions
BAD_LINK_TEXT_RE = re.compile(r"\[\s*(?:click\s+here|here|this\s+link)\s*\]", re.I)
HYPE_RE = re.compile(
    r"\b(blazing(?:ly)?[- ]fast|revolutionary|game[- ]chang\w+|world[- ]class|"
    r"cutting[- ]edge|next[- ]generation|ultimate)\b",
    re.I,
)
TOKEN_RE = re.compile(r"\{\{[A-Z_]+\}\}")
TODO_RE = re.compile(r"\b(TODO|FIXME|XXX)\b")
# Lines that are structure, not a prose paragraph: headings, lists, tables, quotes, HTML, images.
NON_PROSE_RE = re.compile(r"^\s*(#|[-*+]\s|\d+[.)]\s|\||>|<|!\[|\[!?\[|\[[^\]]+\]:\s)")

MAX_BADGES = 5
MAX_INTRO_WORDS = 160
# Half of the 30 most-starred CLI READMEs reach a pasteable command within ~260 words.
MAX_WORDS_BEFORE_COMMAND = 300
MAX_PARAGRAPH_WORDS = 80
MAX_ALERTS = 2  # GitHub's own guidance: one or two per page


def prose_words(ln: str) -> int:
    """Words a visitor reads: link text counts; URLs, images and HTML tags do not."""
    ln = MD_IMAGE_RE.sub("", ln)
    ln = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", ln)
    ln = re.sub(r"https?://\S+", " ", ln)
    return len(re.findall(r"\w[\w'-]*", re.sub(r"<[^>]+>", " ", ln)))


def find_images(body: str) -> list[tuple[int, str, str | None, str, bool]]:
    """(line, kind, alt, url, linked) per image; kind is md/img/source, alt None = no attribute."""
    found = []
    for m in MD_IMAGE_RE.finditer(body):
        linked = body[max(0, m.start() - 1) : m.start()] == "["
        url = m.group(2) or m.group(3)
        found.append((body.count("\n", 0, m.start()) + 1, "md", m.group(1), url, linked))
    for m in HTML_IMAGE_RE.finditer(body):  # tags may span lines, so scan the whole text
        attrs = {k.lower(): a or b for k, a, b in ATTR_RE.findall(m.group(0))}
        url = attrs.get("src") or attrs.get("srcset", "").split(" ")[0]
        if url:
            kind = m.group(1).lower()
            before = body[max(0, m.start() - 300) : m.start()]  # the tag just ahead, if any
            linked = bool(re.search(r"<a\b[^>]*>\s*$", before, re.I))
            line_no = body.count("\n", 0, m.start()) + 1
            found.append((line_no, kind, attrs.get("alt"), url, linked))
    return found


def is_remote(url: str) -> bool:
    return bool(re.match(r"(?:https?:)?//", url))


def local_target(readme: Path, target: str) -> Path | None:
    """Where a relative link/image points on disk; None when it cannot be checked here."""
    if re.match(r"(?:[a-z][a-z0-9+.-]*:|#|<|\.\./|//)", target, re.I):
        return None  # external, anchor, or repo-relative-up (../../issues style)
    target = unquote(re.split(r"[?#]", target)[0])
    if not target:
        return None
    if target.startswith("/"):  # GitHub resolves a leading slash from the repository root
        root = next((p for p in readme.resolve().parents if (p / ".git").exists()), None)
        return root / target.lstrip("/") if root else None
    return readme.parent / target


def lint(path: Path) -> tuple[list[str], list[str]]:
    raw = path.read_bytes()
    errors: list[str] = []
    warns: list[str] = []
    if len(raw) > 500 * 1024:
        errors.append(
            f"file is {len(raw) // 1024} KiB - GitHub truncates rendered READMEs above 500 KiB"
        )
    lines = raw.decode("utf-8", errors="replace").splitlines()

    # Pass 1: headings and fences (~~~ or ``` of any length; info strings allowed).
    fenced = False
    has_diagram = False
    first_fence = 0
    headings: list[tuple[int, int, str]] = []  # (line_no, level, text)
    fence_at: set[int] = set()
    for i, ln in enumerate(lines, 1):
        if FENCE_RE.match(ln.lstrip()):
            if not fenced:
                first_fence = first_fence or i
                has_diagram = has_diagram or "mermaid" in ln.lower()
            fenced = not fenced
            fence_at.add(i)
            continue
        if fenced:
            fence_at.add(i)
            continue
        m = HEADING_RE.match(ln)
        if m:
            headings.append((i, len(m.group(1)), m.group(2).strip()))
            continue
        m = HTML_HEADING_RE.match(ln)
        if m:
            headings.append((i, int(m.group(1)), re.sub(r"<[^>]+>", "", m.group(2)).strip()))
    h1s = [h for h in headings if h[1] == 1]
    if not h1s:
        errors.append("no H1 - start with `# ProjectName`")
    elif len(h1s) > 1:
        errors.append(
            f"{len(h1s)} H1 headings (lines {', '.join(str(h[0]) for h in h1s)}) - use exactly one"
        )
    if headings and headings[0][1] != 1:
        errors.append(f"first heading (line {headings[0][0]}) is not the H1")

    # The top block runs from the first line to the first section heading.
    top_end = next((h[0] for h in headings if h[1] >= 2), len(lines) + 1)

    # Images, markdown or HTML, outside code fences.
    body = "\n".join("" if i in fence_at else ln for i, ln in enumerate(lines, 1))
    images = find_images(body)
    checked: set[tuple[int, str]] = set()
    badge_count = 0
    shown: list[tuple[int, str]] = []  # content images, in page order
    has_visual = (
        has_diagram
        or "github.com/user-attachments/" in body  # uploaded video
        or bool(TEXT_VISUAL_RE.search(body))
    )
    for line_no, kind, alt, url, linked in images:
        remote = is_remote(url)
        host = (urlsplit(url if "://" in url else "https:" + url).hostname or "") if remote else ""
        third_party = remote and not GITHUB_HOST_RE.search(host)
        # A badge: a known badge service, or a third-party image in the top block that is a link.
        if BADGE_URL_RE.search(url) or (linked and third_party and line_no < top_end):
            badge_count += line_no < top_end
            continue
        button = remote and BUTTON_URL_RE.search(url)
        has_visual = has_visual or not button
        if not button and not ICON_URL_RE.search(url):
            shown.append((line_no, url))
        if kind == "md" and not alt.strip():
            warns.append(f"line {line_no}: image has empty alt text - say what it shows")
        elif kind == "img" and alt is None:  # alt="" is a deliberate decorative image
            warns.append(f"line {line_no}: image has no alt attribute - say what it shows")
        if remote:
            if third_party and not button:
                warns.append(
                    f"line {line_no}: image hotlinked from {host} - commit a copy to the repo "
                    "or drop the widget (third-party hosts rot, freeze, or shut down)"
                )
            continue
        target = local_target(path, url)
        if target is not None and not target.exists():
            checked.add((line_no, url))
            errors.append(f"line {line_no}: image file missing: {url}")
    # Whole before parts: the first visual is the overview, the clip proves the quick start.
    shown.sort()
    clip_first = bool(shown) and shown[0][1].lower().endswith(".gif")
    if clip_first and any(not u.lower().endswith(".gif") for _n, u in shown[1:]):
        warns.append(
            f"line {shown[0][0]}: the page opens on a clip while an overview image comes "
            "later - lead with the big picture, put the demo after the first command"
        )
    if badge_count > MAX_BADGES:
        errors.append(
            f"{badge_count} badges in the top block - cap at {MAX_BADGES} trust badges "
            "(markdown and <img> badges both count)"
        )
    if not has_visual:
        warns.append(
            "no visual structure (flow line, table, Mermaid diagram, screenshot or demo) - "
            "prose and code alone are hard to scan; try text and Mermaid before an image"
        )

    # The first copy-pasteable command must come early: position beats total length.
    if not first_fence:
        warns.append("no code block - the quick start should be copy-pasteable")
    else:
        before = sum(prose_words(ln) for ln in lines[: first_fence - 1])
        if before > MAX_WORDS_BEFORE_COMMAND:
            warns.append(
                f"first code block comes after ~{before} words (line {first_fence}) - "
                f"move the first command within ~{MAX_WORDS_BEFORE_COMMAND}"
            )

    # Intro block length: prose words between the H1 and the first section heading.
    if h1s:
        intro_words = sum(
            prose_words(lines[i]) for i in range(h1s[0][0], top_end - 1) if i + 1 not in fence_at
        )
        if intro_words > MAX_INTRO_WORDS:
            warns.append(
                f"intro block before the first ## is ~{intro_words} words - aim under ~120"
            )

    # Scannability: a long unbroken paragraph is skipped, not read.
    para_start, para_words = 0, 0
    for i, ln in enumerate([*lines, ""], 1):
        if i in fence_at or not ln.strip() or NON_PROSE_RE.match(ln):
            if para_words > MAX_PARAGRAPH_WORDS:
                warns.append(
                    f"line {para_start}: paragraph of ~{para_words} words - "
                    "split it, or turn it into bullets or a table"
                )
            para_start, para_words = 0, 0
            continue
        para_start = para_start or i
        para_words += prose_words(ln)

    # Line-level checks (outside code fences).
    details_depth = 0
    alerts = 0
    for i, ln in enumerate(lines, 1):
        if i in fence_at:
            continue
        details_depth += ln.lower().count("<details") - ln.lower().count("</details>")
        if ALERT_RE.match(ln):
            alerts += 1
            if details_depth > 0:
                warns.append(
                    f"line {i}: alert inside <details> - alerts cannot be nested and render "
                    "as a plain blockquote there"
                )
        if BAD_LINK_TEXT_RE.search(ln):
            errors.append(
                f"line {i}: non-descriptive link text ('click here'/'here') - name the destination"
            )
        if HYPE_RE.search(ln):
            warns.append(
                f"line {i}: hype word ({HYPE_RE.search(ln).group(1)!r}) - show, don't tell"
            )
        if TOKEN_RE.search(ln):
            errors.append(f"line {i}: unfilled template token {TOKEN_RE.search(ln).group(0)}")
        if TODO_RE.search(ln):
            warns.append(f"line {i}: {TODO_RE.search(ln).group(1)} marker left in the README")
        prose = re.sub(r"`[^`]*`", "", ln)  # inline code spans may legitimately show <angle> args
        if PLACEHOLDER_ANGLE_RE.search(prose):
            warns.append(
                f"line {i}: template placeholder {PLACEHOLDER_ANGLE_RE.search(prose).group(0)} "
                "outside a code block - resolve it (allowed only for a not-yet-built project, listed in the summary)"
            )
        for href in [m.group(1) for m in LINK_RE.finditer(ln)] + HREF_RE.findall(ln):
            target = local_target(path, href)
            if target is not None and not target.exists() and (i, href) not in checked:
                errors.append(f"line {i}: relative link target missing: {href}")

    if alerts > MAX_ALERTS:
        warns.append(f"{alerts} alerts - more than {MAX_ALERTS} per README stop standing out")

    # Length and TOC.
    # What a visitor scrolls is the page with its folds closed.
    visible, depth = 0, 0
    for ln in lines:
        depth += ln.lower().count("<details")
        visible += depth == 0
        depth -= ln.lower().count("</details>")
    if visible > 400:
        has_toc = any(re.search(r"(table of contents|^contents\b)", h[2], re.I) for h in headings)
        if not has_toc:
            warns.append(
                f"README shows {visible} lines with its folds closed and has no TOC - "
                "fold long-tail detail into <details>, or add a TOC"
            )
    return errors, warns


def section_titles(text: str) -> list[str]:
    """Section headings (## and deeper) outside code fences."""
    out, fenced = [], False
    for ln in text.splitlines():
        if FENCE_RE.match(ln.lstrip()):
            fenced = not fenced
        elif not fenced and (m := HEADING_RE.match(ln)) and len(m.group(1)) >= 2:
            out.append(m.group(2).strip())
    return out


def coverage(new: Path, old: Path) -> list[str]:
    """Old sections with no counterpart in the new README: compact in place, do not evict."""

    def words(s: str) -> set[str]:
        return set(re.findall(r"[a-z0-9]{4,}", s.lower()))

    new_text = new.read_text("utf-8", errors="replace")
    have = words(new_text)
    out = []
    for title in section_titles(old.read_text("utf-8", errors="replace")):
        need = words(title)
        if need and len(need & have) / len(need) < 0.6:
            out.append(f"not carried over: section {title!r} of {old.name} - restore it compactly")
    kept = prose_total(new_text) / max(1, prose_total(old.read_text("utf-8", errors="replace")))
    if kept < 0.33:
        out.append(
            f"only ~{kept:.0%} of the old README's words remain - keep each section in "
            "compact form (gist, table, a fold for README-only detail) and list what was cut"
        )
    return out


def prose_total(text: str) -> int:
    return sum(prose_words(ln) for ln in text.splitlines())


def self_test() -> int:
    """Smallest check that fails if the rules above break."""
    good = """<h1 align="center">
  <img src="logo.svg" alt="Proj logo" width="120"><br>Proj
</h1>
<p align="center">
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-green"></a>
  <a href="https://skills.sh/o/r"><img alt="skills.sh" src="https://skills.sh/b/o/r"></a>
</p>

[![skills.sh](https://skills.sh/b/o/r)](https://skills.sh/o/r)

Proj turns CSV exports into typed records for analysts who are done with spreadsheets.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="logo.svg">
  <img src="/logo.svg" alt="Proj rendering a typed table">
</picture>

## Quick start

```bash
pip install proj
```

## How it works

```mermaid
graph LR; A-->B
```

![Proj report with totals](<my shots/report 1.png>)

> [!NOTE]
> Requires Python 3.10 or later.

[docs]: https://example.com/a/very/long/path
"""
    bad = (
        "# Proj\n\n"
        + '<img src="https://img.shields.io/badge/a-b-green">\n' * 6
        + "![](missing.png) ![shot](https://i.imgur.com/x.png)\n"
        + '<img src="also-missing.png">\n'
        + '<sub>Compiled from <a href="docs/demo/gone.json">the storyboard</a>.</sub>\n\n'
        + ("word " * 81).strip()
        + "\n\n## Usage\n\n"
        + ("filler " * 300).strip()
        + "\n\n```bash\nproj run\n```\n"
        + "<details><summary>More</summary>\n\n> [!TIP]\n> a\n\n</details>\n"
        + "> [!NOTE]\n> b\n\ntext\n\n> [!WARNING]\n> c\n"
    )
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / ".git").mkdir()
        (root / "logo.svg").write_text("<svg/>")
        (root / "LICENSE").write_text("MIT")
        (root / "my shots").mkdir()
        (root / "my shots" / "report 1.png").write_bytes(b"")
        (root / "README.md").write_text(good)
        errors, warns = lint(root / "README.md")
        assert not errors and not warns, (errors, warns)
        # A rewrite that opens on a clip and evicts a section.
        (root / "demo.gif").write_bytes(b"")
        (root / "OLD.md").write_text(good + "\n## Retrieval ladder\n\n" + "detail " * 400)
        (root / "README.md").write_text(
            good.replace("<picture>", "![Proj running](demo.gif)\n\n<picture>")
        )
        _, order = lint(root / "README.md")
        moved = coverage(root / "README.md", root / "OLD.md")
        assert not coverage(root / "OLD.md", root / "OLD.md")
        (root / "README.md").write_text(bad)
        errors, warns = lint(root / "README.md")
    out = "\n".join(errors + warns + order + moved)
    for expected in (
        "6 badges in the top block",
        "image file missing: missing.png",
        "image file missing: also-missing.png",
        "relative link target missing: docs/demo/gone.json",
        "image has empty alt text",
        "image has no alt attribute",
        "hotlinked from i.imgur.com",
        "paragraph of ~81 words",
        "first code block comes after",
        "alert inside <details>",
        "3 alerts",
        "opens on a clip",
        "not carried over: section 'Retrieval ladder'",
        "of the old README's words remain",
    ):
        assert expected in out, f"missing {expected!r} in:\n{out}"
    assert "no visual" not in out, out
    # Text first: a flow line or a table counts as the visual; prose and code alone do not.
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "README.md"
        for top, flagged in (
            ("Hook.", True),
            ("> 📂 **input** → ⚙️ **Proj** → ✅ **outcome**", False),
            ("| Case | Before | After |\n|---|---:|---:|\n| Parse | 412 ms | **96 ms** |", False),
            ("Hook.\n\n---\n\nMore.", True),  # a horizontal rule is not a table
        ):
            page.write_text(f"# Proj\n\n{top}\n\n```bash\nproj run\n```\n")
            got = any("no visual" in w for w in lint(page)[1])
            assert got is flagged, (top, got)
    print("self-test OK")
    return 0


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        return self_test()
    args = sys.argv[1:]
    before = None
    if "--before" in args:
        at = args.index("--before")
        before = Path(args[at + 1]) if at + 1 < len(args) else None
        del args[at : at + 2]
        if before is None or not before.is_file():
            print("ERROR: --before needs the old README file")
            return 1
    path = Path(args[0]) if args else Path("README.md")
    if not path.is_file():
        print(f"ERROR: {path} not found")
        return 1
    errors, warns = lint(path)
    if before:
        warns += coverage(path, before)
    for e in errors:
        print(f"ERROR: {e}")
    for w in warns:
        print(f"WARN: {w}")
    print(f"{'FAIL' if errors else 'OK'}: {len(errors)} error(s), {len(warns)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
