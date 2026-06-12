# Image / Video Tool Style

Dark, dense, functional. For canvas-based editors, parameter-tweaking UIs, batch file browsers, side-by-side comparison tools. Source aesthetic: pro media tools (After Effects, DaVinci Resolve panels) meets modern web UI.

## Contents

- [Design tokens](#design-tokens)
- [Layout](#layout)
- [Required structural elements](#required-structural-elements)
- [Component snippets](#component-snippets)
  - [Toolbar button](#toolbar-button)
  - [Sidebar card](#sidebar-card)
  - [Floating canvas label (pill on canvas corner)](#floating-canvas-label-pill-on-canvas-corner)
  - [Status pill](#status-pill)
  - [Canvas checkerboard background (transparency indicator)](#canvas-checkerboard-background-transparency-indicator)
  - [Shortcut help block (in sidebar)](#shortcut-help-block-in-sidebar)
  - [Splitter (between resizable columns)](#splitter-between-resizable-columns)
  - [Thumbnail grid](#thumbnail-grid)
- [Patterns](#patterns)
- [Don't](#dont)
- [See](#see)

## Design tokens

```css
:root {
  /* Dark navy palette */
  --bg: #0a0f1d;            /* outermost */
  --panel: #111827;         /* main panels */
  --panel2: #0f172a;        /* cards inside panels, controls */
  --bg-canvas: #0a0d12;     /* canvas/preview backgrounds */
  --topbar: #0d1424;        /* toolbar bg, slightly lifted */

  /* Text */
  --text: #e5e7eb;
  --muted: #94a3b8;
  --text-bright: #d7e0ef;   /* sidebar h3, labels */

  /* Border & accent */
  --border: #223049;
  --accent: #60a5fa;        /* sky-400, main interactive */
  --accent-strong: #4da3ff; /* slightly more saturated for active button bg */
  --accent-tint: #111d35;   /* active button background */
  --danger: #ff7676;
}
```

**Variants**:
- For a denser, more "engineering" feel use `--bg: #111318` and `--accent: #4da3ff`.
- For a softer dark mode use `--bg: #1a1d29` with `--accent: #818cf8`.

## Layout

Three-row app grid: `topbar | main | statusbar`.

```css
html, body { height: 100%; margin: 0; overflow: hidden; }
body {
  background: var(--bg);
  color: var(--text);
  font-family: Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
}
.app { display: grid; grid-template-rows: auto 1fr auto; height: 100vh; }
.main { display: grid; grid-template-columns: 300px 1fr; min-height: 0; }
```

- **Always full-viewport**: `100vh`, `overflow: hidden` on body, internal scroll only.
- **Sidebar**: 280–320px, scrollable, dark `--panel2` bg.
- **Content area**: grid of canvases/previews, configurable layouts (2x2 / 4x1 / 1x4 / single).
- **Toolbar groups**: horizontal flex, separated by `border-right: 1px solid var(--border)` with `padding-right: 10px`.

## Required structural elements

1. **Toolbar (top)**: button groups separated by vertical dividers. Active state uses `--accent-strong` background + white text.
2. **Sidebar (left)**: card-stacked `.card` blocks with h3 + controls. Sections: parameter card, shortcuts card, status card.
3. **Content (center/right)**: canvas grid or thumb grid with corner headers (floating pill labels on each view).
4. **Statusbar (bottom)**: thin text + `.pill` badges for live state (zoom, coords, mode).

## Component snippets

### Toolbar button
```css
button {
  background: var(--panel2);
  color: var(--text);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 7px 10px;
  font-size: 13px;
  cursor: pointer;
}
button.active {
  background: var(--accent-strong);
  color: white;
  border-color: transparent;
}
```
- Border radius: 8–12px on buttons, 14–18px on cards.
- All controls 13px font.

### Sidebar card
```html
<div class="card">
  <h3>Brush / Shape</h3>
  <div class="row">
    <span class="full">Size</span>
    <input type="number" min="1" max="512" value="32" style="width:90px;">
  </div>
  <input type="range" min="1" max="512" value="32" style="width:100%;">
</div>
```
- Card: `--panel` bg, 14px border-radius, 12px padding.
- Row: `grid-template-columns: 1fr auto` for label + control.
- Range slider full width below numeric input — pair them.

### Floating canvas label (pill on canvas corner)
```css
.view header {
  position: absolute; top: 8px; left: 8px; z-index: 5;
  background: rgba(12, 15, 20, 0.85);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 999px;
  padding: 6px 10px;
  font-size: 12px;
  color: var(--text-bright);
  backdrop-filter: blur(4px);
}
```

### Status pill
```css
.pill {
  padding: 2px 8px;
  border-radius: 999px;
  background: #283042;
  font-size: 12px;
  color: #d9e4f5;
}
```

### Canvas checkerboard background (transparency indicator)
```css
canvas {
  background-image:
    linear-gradient(45deg, #111 25%, transparent 25%),
    linear-gradient(-45deg, #111 25%, transparent 25%),
    linear-gradient(45deg, transparent 75%, #111 75%),
    linear-gradient(-45deg, transparent 75%, #111 75%);
  background-size: 24px 24px;
  background-position: 0 0, 0 12px, 12px -12px, -12px 0px;
}
```

### Shortcut help block (in sidebar)
```html
<div class="help">B: Brush
R: Rectangle
C: Circle
[ / ]: brush size
Ctrl+Z: undo</div>
```
```css
.help {
  font-size: 12px;
  line-height: 1.6;
  color: var(--muted);
  white-space: pre-line;
}
```

### Splitter (between resizable columns)
```css
.splitter {
  width: 8px;
  cursor: col-resize;
  user-select: none;
  position: relative;
}
.splitter::before {
  content: "";
  position: absolute;
  left: 50%; top: 0; bottom: 0;
  width: 2px;
  transform: translateX(-50%);
  background: #20304c;
  border-radius: 999px;
}
.splitter:hover::before { background: var(--accent); }
```

### Thumbnail grid
```css
.thumbgrid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
  gap: 10px;
}
```

## Patterns

- **Keyboard shortcuts are mandatory** — include a help card listing them. Single-letter shortcuts for tools (B, R, C, L, H), modifier keys for variants (Alt+drag, Shift+drag), arrow/bracket keys for parameter nudge.
- **Compact controls**: combine numeric input + range slider for any 0–N parameter.
- **Mode toggles**: same group of buttons, only one active at a time (paint source A vs B, layout 2x2 vs 4x1, etc.). Active button uses accent bg.
- **Floating labels** instead of card headers when overlaying media — keeps focus on content.
- **Status bar is live** — update on every interaction (zoom, coords, current mode).

## Don't

- Don't use white or light backgrounds — this style is dark-only. For light variant, use `dashboard-light` instead.
- Don't add page-level padding — this is a viewport-filling app, edges go to the screen edge.
- Don't use rounded corners > 18px (looks too marketing-y).
- Don't animate transitions beyond a 100–150ms fade on `button.active` state.
- Don't introduce gradients or glow — keep it utilitarian.

## See

- Full starter: `assets/image-tool.html`
- Source reference examples: pixel blend canvas tool, workdir browser with thumb grid.
