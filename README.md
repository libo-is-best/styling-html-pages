# styling-html-pages

A Wildskills skill for generating polished, self-contained HTML pages in curated visual styles.

## What it does

This skill helps create single-file HTML deliverables such as research reports, image or video tools, product landing pages, and light-theme dashboards. It chooses the closest style category, reads the matching reference guide, starts from a category-specific HTML template, and outputs a complete HTML file with inline CSS and JavaScript.

## Supported styles

| Style | Best for | Reference | Starter template |
|---|---|---|---|
| `research-report` | Research reports, market analysis, technical deep dives | `references/research-report.md` | `assets/research-report.html` |
| `image-tool` | Image/video tools, editors, parameter-heavy UIs | `references/image-tool.md` | `assets/image-tool.html` |
| `landing-page` | Product websites, marketing pages, AI app pages | `references/landing-page.md` | `assets/landing-page.html` |
| `dashboard-light` | Analytics dashboards, admin panels, internal tools | `references/dashboard-light.md` | `assets/dashboard-light.html` |

## Repository structure

```text
styling-html-pages/
  SKILL.md
  README.md
  references/
    research-report.md
    image-tool.md
    landing-page.md
    dashboard-light.md
  assets/
    research-report.html
    image-tool.html
    landing-page.html
    dashboard-light.html
  scripts/
    extract_tokens.py
```

## Usage pattern

1. Identify the user's requested page type.
2. Read the matching file under `references/`.
3. Use the matching file under `assets/` as the scaffold.
4. Replace the example content while preserving the visual system unless the user asks for a different style.
5. Return one self-contained `.html` file.

## Notes

- The skill defaults to standard system font stacks for better Chinese and English mixed-language rendering.
- It avoids external font dependencies by default.
- It keeps style decisions centralized in CSS custom properties so the visual system remains consistent and easy to adjust.
