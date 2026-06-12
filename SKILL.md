---
name: styling-html-pages
description: Generate HTML files in one of several curated base styles - research reports, image/video tools, product landing pages, and light-theme dashboards. Use this skill whenever the user asks to create, write, or build any HTML page, single-file web document, web report, web tool, web dashboard, or landing page, even if they don't explicitly mention a style. Also use when the user uploads an HTML reference file and asks for a new page "in that style". Each category bundles a complete design token system (colors, typography, spacing), reusable component patterns, and a starter template that produces professional output without looking generic.
---

# HTML Style Skill

This skill produces HTML files in one of four curated base styles. Each style is encoded as a markdown reference plus a starter template. Pick the closest category, read its reference, then adapt.

## Workflow

1. **Identify the category** from the request. Match keywords below; if ambiguous, ask the user one short question.

   | Keywords / signals | → Category | Reference |
   |---|---|---|
   | 调研、研究报告、分析报告、research report, deep dive, equity research | `research-report` | `references/research-report.md` |
   | 工具、编辑器、tool, editor, image/video tool, canvas app, parameter UI | `image-tool` | `references/image-tool.md` |
   | 落地页、官网、产品页、landing page, marketing site, product page | `landing-page` | `references/landing-page.md` |
   | 看板、Dashboard、监控、数据大屏、analytics, metrics, admin panel (light theme) | `dashboard-light` | `references/dashboard-light.md` |

2. **Read the reference file** for the chosen category (always — even if you think you remember it). It contains the design tokens (CSS variables), layout patterns, component snippets, and "do/don't" notes for that style.

3. **Use the starter template** in `assets/<category>.html` as the scaffold. Copy it into the current working output directory, then replace content while keeping the `<style>` block intact unless the user asks to change the visual style.

4. **Output a single self-contained `.html` file** (CSS in `<style>`, JS in `<script>`). No external CSS/JS files unless the user explicitly asks. CDN assets (fonts, chart libs) are fine.

## When the user provides a reference HTML file

If the user uploads an HTML file as a style reference (e.g., "用这个的风格写一个新的页面"):

1. Read the file from `/mnt/user-data/uploads/`.
2. Extract its **design tokens** (run `python scripts/extract_tokens.py <path>` for a quick dump, or read the `:root { ... }` block manually).
3. Identify which of the four categories it most resembles, then start from that reference but **override**:
   - The CSS variable values (colors, spacing) with the extracted ones
   - Font stack
   - Any distinctive layout choices (sidebar width, max-width, border radius)
4. Note the differences in a short comment block at the top of the new file.

## Adding a new category

If none of the four categories fits and the user wants a new base style:

1. Save their reference HTML to `references/<new-category>.html` (the raw reference).
2. Create `references/<new-category>.md` documenting its design tokens and patterns (follow the structure of existing reference files).
3. Create `assets/<new-category>.html` — a minimal version with the style intact, content stripped.
4. Add a row to the category table above.

## Style category quick summary

- **research-report** — White background, indigo accent (#4338ca), centered 1100px column, KPI cards, TL;DR callouts, section numbering (`01`, `02`...), comparison tables. Editorial, information-dense, suitable for equity research, market analysis, technical deep-dives.

- **image-tool** — Dark navy background (#0a0f1d–#111318), blue accent, toolbar + sidebar + multi-canvas grid layout. High control density: pills, range inputs, mode buttons, shortcut help, splitters. For canvas-based image/video tools, file browsers, parameter-tweaking apps.

- **landing-page** — Bright, visually loud, image/video-driven. Hero with bold headline + CTA, before/after sliders, feature grids with imagery, tool category link clouds. For AI product sites, SaaS marketing pages.

- **dashboard-light** — Soft off-white background (#f8fafc / #f9fafb), subtle borders, slate-blue accent. Sidebar nav + grid of stat cards + charts. For analytics dashboards, admin panels, internal tools where readability > flash.

## Output rules

- Default to `lang="zh-CN"` if the user writes in Chinese, `lang="en"` otherwise.
- Always include `<meta name="viewport" content="width=device-width, initial-scale=1.0">`.
- Use CSS custom properties (`:root` variables) for all colors and key spacing values — never hardcode hex codes in component CSS. This is what makes the styles swappable.
- Numbers/data should use `'SF Mono', Menlo, monospace` for tabular alignment.
- Don't introduce new color schemes mid-document; stay within the category's palette unless the user explicitly asks for an accent change.

## Typography rules (global, applies to every category)

**Default to standard fonts.** The base stack for body and headings is:

```css
font-family: -apple-system, BlinkMacSystemFont, "Inter", "PingFang SC", "Microsoft YaHei", "Segoe UI", system-ui, sans-serif;
```

- This stack renders consistently in both CJK and Latin contexts and matches OS conventions. It avoids the "uncanny mixed-font" look that happens when a Latin display serif sits next to Chinese.
- **Do NOT use distinctive display fonts** (Instrument Serif, Fraunces, Bricolage Grotesque, etc.) by default, **even on landing pages**. They make output feel "AI-designed" and look out of place when content includes any Chinese.
- **Only use a display font when** the user explicitly asks ("用衬线字体", "magazine style", "more editorial") OR the content is pure-Latin marketing copy with no CJK at all.
- Never load external fonts from Google Fonts / Adobe Fonts by default. Skip the `<link rel="preconnect">` and `@import` lines unless a display font is explicitly requested.
- Get character from **size, weight, letter-spacing, and color** — not exotic font choices. A heading at `font-weight: 600` + `letter-spacing: -0.02em` reads as "designed" without leaving the standard stack. Big numbers use the monospace stack for the same reason.
