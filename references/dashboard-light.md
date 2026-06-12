# Dashboard (Light Theme) Style

Soft, calm light-mode dashboard for analytics, metrics, admin panels, internal tools. Source aesthetic: Vercel Analytics, Linear inbox, Stripe Dashboard, Notion — readable, low-saturation, professional.

## Contents

- [Design tokens](#design-tokens)
- [Layout](#layout)
- [Required structural elements](#required-structural-elements)
- [Component snippets](#component-snippets)
  - [Stat card with trend](#stat-card-with-trend)
  - [Sidebar nav item](#sidebar-nav-item)
  - [Data table](#data-table)
  - [Status badge](#status-badge)
  - [Filter pill / segmented control](#filter-pill--segmented-control)
  - [Chart wrapper](#chart-wrapper)
- [Patterns](#patterns)
- [Don't](#dont)
- [See](#see)

## Design tokens

```css
:root {
  /* Backgrounds — soft off-whites, NOT pure white */
  --bg: #f8fafc;            /* page background (slate-50) */
  --bg-panel: #ffffff;      /* cards, panels (sit on bg) */
  --bg-hover: #f1f5f9;      /* row hover, button hover */
  --bg-sidebar: #ffffff;    /* or #fafbfc for slight contrast */

  /* Text */
  --fg: #0f172a;            /* slate-900, primary */
  --fg-secondary: #475569;  /* slate-600 */
  --muted: #94a3b8;         /* slate-400, labels */

  /* Borders & dividers */
  --border: #e2e8f0;        /* slate-200, main */
  --border-soft: #f1f5f9;   /* internal dividers */

  /* Accent — subdued, not flashy */
  --accent: #4f46e5;        /* indigo-600, primary action */
  --accent-soft: #eef2ff;
  --accent-hover: #4338ca;

  /* Semantic — soft variants for chart fills */
  --good: #16a34a;
  --good-bg: #dcfce7;
  --warn: #ca8a04;
  --warn-bg: #fef9c3;
  --bad: #dc2626;
  --bad-bg: #fee2e2;
  --info: #0284c7;
  --info-bg: #e0f2fe;

  /* Chart palette — use these IN ORDER */
  --chart-1: #4f46e5;       /* indigo */
  --chart-2: #06b6d4;       /* cyan */
  --chart-3: #f59e0b;       /* amber */
  --chart-4: #10b981;       /* emerald */
  --chart-5: #ec4899;       /* pink */

  /* Spacing & radius */
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 14px;
}
```

## Layout

Two-column app shell: fixed sidebar + scrollable main.

```css
body {
  margin: 0;
  background: var(--bg);
  color: var(--fg);
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "PingFang SC", "Microsoft YaHei", system-ui, sans-serif;
  font-size: 14px;
  line-height: 1.5;
}
.app {
  display: grid;
  grid-template-columns: 240px 1fr;
  min-height: 100vh;
}
.sidebar {
  background: var(--bg-sidebar);
  border-right: 1px solid var(--border);
  padding: 20px 12px;
  position: sticky;
  top: 0;
  height: 100vh;
  overflow-y: auto;
}
.main {
  padding: 28px 32px;
  min-width: 0;             /* prevent grid overflow */
}
```

- Sidebar: 220–260px, no shadow, just a thin right border.
- Main content padding: 28–32px.
- **Cards sit on the page bg** — they are `--bg-panel` (white) on `--bg` (slate-50). The subtle contrast is what makes the look calm.

## Required structural elements

1. **Sidebar**: app logo top, nav sections (group label uppercase muted + items), user/settings at bottom.
2. **Top bar (in main)**: page title (h1, 24px), date range picker / filter pills on right.
3. **Stat card row**: 3–5 KPI cards in a row at top of main.
4. **Chart row**: 1 large chart (full-width) or 2 side-by-side charts.
5. **Data table**: sortable, with row hover and status badges.

## Component snippets

### Stat card with trend
```html
<div class="stat-card">
  <div class="stat-label">Revenue</div>
  <div class="stat-value">$48,250</div>
  <div class="stat-delta up">↑ 12.4% <span class="stat-period">vs last week</span></div>
</div>
```
```css
.stat-card {
  background: var(--bg-panel);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 20px;
}
.stat-label {
  font-size: 12px;
  color: var(--muted);
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}
.stat-value {
  font-size: 28px;
  font-weight: 600;
  margin: 8px 0 4px;
  letter-spacing: -0.02em;
  font-variant-numeric: tabular-nums;
}
.stat-delta { font-size: 13px; font-weight: 500; }
.stat-delta.up { color: var(--good); }
.stat-delta.down { color: var(--bad); }
.stat-period { color: var(--muted); font-weight: 400; margin-left: 4px; }
```

### Sidebar nav item
```html
<a class="nav-item active" href="#">
  <span class="nav-icon">◇</span>
  <span>Overview</span>
</a>
```
```css
.nav-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px 12px;
  border-radius: var(--radius-sm);
  color: var(--fg-secondary);
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
}
.nav-item:hover { background: var(--bg-hover); }
.nav-item.active {
  background: var(--accent-soft);
  color: var(--accent);
}
.nav-section-label {
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--muted);
  padding: 16px 12px 8px;
}
```

### Data table
```css
table.data {
  width: 100%;
  background: var(--bg-panel);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  border-collapse: separate;
  border-spacing: 0;
  font-size: 13.5px;
  overflow: hidden;
}
table.data th {
  text-align: left;
  padding: 11px 16px;
  font-size: 12px;
  font-weight: 600;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.04em;
  border-bottom: 1px solid var(--border);
  background: #fafbfc;
}
table.data td {
  padding: 14px 16px;
  border-bottom: 1px solid var(--border-soft);
}
table.data tr:last-child td { border-bottom: none; }
table.data tbody tr:hover { background: var(--bg-hover); cursor: pointer; }
.num-cell { font-variant-numeric: tabular-nums; text-align: right; }
```

### Status badge
```html
<span class="badge good">Active</span>
<span class="badge warn">Pending</span>
<span class="badge bad">Failed</span>
```
```css
.badge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 2px 8px;
  border-radius: 999px;
  font-size: 11.5px;
  font-weight: 500;
  letter-spacing: 0.01em;
}
.badge::before {
  content: "";
  width: 6px; height: 6px;
  border-radius: 999px;
}
.badge.good { background: var(--good-bg); color: #166534; }
.badge.good::before { background: var(--good); }
.badge.warn { background: var(--warn-bg); color: #854d0e; }
.badge.warn::before { background: var(--warn); }
.badge.bad { background: var(--bad-bg); color: #991b1b; }
.badge.bad::before { background: var(--bad); }
```

### Filter pill / segmented control
```html
<div class="segmented">
  <button class="active">7D</button>
  <button>30D</button>
  <button>90D</button>
  <button>YTD</button>
</div>
```
```css
.segmented {
  display: inline-flex;
  background: var(--bg-panel);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 2px;
}
.segmented button {
  background: transparent;
  border: none;
  padding: 6px 12px;
  font-size: 13px;
  color: var(--fg-secondary);
  border-radius: 4px;
  cursor: pointer;
}
.segmented button.active {
  background: var(--bg);
  color: var(--fg);
  font-weight: 500;
  box-shadow: 0 1px 2px rgba(0,0,0,0.05);
}
```

### Chart wrapper
```css
.chart-card {
  background: var(--bg-panel);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 24px;
}
.chart-card .chart-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
}
.chart-card h3 {
  margin: 0;
  font-size: 15px;
  font-weight: 600;
}
```

## Patterns

- **Tabular numbers**: always `font-variant-numeric: tabular-nums` on numeric columns and KPI values — aligned digits read 10× faster.
- **Sticky sidebar**: use `position: sticky; top: 0; height: 100vh` so it stays put.
- **No shadows on cards** by default; just borders. Add subtle shadow (`0 1px 2px rgba(0,0,0,0.05)`) only on hover or active states.
- **Hover state on every interactive row** — tables, list items, nav.
- **Number formatting**: always show units (`$`, `%`) and use thousand separators. Currency values right-aligned in tables.
- **Chart library**: Chart.js or Recharts works well; configure with the `--chart-1...5` palette.

## Don't

- Don't use pure white `#ffffff` as the page background — looks harsh next to white cards. Always slate-50 or a tinted off-white.
- Don't use heavy shadows / drop shadows — borders carry the work.
- Don't use saturated chart colors (the slot-1 indigo is the most saturated; subsequent slots are calmer).
- Don't make stat values larger than 32px — readable density matters more than impact.
- Don't put borders on every cell of a table — use horizontal dividers only.
- Don't use a dark sidebar with this light theme — it looks dated. Keep sidebar light, just slightly differentiated (`#fafbfc`) if at all.

## See

- Full starter: `assets/dashboard-light.html`
- Reference inspirations: Vercel Analytics, Stripe Dashboard, Linear, Notion home.
