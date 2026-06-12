# Research Report Style

Editorial, information-dense reports. Suitable for equity research, industry deep-dives, technical analysis, M&A memos. Source aesthetic: investment-bank research notes meets modern editorial design.

## Contents

- [Design tokens](#design-tokens)
- [Layout](#layout)
- [Required structural elements (in order)](#required-structural-elements-in-order)
- [Component snippets](#component-snippets)
  - [KPI cards (top of report)](#kpi-cards-top-of-report)
  - [TL;DR](#tldr)
  - [Callouts (inline highlights)](#callouts-inline-highlights)
  - [Timeline (horizontal)](#timeline-horizontal)
  - [Comparison table](#comparison-table)
  - [Risks block](#risks-block)
  - [Takeaways (tri-column at bottom)](#takeaways-tri-column-at-bottom)
- [Don't](#dont)
- [See](#see)

## Design tokens

```css
:root {
  /* Neutral palette */
  --bg: #ffffff;
  --bg-soft: #fafaf9;       /* card backgrounds */
  --fg: #111827;            /* primary text */
  --muted: #6b7280;         /* secondary text */
  --muted-soft: #9ca3af;    /* tertiary text, dots */
  --border: #e5e7eb;
  --card: #f3f4f6;          /* table headers */

  /* Accent — change per industry */
  --accent: #4338ca;        /* indigo (default, tech/semis) */
  --accent-soft: #eef2ff;
  --accent-dark: #312e81;

  /* Semantic */
  --good: #059669;
  --good-soft: #ecfdf5;
  --warn: #d97706;
  --warn-bg: #fffbeb;
  --bad: #dc2626;
  --bad-bg: #fef2f2;
}
```

**Accent alternatives by industry** (swap `--accent`, `--accent-soft`, `--accent-dark`):
- Tech/semis: indigo `#4338ca` / `#eef2ff` / `#312e81`
- Consumer/retail: rose `#be185d` / `#fce7f3` / `#9f1239`
- Healthcare/biotech: teal `#0f766e` / `#ccfbf1` / `#134e4a`
- Finance/banking: slate `#1e40af` / `#dbeafe` / `#1e3a8a`
- Energy/industrial: amber `#b45309` / `#fef3c7` / `#78350f`

## Layout

```css
body {
  font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Microsoft YaHei", "Segoe UI", system-ui, sans-serif;
  background: var(--bg);
  color: var(--fg);
  max-width: 1100px;        /* fixed reading column */
  margin: 0 auto;
  padding: 48px 32px 72px;
  line-height: 1.7;
  font-size: 15px;
}
```

- Max-width: **1100px** centered.
- Line-height: **1.7** for readability with mixed CJK/Latin.
- Heading sizes: h1 32px, h2 22px, h3 17px. h2 always has a top margin of ~56px and a bottom border.
- Numbers, tickers, percentages: `font-family: 'SF Mono', Menlo, monospace` and `font-weight: 600`.

## Required structural elements (in order)

1. **Header**: H1 title + subtitle + meta row (date · audience · benchmarks).
2. **TL;DR block** (`.tldr`): accent-soft background, accent left border, 3–5 bullets — the most important section, write it last.
3. **Section H2** with monospace section number: `<h2><span class="section-num">01</span>核心财务指标</h2>`.
4. **Sources section** at bottom with numbered list and grey divider.

## Component snippets

### KPI cards (top of report)
```html
<div class="kpi-row">
  <div class="kpi-card">
    <div class="kpi-value">¥35.25亿</div>
    <div class="kpi-yoy up">▲ 8.02% YoY</div>
    <div class="kpi-label">营业收入 (FY2025)</div>
  </div>
  <!-- ... -->
</div>
```
- 3–6 cards, auto-fit grid `minmax(175px, 1fr)`.
- Value: 30px, bold, monospace-ish (use `letter-spacing: -0.02em`).
- YoY: `up` (green) / `down` (red) / `flat` (grey) class. Use `▲ ▼` symbols.
- Label: 12px uppercase grey with letter-spacing.

### TL;DR
```html
<section class="tldr">
  <div class="tldr-label">TL;DR</div>
  <ul>
    <li><strong>Key point title</strong>: explanation with numbers.</li>
  </ul>
</section>
```

### Callouts (inline highlights)
```html
<div class="callout">
  <div class="callout-label">2026 Q1 拐点信号</div>
  营收 <span class="num">¥6.69亿</span>（同比 <strong style="color:var(--bad)">−32.72%</strong>）...
</div>
```

### Timeline (horizontal)
- Horizontal scroll on overflow.
- Each item: left accent border + accent dot, year (bold accent) + event description.

### Comparison table
- `min-width: 880px` with horizontal scroll wrapper.
- Subject column highlighted with `--accent-soft` background.
- "Implications" column highlighted yellow `#fef9c3`.
- Dimension labels in uppercase muted.

### Risks block
```html
<div class="risks">
  <div class="risk-item">
    <div class="risk-category">业务风险</div>
    <div class="risk-text"><strong>客户集中</strong>: ...</div>
  </div>
</div>
```
- `--bad-bg` background, `--bad` left border, `⚠` prefix per item.

### Takeaways (tri-column at bottom)
- Three columns: 警示 (warn) / 机会 (opp) / 路径 (path).
- Each column: `--bg-soft` background, color-coded h4 (warn=orange, opp=green, path=accent).
- Collapses to single column under 760px.

## Don't

- Don't add shadows beyond the subtle `box-shadow: 0 0 0 3px var(--accent-soft)` on flagship product cards.
- Don't use rounded corners larger than 10px — stay editorial.
- Don't introduce gradient backgrounds.
- Don't center body text (only header is centered via max-width margin).
- Don't use emoji in headings (sparingly in inline content only).

## See

- Full starter: `assets/research-report.html`
- Source reference example: extracted from a sell-side equity research note style.
