#!/usr/bin/env python3
"""
Extract design tokens from an HTML file.

Pulls out:
- :root { ... } CSS custom properties
- font-family declarations on body
- max-width and padding on body
- border-radius values used (frequency-counted)
- Color literals used outside :root (suggesting un-tokenized colors)

Usage:
    python extract_tokens.py path/to/reference.html
"""
import re
import sys
from collections import Counter
from pathlib import Path


def extract(html_path: Path) -> dict:
    text = html_path.read_text(encoding="utf-8")

    # Get just the <style> blocks
    styles = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", text, re.DOTALL))
    if not styles:
        styles = text  # maybe a raw CSS file

    out = {"file": str(html_path)}

    # :root variables
    root_match = re.search(r":root\s*\{([^}]+)\}", styles, re.DOTALL)
    if root_match:
        vars_block = root_match.group(1)
        out["root_vars"] = dict(
            re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", vars_block)
        )

    # body font-family
    body_match = re.search(r"\bbody\s*\{([^}]+)\}", styles, re.DOTALL)
    if body_match:
        body = body_match.group(1)
        ff = re.search(r"font-family\s*:\s*([^;]+);", body)
        mw = re.search(r"max-width\s*:\s*([^;]+);", body)
        pad = re.search(r"padding\s*:\s*([^;]+);", body)
        bg = re.search(r"background\s*:\s*([^;]+);", body)
        out["body"] = {
            "font-family": ff.group(1).strip() if ff else None,
            "max-width": mw.group(1).strip() if mw else None,
            "padding": pad.group(1).strip() if pad else None,
            "background": bg.group(1).strip() if bg else None,
        }

    # border-radius frequency
    radii = re.findall(r"border-radius\s*:\s*([^;]+);", styles)
    out["radius_freq"] = Counter(r.strip() for r in radii).most_common(10)

    # Hex colors NOT inside :root
    colors_outside = []
    # Roughly split styles into root block and the rest
    if root_match:
        rest = styles.replace(root_match.group(0), "")
    else:
        rest = styles
    for hex_color in re.findall(r"#[0-9a-fA-F]{3,8}\b", rest):
        colors_outside.append(hex_color.lower())
    out["hardcoded_colors"] = Counter(colors_outside).most_common(15)

    # Distinct class names (sample for component vocabulary)
    classes = re.findall(r"\.([a-z][\w-]*)", styles)
    out["top_classes"] = Counter(classes).most_common(20)

    return out


def fmt(data: dict) -> str:
    lines = [f"# Token extract — {data['file']}", ""]

    if "root_vars" in data:
        lines.append("## CSS custom properties (:root)")
        for k, v in data["root_vars"].items():
            lines.append(f"  {k}: {v.strip()}")
        lines.append("")

    if "body" in data:
        lines.append("## body")
        for k, v in data["body"].items():
            lines.append(f"  {k}: {v}")
        lines.append("")

    if data.get("radius_freq"):
        lines.append("## border-radius (most common)")
        for r, n in data["radius_freq"]:
            lines.append(f"  {r}  × {n}")
        lines.append("")

    if data.get("hardcoded_colors"):
        lines.append("## Hardcoded colors outside :root (consider tokenizing)")
        for c, n in data["hardcoded_colors"]:
            lines.append(f"  {c}  × {n}")
        lines.append("")

    if data.get("top_classes"):
        lines.append("## Top class names (component vocabulary)")
        for c, n in data["top_classes"]:
            lines.append(f"  .{c}  × {n}")

    return "\n".join(lines)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python extract_tokens.py <path.html>", file=sys.stderr)
        sys.exit(1)
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"Not found: {path}", file=sys.stderr)
        sys.exit(1)
    print(fmt(extract(path)))
