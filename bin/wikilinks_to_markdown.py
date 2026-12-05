#!/usr/bin/env python3
"""Convert Obsidian wikilinks to standard Markdown links.

Each ``[[target]]``, ``[[target|text]]``, ``[[target#heading]]`` and
``![[embed]]`` in the note bodies of the vault becomes a Markdown link with a
path relative to the linking note, as Obsidian writes links when "Use
[[Wikilinks]]" is off and "New link format" is "Relative path to file".

The script resolves a target as Obsidian does: by file name or path suffix,
case-insensitively; with several matches, the exact path wins, then a file in
the linking note's folder, then the shortest path. A target that no file name
matches is looked up in the ``alias``/``aliases`` frontmatter of the notes.

The script does not change:

- frontmatter, because Obsidian properties only recognise wikilinks;
- fenced code blocks and inline code;
- any file under ``Inventory`` (a symlink to another repository);
- a link whose target it cannot resolve, unless ``--dangling`` is given.
  ``--dangling`` points such a link at a new note at the vault root, where
  Obsidian creates it. ``--keep TARGET`` leaves that target as a wikilink,
  for example an Inventory card alias when the ``Inventory`` mount is absent.

Usage:
    python3 bin/wikilinks_to_markdown.py [--write] [--dangling] [--keep TARGET ...] [VAULT]

Without ``--write`` the script only reports what it would change.
"""

from __future__ import annotations

import argparse
import os
import posixpath
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import yaml

SKIP_DIRS = {".git", ".obsidian", ".claude", ".github", "node_modules", "quartz-build"}
READ_ONLY_DIRS = {"Inventory"}
WIKILINK_RE = re.compile(r"(?P<embed>!?)\[\[(?P<body>[^\[\]\n]+?)\]\]")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)+?\1")
# Characters that a Markdown link destination must not hold raw.
ENCODE = {" ": "%20", "(": "%28", ")": "%29", "<": "%3C", ">": "%3E", "[": "%5B", "]": "%5D", "%": "%25"}


def encode_path(path: str) -> str:
    """Percent-encode the characters that break a Markdown link destination.

    Args:
        path: A POSIX path, optionally with an anchor.

    Returns:
        The encoded path. Letters outside ASCII stay as they are, as in Obsidian.

    Example:
        >>> encode_path("../Pasta (dry).md")
        '../Pasta%20%28dry%29.md'
    """
    return "".join(ENCODE.get(ch, ch) for ch in path)


def escape_text(text: str) -> str:
    """Escape square brackets in link text.

    Example:
        >>> escape_text("a [b]")
        'a \\\\[b\\\\]'
    """
    return text.replace("[", r"\[").replace("]", r"\]")


@dataclass
class Vault:
    """The files of a vault, indexed for link resolution."""

    root: Path
    files: list[str] = field(default_factory=list)
    by_name: dict[str, list[str]] = field(default_factory=lambda: defaultdict(list))
    by_alias: dict[str, list[str]] = field(default_factory=lambda: defaultdict(list))

    @classmethod
    def load(cls, root: Path) -> "Vault":
        """Index every file of the vault, symlinked folders included."""
        vault = cls(root=root)
        for dirpath, dirnames, filenames in os.walk(root, followlinks=True):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            for name in filenames:
                rel = Path(dirpath, name).relative_to(root).as_posix()
                vault.files.append(rel)
                key = name[:-3] if name.endswith(".md") else name
                vault.by_name[key.lower()].append(rel)
                if name.endswith(".md"):
                    for alias in read_aliases(Path(dirpath, name)):
                        vault.by_alias[alias.lower()].append(rel)
        return vault

    def resolve(self, target: str, source: str) -> str | None:
        """Return the vault path that ``target`` names from ``source``, or None."""
        if target.startswith(("./", "../")):
            joined = posixpath.normpath(posixpath.join(posixpath.dirname(source), target))
            candidates = [joined, joined + ".md"]
            return next((f for f in self.files if f.lower() in {c.lower() for c in candidates}), None)
        target = target.lstrip("/")
        stem = target[:-3] if target.lower().endswith(".md") else target
        name = posixpath.basename(stem).lower()
        matches = [
            f for f in self.by_name.get(name, [])
            if strip_md(f).lower() == stem.lower() or strip_md(f).lower().endswith("/" + stem.lower())
        ]
        if not matches:
            matches = self.by_alias.get(stem.lower(), [])
        if not matches:
            return None
        return pick(matches, stem, source)


def strip_md(path: str) -> str:
    """Drop a trailing ``.md``."""
    return path[:-3] if path.endswith(".md") else path


def pick(matches: list[str], stem: str, source: str) -> str:
    """Choose among several matches as Obsidian does."""
    for f in matches:
        if strip_md(f).lower() == stem.lower():
            return f
    folder = posixpath.dirname(source)
    local = [f for f in matches if folder and f.startswith(folder + "/")]
    pool = local or matches
    return sorted(pool, key=lambda f: (f.count("/"), len(f), f))[0]


