#!/usr/bin/env python3
"""Write the CSS in src/ in the readable format.

src/ is for people. dist/ is for browsers: scripts/build-css.py minifies it. The format:

- One selector per line in a selector list. The "{" is on the line of the last selector.
- One declaration per line, with an indent of 2 spaces, and a space after the ":".
- The "}" is on its own line. One blank line between blocks.
- A block with one declaration only is on one line, with the braces next to it:
  ".eis-py-xl {padding-block: var(--spacing-xl) !important;}". In a selector list, the last
  selector line holds it. A block with a comment in it keeps one declaration per line.
- One-line blocks in a row have no blank line between them. A block on more lines (more
  declarations, or a selector list) has one blank line above and below it. A comment has one
  blank line above it.
- The content of an at-rule block (@media, @starting-style) has one more indent.
- Comments stay where they are. A comment on its own line stays next to the block below it.
  A comment at the end of a rule line goes above that rule. A comment at the end of a
  declaration line stays on that line.

The script changes whitespace only, so the minified result in dist/ does not change.

Usage:
  python3 scripts/format-css.py           format the hand-written CSS files in src/
  python3 scripts/format-css.py --check   exit 1 if a CSS file in src/ (generated files too) is not formatted

A generated file (first line has "GENERATED") is not written here: its generator writes the
format with format_css() of this script. --check reads it too, so a generator that writes another format fails the check.

Standard library only.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
INDENT = "  "


@dataclass
class Comment:
    text: str
    trailing: bool = False      # on the same line as the end of the item before it
    blank_before: bool = False  # a blank line was above it
    glued: bool = False         # no blank line between it and the next item


@dataclass
class Decl:
    text: str
    trailing: list[Comment] = field(default_factory=list)


@dataclass
class Block:
    prelude: str
    items: list = field(default_factory=list)
    lead: list[Comment] = field(default_factory=list)  # comments from the end of its first line


def collapse(code: str) -> str:
    """Make each run of whitespace one space, outside strings."""
    parts = re.split(r"""("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')""", code)
    for k in range(0, len(parts), 2):
        parts[k] = re.sub(r"\s+", " ", parts[k])
    return "".join(parts).strip()


class Parser:
    def __init__(self, css: str) -> None:
        self.css, self.i, self.n = css, 0, len(css)

    def parse(self, top: bool = True) -> list:
        items: list = []
        buf: list[str] = []
        depth = 0              # parentheses and brackets
        gap = ""               # whitespace since the end of the last item
        while self.i < self.n:
            c = self.css[self.i]
            if c in "\"'":
                j = self.i + 1
                while j < self.n and self.css[j] != c:
                    j += 2 if self.css[j] == "\\" else 1
                buf.append(self.css[self.i:j + 1])
                self.i = j + 1
                gap = "x"
            elif self.css.startswith("/*", self.i):
                end = self.css.find("*/", self.i + 2)
                if end < 0:
                    raise ValueError("comment without an end")
                text = self.css[self.i:end + 2]
                self.i = end + 2
                if "".join(buf).strip():
                    buf.append(text)   # a comment inside a declaration or a selector stays in it
                    continue
                buf = []
                prev = items[-1] if items else None
                trailing = prev is not None and "\n" not in gap and not isinstance(prev, Comment)
                if trailing and isinstance(prev, Block):
                    prev.lead.append(Comment(text))
                elif trailing and isinstance(prev, Decl):
                    prev.trailing.append(Comment(text, trailing=True))
                else:
                    self._glue(items, gap)
                    items.append(Comment(text, blank_before=gap.count("\n") > 1))
                gap = ""
            elif c in "([":
                depth += 1
                buf.append(c)
                self.i += 1
            elif c in ")]":
                depth = max(0, depth - 1)  # an extra ")" stays as text: the format never changes the code
                buf.append(c)
                self.i += 1
            elif c == ";" and depth == 0:
                self._glue(items, gap)
                items.append(Decl(collapse("".join(buf))))
                buf, gap = [], ""
                self.i += 1
            elif c == "{" and depth == 0:
                self._glue(items, gap)
                prelude = "".join(buf)
                self.i += 1
                block = Block(prelude, self.parse(top=False))
                items.append(block)
                buf, gap = [], ""
            elif c == "}" and depth == 0:
                if not top:
                    if "".join(buf).strip():
                        self._glue(items, gap)
                        items.append(Decl(collapse("".join(buf))))
                    self.i += 1
                    return items
                raise ValueError(f"'}}' without '{{' at character {self.i}")
            else:
                if c.isspace() and not "".join(buf).strip():
                    gap += c
                else:
                    buf.append(c)
                    if not c.isspace():
                        gap = "x"
                self.i += 1
        if not top:
            raise ValueError("block without an end")
        if "".join(buf).strip():
            raise ValueError(f"text after the last item: {''.join(buf).strip()[:60]}")
        return items

    @staticmethod
    def _glue(items: list, gap: str) -> None:
        """A comment with no blank line below it belongs to the next item."""
        if items and isinstance(items[-1], Comment):
            items[-1].glued = gap.count("\n") <= 1


