# Landing Page Style

Bright, image/video-driven product marketing pages. For AI tool sites, SaaS landing pages, product launches. Source aesthetic: artguru.ai, runway.ml, midjourney.com — visually loud, conversion-focused.

## Contents

- [Design tokens](#design-tokens)
- [Typography](#typography)
- [Layout](#layout)
- [Required structural elements (in order)](#required-structural-elements-in-order)
- [Component snippets](#component-snippets)
  - [Hero with gradient CTA](#hero-with-gradient-cta)
  - [Before/After slider (visual centerpiece)](#beforeafter-slider-visual-centerpiece)
  - [Feature card with imagery](#feature-card-with-imagery)
  - [Tool link cloud (footer / SEO grid)](#tool-link-cloud-footer--seo-grid)
- [Patterns](#patterns)
- [Don't](#dont)
- [See](#see)

## Design tokens

```css
:root {
  /* Light base, but content does the heavy lifting */
  --bg: #ffffff;
  --bg-tint: #f8f7ff;       /* section alternation */
  --bg-dark: #0b0b14;       /* hero / showcase dark sections */

  --fg: #0b0b14;
  --muted: #6b6f7d;
  --border: #ececef;

  /* Vivid accent — landing pages need ONE strong accent */
  --accent: #6d28d9;        /* violet 700, default */
  --accent-hover: #5b21b6;
  --accent-soft: #f3e8ff;
  --accent-grad-1: #6d28d9;
  --accent-grad-2: #ec4899; /* pink, for gradient CTA */

  /* Type ramp */
  --display: clamp(40px, 6vw, 84px);  /* hero h1 */
  --h2: clamp(28px, 4vw, 48px);
  --h3: 22px;
  --body: 17px;             /* slightly larger than reports */

  --radius-lg: 24px;
  --radius-md: 16px;
}
```

**Accent palette alternatives** (always pick ONE bold color, never multiple):
- Violet→pink (creative tools): `#6d28d9` → `#ec4899`
- Cyan→blue (data/dev tools): `#06b6d4` → `#3b82f6`
- Orange→red (consumer/social): `#f97316` → `#ef4444`
- Green→teal (productivity/finance): `#10b981` → `#0891b2`
- Monochrome (luxury/serious): pure black `#000` with subtle grey accents

## Typography

**Default: standard sans stack, no external fonts loaded.** Get visual character from size, weight, letter-spacing — not exotic font choices.

```css
body {
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "PingFang SC", "Microsoft YaHei", "Segoe UI", system-ui, sans-serif;
  font-size: var(--body);
  line-height: 1.6;
  color: var(--fg);
}
h1, h2 {
  font-family: inherit;
  font-weight: 700;
  letter-spacing: -0.03em;   /* tight tracking on big text reads as "designed" */
  line-height: 1.05;
}
```

For the hero emphasis (the one word that needs to pop), don't reach for italic serif — use the **gradient + weight** treatment instead:

```css
.hero h1 .accent {
  background: linear-gradient(135deg, var(--accent-grad-1), var(--accent-grad-2));
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
```

**Only use a display font** if the user asks for one specifically ("用衬线", "magazine feel") AND the page is pure-Latin (no Chinese). In that case the cleanest pairings are `Fraunces` / `Instrument Serif` for h1+h2 only, body stays sans. Always document the choice in a comment so it's easy to swap back.

## Layout

```css
body { margin: 0; }
.section {
  padding: 96px 24px;
  max-width: 1280px;
  margin: 0 auto;
}
.section.full-bleed {
  max-width: none;
  padding: 96px 0;
}
.section.dark {
  background: var(--bg-dark);
  color: white;
  max-width: none;
}
```

- Sections alternate: light / tinted / dark / light for visual rhythm.
- Hero is **full-bleed**, often with a video or large image background.
- Max content width 1280px; allow images to break out wider when impactful.

## Required structural elements (in order)

1. **Sticky thin nav** at top: logo left, 3–5 links center, primary CTA right.
2. **Hero**: oversized headline (large size + tight letter-spacing, standard sans), subline, two CTAs (primary gradient + secondary outline), supporting media (before/after, autoplay loop, or product screenshot).
3. **Social proof strip**: client logos or "used by N+ creators" with avatars.
4. **Feature sections** (3–5): each is a side-by-side or stacked block with image + text. Alternate sides for rhythm.
5. **Showcase grid**: gallery of outputs / case studies — visual heavy.
6. **Pricing or CTA section** (dark background): one big call to action.
7. **Footer**: tool category link clouds (heavy SEO content for AI tool sites), social icons, copyright.

## Component snippets

### Hero with gradient CTA
```html
<section class="hero">
  <h1>One-click clarity for <span class="accent">every</span> photo</h1>
  <p class="lead">Upscale, restore, denoise — professional-grade AI in one place.</p>
  <div class="cta-row">
    <a class="btn-primary" href="#">Enhance now →</a>
    <a class="btn-ghost" href="#">See examples</a>
  </div>
</section>
```
```css
.hero h1 .accent {
  background: linear-gradient(135deg, var(--accent-grad-1), var(--accent-grad-2));
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
.btn-primary {
  background: linear-gradient(135deg, var(--accent-grad-1), var(--accent-grad-2));
  color: white;
  padding: 16px 28px;
  border-radius: 999px;
  font-weight: 600;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 32px -8px var(--accent);
}
.btn-ghost {
  border: 1.5px solid var(--fg);
  padding: 14.5px 28px;
  border-radius: 999px;
  text-decoration: none;
  color: var(--fg);
  font-weight: 600;
}
```

### Before/After slider (visual centerpiece)
- Two images stacked, top one clipped by a draggable line.
- Common on AI image tool sites. Use vanilla JS `input[type=range]` to control `clip-path: inset(0 X% 0 0)`.

### Feature card with imagery
```html
<div class="feature-row">
  <div class="feature-text">
    <h2>Restore old memories</h2>
    <p>Fix faded, blurred, or torn photos in seconds.</p>
    <a class="link-arrow" href="#">Try restore →</a>
  </div>
  <div class="feature-media">
    <img src="..." alt="">
  </div>
</div>
```
```css
.feature-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 64px;
  align-items: center;
  margin: 80px 0;
}
.feature-row:nth-child(even) > .feature-text { order: 2; }
.feature-media img {
  width: 100%;
  border-radius: var(--radius-lg);
  box-shadow: 0 32px 64px -16px rgba(0,0,0,0.15);
}
@media (max-width: 800px) {
  .feature-row { grid-template-columns: 1fr; gap: 32px; }
  .feature-row:nth-child(even) > .feature-text { order: 0; }
}
```

### Tool link cloud (footer / SEO grid)
```html
<div class="link-cloud">
  <h3>AI Photo Enhancement</h3>
  <div class="links">
    <a href="#">Photo Enhancer</a>
    <a href="#">Restore Old Photo</a>
    <a href="#">Unblur Image</a>
    <!-- ... -->
  </div>
</div>
```
```css
.link-cloud .links {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 16px;
}
.link-cloud .links a {
  font-size: 14px;
  color: var(--muted);
  text-decoration: none;
}
.link-cloud .links a:hover {
  color: var(--accent);
}
```

## Patterns

- **One bold accent** — never two. The gradient on the CTA button is enough excitement.
- **Italic serif on a single emphasized word** is tempting but skip it — use a `<span class="accent">` with the brand gradient on the word that needs to pop. Same impact, no mixed-font ugliness.
- **Generous vertical rhythm**: 96px section padding, 80px between feature rows. Don't cram.
- **Image-heavy** — landing pages live or die by visuals. Use placeholder gradients (`linear-gradient(135deg, var(--accent-grad-1), var(--accent-grad-2))`) where actual imagery isn't supplied.
- **Tool link cloud in footer** is essential for AI tool sites (SEO + discovery).

## Don't

- Don't load Google Fonts / Adobe Fonts by default. The standard stack works; reach for a display font only if explicitly asked AND the page has no Chinese.
- Don't introduce more than 2 accent colors. The gradient on the CTA button is your one moment of color drama.
- Don't make sections feel cramped. If in doubt, increase padding.
- Don't use rounded rectangles smaller than 16px for buttons/cards — landing pages live in big-radius land. CTA pills should be `999px` (fully rounded).
- Don't fill the page edge-to-edge with text. Max-width 1280px with generous margins.

## See

- Full starter: `assets/landing-page.html`
- Reference: artguru.ai, midjourney.com home, runway.ml