def read_aliases(path: Path) -> list[str]:
    """Read the ``alias``/``aliases`` frontmatter of a note."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    front, _ = split_frontmatter(text)
    if not front:
        return []
    try:
        data = yaml.safe_load(front.strip().strip("-")) or {}
    except yaml.YAMLError:
        return []
    if not isinstance(data, dict):
        return []
    out: list[str] = []
    for key in ("alias", "aliases"):
        value = data.get(key)
        if isinstance(value, str):
            out.extend(v.strip() for v in value.split(",") if v.strip())
        elif isinstance(value, list):
            out.extend(str(v).strip() for v in value if v)
    return out


def split_frontmatter(text: str) -> tuple[str, str]:
    """Split a note into its frontmatter block and its body."""
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            cut = text.find("\n", end + 4)
            cut = len(text) if cut == -1 else cut + 1
            return text[:cut], text[cut:]
    return "", text


@dataclass
class Report:
    """What a run changed and what it left alone."""

    converted: int = 0
    unresolved: dict[str, list[str]] = field(default_factory=lambda: defaultdict(list))
    files_changed: int = 0


def convert_link(match: re.Match, source: str, vault: Vault, report: Report, dangling: bool | set) -> str:
    """Return the Markdown form of one wikilink match."""
    embed = match.group("embed")
    body = match.group("body").replace("\\|", "|")
    target, _, text = body.partition("|")
    target, _, anchor = target.partition("#")
    target = target.strip()
    if not target:  # a link to a heading in the same note
        report.converted += 1
        label = text or anchor.lstrip("^")
        return f"{embed}[{escape_text(label)}](#{encode_path(anchor)})"
    path = vault.resolve(target, source)
    if path is None:
        report.unresolved[target].append(source)
        if not dangling or (isinstance(dangling, set) and target.lower() in dangling):
            return match.group(0)
        path = target if posixpath.splitext(target)[1] else target + ".md"
    rel = posixpath.relpath(path, posixpath.dirname(source) or ".")
    href = encode_path(rel) + (f"#{encode_path(anchor)}" if anchor else "")
    if embed:
        label = text  # an embed keeps a size such as "300" as its text
    elif text:
        label = text
    elif anchor and not anchor.startswith("^"):
        label = f"{target} > {anchor}"
    else:
        label = target
    report.converted += 1
    return f"{embed}[{escape_text(label)}]({href})"


def convert_body(body: str, source: str, vault: Vault, report: Report, dangling: bool) -> str:
    """Convert the wikilinks of a note body, outside code."""
    out: list[str] = []
    in_fence = None
    for line in body.splitlines(keepends=True):
        fence = FENCE_RE.match(line)
        if fence:
            marker = fence.group(1)
            if in_fence is None:
                in_fence = marker
            elif in_fence == marker:
                in_fence = None
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        pieces: list[str] = []
        last = 0
        for code in INLINE_CODE_RE.finditer(line):
            pieces.append(convert_text(line[last:code.start()], source, vault, report, dangling))
            pieces.append(code.group(0))
            last = code.end()
        pieces.append(convert_text(line[last:], source, vault, report, dangling))
        out.append("".join(pieces))
    return "".join(out)


def convert_text(text: str, source: str, vault: Vault, report: Report, dangling: bool) -> str:
    """Convert the wikilinks of a span of prose."""
    return WIKILINK_RE.sub(lambda m: convert_link(m, source, vault, report, dangling), text)


def main(argv: list[str] | None = None) -> int:
    """Run the conversion over a vault."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("vault", nargs="?", default=".", type=Path)
    parser.add_argument("--write", action="store_true", help="write the changes")
    parser.add_argument("--dangling", action="store_true", help="also convert links to notes that do not exist")
    parser.add_argument("--keep", action="append", default=[], metavar="TARGET", help="leave links to TARGET as wikilinks")
    args = parser.parse_args(argv)
    dangling = {k.lower() for k in args.keep} if args.dangling and args.keep else args.dangling

    root = args.vault.resolve()
    vault = Vault.load(root)
    report = Report()
    for rel in sorted(vault.files):
        if not rel.endswith(".md") or rel.split("/")[0] in READ_ONLY_DIRS:
            continue
        path = root / rel
        text = path.read_text(encoding="utf-8")
        front, body = split_frontmatter(text)
        new = front + convert_body(body, rel, vault, report, dangling)
        if new != text:
            report.files_changed += 1
            if args.write:
                path.write_text(new, encoding="utf-8")

    print(f"links converted: {report.converted} in {report.files_changed} files")
    if report.unresolved:
        print(f"targets not resolved: {len(report.unresolved)}", file=sys.stderr)
        for target, sources in sorted(report.unresolved.items()):
            print(f"  [[{target}]] <- {len(sources)}: {', '.join(sorted(set(sources))[:3])}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