def split_selectors(prelude: str) -> list[str]:
    out, buf, depth, k = [], [], 0, 0
    while k < len(prelude):
        c = prelude[k]
        if c in "\"'":
            j = k + 1
            while j < len(prelude) and prelude[j] != c:
                j += 2 if prelude[j] == "\\" else 1
            buf.append(prelude[k:j + 1])
            k = j + 1
            continue
        if c in "([":
            depth += 1
        elif c in ")]":
            depth = max(0, depth - 1)
        if c == "," and depth == 0:
            out.append(collapse("".join(buf)))
            buf = []
        else:
            buf.append(c)
        k += 1
    out.append(collapse("".join(buf)))
    return out


def decl_text(text: str) -> str:
    """'prop:value' -> 'prop: value'. An at-rule statement (@import ...) stays as it is."""
    if text.startswith("@"):
        return text
    m = re.match(r"^(--[\w-]+|[\w-]+)\s*:\s*(.*)$", text, re.S)
    return f"{m.group(1)}: {m.group(2)}" if m else text


def comment_lines(c: Comment, ind: str) -> list[str]:
    lines = c.text.split("\n")
    return [ind + lines[0]] + lines[1:]


def one_line(block: Block) -> bool:
    """A block with one declaration and no comment goes on one line."""
    return (len(block.items) == 1 and isinstance(block.items[0], Decl)
            and not block.items[0].trailing and not block.items[0].text.startswith("@"))


def single_line(block: Block) -> bool:
    """A one-declaration block with one selector: the whole rule is one line of text."""
    prelude = collapse(block.prelude)
    return one_line(block) and (prelude.startswith("@") or len(split_selectors(block.prelude)) == 1)


def render(items: list, level: int = 0) -> list[str]:
    ind = INDENT * level
    out: list[str] = []
    prev = None
    for item in items:
        if isinstance(item, Decl):
            if isinstance(prev, Block):
                out.append("")
            line = f"{ind}{decl_text(item.text)};"
            for c in item.trailing:
                line += " " + c.text
            out.append(line)
        elif isinstance(item, Comment):
            if prev is not None and (isinstance(prev, Block) or item.blank_before
                                     or (isinstance(prev, Comment) and not prev.glued)):
                out.append("")
            out.extend(comment_lines(item, ind))
        else:
            glued_to_comment = isinstance(prev, Comment) and prev.glued
            # one-line rules in a row: no blank line between them (a comment above a rule keeps its blank line)
            one_line_run = (isinstance(prev, Block) and single_line(prev) and single_line(item)
                            and not item.lead)
            if prev is not None and not (glued_to_comment or one_line_run):
                out.append("")
            for c in item.lead:  # a comment from the end of the rule line goes above the rule
                out.extend(comment_lines(c, ind))
            prelude = collapse(item.prelude)
            if prelude.startswith("@"):
                head = [f"{ind}{prelude} {{"]
            else:
                sels = split_selectors(item.prelude)
                head = [f"{ind}{s}," for s in sels[:-1]] + [f"{ind}{sels[-1]} {{"]
            if one_line(item):  # one declaration only: "selector {declaration;}"
                out.extend(head[:-1])
                out.append(f"{head[-1]}{decl_text(item.items[0].text)};}}")
            else:
                out.extend(head)
                out.extend(render(item.items, level + 1))
                out.append(f"{ind}}}")
        prev = item
    return out


def format_css(css: str) -> str:
    items = Parser(css).parse()
    if items and isinstance(items[0], Comment):  # the header comment of the file: a blank line below it
        items[0].glued = False
    return "\n".join(render(items)) + "\n"


def files() -> list[Path]:
    return sorted(SRC.rglob("*.css"))


def generated(path: Path) -> bool:
    """The header comment of a generated file says GENERATED."""
    return "GENERATED" in path.read_text(encoding="utf-8")[:300]


def main() -> int:
    check = "--check" in sys.argv[1:]
    bad = []
    for path in files():
        css = path.read_text(encoding="utf-8")
        new = format_css(css)
        if new == css:
            continue
        if check:
            bad.append(path.relative_to(ROOT))
        elif generated(path):
            bad.append(path.relative_to(ROOT))
        else:
            path.write_text(new, encoding="utf-8")
            print(f"formatted {path.relative_to(ROOT)}")
    if bad:
        print("Not in the readable format (a generated file: fix its generator, then run it):",
              *bad, sep="\n  ")
        return 1
    print("src/ CSS is in the readable format.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
