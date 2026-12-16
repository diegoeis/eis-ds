#!/usr/bin/env python3
"""Check that DESIGN.md agrees with the tokens and the CSS of the system.

Stdlib only. Run from anywhere:

    python3 scripts/check-design.py

DESIGN.md (repository root) describes eis-ds to coding agents, in the DESIGN.md format
(https://github.com/google-labs-code/design.md). A token there and a CSS variable here
have one name (docs/tokens.md section 3b). This script fails when:

- a colour, spacing, rounded or typography token of DESIGN.md has no token with the same
  name in src/shared/tokens/, or another value;
- a role colour or a text style of the system is missing in DESIGN.md;
- a {group.name} reference in DESIGN.md does not resolve;
- a component of the front matter has no entry in the prose (**`name`**), or the reverse;
- a component has no eis- class with its name in src/**/*.css;
- a component puts a text colour on a background with a contrast below 4.5:1;
- a section is missing, written two times, or not in the order of the format;
- an external reference (`@path/to/file.md`) points to a file that does not exist.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESIGN = ROOT / "DESIGN.md"

spec = importlib.util.spec_from_file_location("build_tokens", ROOT / "scripts" / "build-tokens.py")
bt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bt)

ORDER = ["Overview", "Colors", "Typography", "Layout", "Elevation & Depth", "Shapes",
         "Motion & Micro-interaction", "Voice & Content Strategy", "Components", "Do's and Don'ts"]
ALIASES = {"Brand & Style": "Overview", "Layout & Spacing": "Layout", "Elevation": "Elevation & Depth",
           "Motion & Micro-interactions": "Motion & Micro-interaction", "Motion": "Motion & Micro-interaction"}
GROUPS = ("colors", "typography", "rounded", "spacing", "motion", "components")
COMPONENT_PROPS = {"backgroundColor", "textColor", "typography", "rounded", "padding", "size", "height", "width"}
# Text styles of a scope: DESIGN.md name -> (scope, token that holds the font size).
SCOPE_TYPE = {"web-hero": ("web", "web.font-size.hero"), "web-cta": ("web", "web.font-size.cta")}
# Palette groups that DESIGN.md does not list: the roles cover them.
PRIVATE = ("white", "orange.", "green.", "red.", "pastel")

errors: list[str] = []


def parse_front_matter(text: str) -> dict:
    """Read the YAML subset DESIGN.md uses: nested maps by indentation, scalar leaves."""
    root: dict = {}
    stack: list[tuple[int, dict]] = [(-1, root)]
    for n, raw in enumerate(text.split("\n"), 2):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        m = re.match(r'^("?)([^":]+)\1:(?: (.*))?$', raw.strip())
        if not m:
            errors.append(f"DESIGN.md line {n}: cannot read '{raw.strip()}'")
            continue
        key, val = m.group(2), (m.group(3) or "").strip()
        while stack[-1][0] >= indent:
            stack.pop()
        parent = stack[-1][1]
        if key in parent:
            errors.append(f"DESIGN.md line {n}: key '{key}' is written two times")
        if val == "":
            parent[key] = {}
            stack.append((indent, parent[key]))
        else:
            if len(val) > 1 and val[0] == val[-1] and val[0] in "\"'":
                val = val[1:-1]
            parent[key] = val
    return root


def flatten(node: dict, leaf, prefix: str = "") -> dict:
    out: dict = {}
    for k, v in node.items():
        path = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict) and not leaf(v):
            out.update(flatten(v, leaf, path))
        else:
            out[path] = v
    return out


def resolve(name: str, tokens: dict):
    v = tokens[name]["value"]
    while isinstance(v, str) and bt.REF.match(v):
        v = tokens[v[1:-1]]["value"]
    return v


def css_leaf(name: str, tokens: dict, t: str) -> str:
    return bt.css_value(resolve(name, tokens), t)


def luminance(hex_: str) -> float:
    c = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main() -> int:
    text = DESIGN.read_text()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        print("ERROR DESIGN.md: no front matter between --- lines")
        return 1
    front, body = parse_front_matter(m.group(1)), m.group(2)
    for key in ("name", "colors", "typography", "rounded", "spacing", "components"):
        if key not in front:
            errors.append(f"front matter: '{key}' is missing")
    if errors:
        print("\n".join(f"ERROR {e}" for e in errors))
        return 1

    shared: dict = {}
    bt.walk(bt.load_tree("shared"), [], None, shared)
    scope_tokens = {}
    for scope in bt.scopes()[1:]:
        own: dict = {}
        bt.walk(bt.load_tree(scope), [], None, own)
        scope_tokens[scope] = {**shared, **own}
    # token path without $root, as DESIGN.md and the CSS write it
    by_path = {".".join(p for p in n.split(".") if p != "$root"): n for n in shared}

    is_leaf = lambda v: False
    colors = flatten(front["colors"], is_leaf)
    spacing = flatten(front["spacing"], is_leaf)
    rounded = flatten(front["rounded"], is_leaf)
    typography = {k: v for k, v in front["typography"].items()}

    # 1. colours: DESIGN.md `a-b` is the token `color.a-b` or `color.a.b` (same CSS variable)
    css_names = {"-".join(p.split(".")): n for p, n in by_path.items()}
    seen_color_tokens = set()
    for path, value in colors.items():
        var = "color-" + path.replace(".", "-")
        tok = css_names.get(var)
        if tok is None:
            errors.append(f"colors.{path}: no token gives --{var}")
            continue
        seen_color_tokens.add(tok)
        want = css_leaf(tok, shared, "color")
        if value.lower() != want:
            errors.append(f"colors.{path}: {value} in DESIGN.md, {want} in the tokens ({tok})")
    for p, n in by_path.items():
        if p.startswith("color.") and n not in seen_color_tokens and not p[6:].startswith(PRIVATE):
            errors.append(f"token {p} (--{'-'.join(p.split('.'))}) is not in the colors of DESIGN.md")

    # 2. spacing and rounded
    for group, values in (("spacing", spacing), ("rounded", rounded)):
        have = {p[len(group) + 1:]: n for p, n in by_path.items() if p.startswith(group + ".")}
        for name, value in values.items():
            if name not in have:
                errors.append(f"{group}.{name}: no token {group}.{name}")
            elif value != css_leaf(have[name], shared, "dimension"):
                errors.append(f"{group}.{name}: {value} in DESIGN.md, "
                              f"{css_leaf(have[name], shared, 'dimension')} in the tokens")
        for name in have:
            if name not in values:
                errors.append(f"token {group}.{name} is not in DESIGN.md")

    # 3. typography
    def norm(prop: str, v: str) -> str:
        if prop == "fontFamily":
            return v.split(",")[0].strip().strip('"')
        return {"0": "0px"}.get(v, v)

    styles = {p[len("typography."):]: n for p, n in by_path.items() if p.startswith("typography.")}
    for name, style in typography.items():
        if name in SCOPE_TYPE:
            scope, tok = SCOPE_TYPE[name]
            toks = scope_tokens.get(scope, {})
            if tok not in toks:
                errors.append(f"typography.{name}: no token {tok}")
            elif style.get("fontSize") != css_leaf(tok, toks, "dimension"):
                errors.append(f"typography.{name}: fontSize {style.get('fontSize')} in DESIGN.md, "
                              f"{css_leaf(tok, toks, 'dimension')} in {tok}")
            continue
        if name not in styles:
            errors.append(f"typography.{name}: no token typography.{name}")
            continue
        value = shared[styles[name]]["value"]
        for key, _, sub in bt.TYPO_PROPS:
            ref = value[key]
            want = bt.css_value(resolve(ref[1:-1], shared) if isinstance(ref, str) and bt.REF.match(ref) else ref, sub)
            got = style.get(key)
            if got is None or norm(key, got) != norm(key, want):
                errors.append(f"typography.{name}.{key}: {got} in DESIGN.md, {want} in the tokens")
    for name in styles:
        if name not in typography:
            errors.append(f"token typography.{name} is not in DESIGN.md")

    # 4. references
    known = {f"colors.{p}" for p in colors} | {f"spacing.{p}" for p in spacing} | {f"rounded.{p}" for p in rounded}
    known |= {f"typography.{p}" for p in typography} | {f"components.{p}" for p in front["components"]}
    known |= {f"motion.{p}" for p in front.get("motion", {})}
    for ref in sorted(set(re.findall(r"\{((?:%s)\.[a-zA-Z0-9._-]+)\}" % "|".join(GROUPS), text))):
        if ref not in known:
            errors.append(f"reference {{{ref}}} does not resolve")

    # 5. components: front matter and prose, 1:1
    comps = front["components"]
    prose = set(re.findall(r"^\*\*`([a-z0-9-]+)`\*\*", body, re.M))
    for name in comps:
        if name not in prose:
            errors.append(f"components.{name}: no entry **`{name}`** in the prose")
    for name in sorted(prose - set(comps)):
        errors.append(f"prose entry **`{name}`** has no component in the front matter")

    # 6. components: a class with this name, known properties, contrast
    css = "\n".join(p.read_text() for p in (ROOT / "src").rglob("*.css"))
    classes = set(re.findall(r"\.(eis-[a-z0-9_-]+)", css))
    roots = {re.split(r"__|--", c)[0] for c in classes}
    for name, props in comps.items():
        parts = name.split("-")
        if not any("eis-" + "-".join(parts[:i]) in roots for i in range(len(parts), 0, -1)):
            errors.append(f"components.{name}: no class eis-{parts[0]}… in src/")
        for prop in props:
            if prop not in COMPONENT_PROPS:
                errors.append(f"components.{name}.{prop}: not a property of the format")
        pair = []
        for prop in ("backgroundColor", "textColor"):
            v = props.get(prop, "")
            r = re.match(r"^\{colors\.(.+)\}$", v)
            if r and r.group(1) in colors:
                pair.append(colors[r.group(1)])
        if len(pair) == 2 and contrast(*pair) < 4.5:
            errors.append(f"components.{name}: contrast {contrast(*pair):.2f}:1 is below 4.5:1")

    # 7. sections
    heads = [ALIASES.get(h, h) for h in re.findall(r"^## (.+)$", body, re.M)]
    for h in set(heads):
        if heads.count(h) > 1:
            errors.append(f"section '{h}' is written two times")
    known_heads = [h for h in heads if h in ORDER]
    if known_heads != sorted(known_heads, key=ORDER.index):
        errors.append("sections are not in the order of the format: " + ", ".join(ORDER))
    for h in ORDER:
        if h not in heads:
            errors.append(f"section '{h}' is missing")

    # 8. external references
    for ref in sorted(set(re.findall(r"`@([^`\s#]+\.[a-z0-9]+)(?:#[^`\s]*)?`", body))):
        if ref.startswith("/") or not (ROOT / ref).resolve().is_relative_to(ROOT) or not (ROOT / ref).exists():
            errors.append(f"external reference @{ref}: no such file in the repository")

    if errors:
        print("\n".join(f"ERROR {e}" for e in errors))
        return 1
    print(f"DESIGN.md: {len(colors)} colours, {len(typography)} text styles, {len(spacing)} spacing, "
          f"{len(rounded)} rounded and {len(comps)} components agree with the tokens and the CSS.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
