# Coding Conventions

**Analysis Date:** 2026-06-24

## Overview

This is a static HTML/CSS site — three pages sharing one stylesheet. There is no JavaScript framework, no bundler, no TypeScript, and no server-side code. All conventions are HTML and CSS authoring conventions.

## Naming Patterns

**Files:**
- Lowercase kebab-case for all files: `index.html`, `docs.html`, `glossary.html`, `style.css`
- Page filenames match their nav label (Story → `index.html`, Docs → `docs.html`, Glossary → `glossary.html`)

**CSS Classes:**
- BEM-inspired kebab-case: `.site-header`, `.header-inner`, `.panel-grid`, `.chapter-alt`
- Block classes are noun-based: `.panel`, `.bubble`, `.chapter`, `.primitive-card`
- Modifier classes use adjective suffixes appended with a hyphen: `.panel-tall`, `.panel-wide`, `.panel-highlight`, `.panel-splash`, `.bubble-right`, `.bubble-left`, `.bubble-top`
- State classes use adjective names: `.active`, `.dark-scene`
- Page-scoped wrapper classes prefix content with page name: `.manga-main`, `.docs-main`, `.glossary-main`

**HTML IDs:**
- Used only for anchor targets in `glossary.html`: `#section-o`, `#section-s`, `#glossary-body`, `#glossary-search`
- kebab-case

**Data Attributes:**
- Used in `glossary.html` for search filtering: `data-term="context window context engineering"` — space-separated keywords on `.glossary-entry` elements

## HTML Structure

**Page template:**
Every page shares an identical `<header class="site-header">` and `<footer class="site-footer">` block. The shared stylesheet `style.css` is the only external resource linked.

**Semantic elements used:**
- `<header>`, `<nav>`, `<main>`, `<footer>`, `<section>`, `<ul>`, `<h1>`–`<h3>`, `<strong>`, `<em>`, `<code>`, `<pre>`

**Indentation:**
- 2-space indentation throughout all HTML files
- Inline styles used sparingly and only for data-driven values (e.g., trace bar widths and colors in `index.html` lines 241–250 where each bar has a unique width/color that cannot be expressed as a reusable class)

**Active nav link:**
- The current page's `<a>` tag carries class `active` in the nav: `<a href="index.html" class="nav-link active">`

## CSS Style

**Custom Properties:**
All design tokens are defined as CSS custom properties on `:root` in `style.css` lines 5–24:
- Colors: `--ink`, `--paper`, `--panel-bg`, `--accent`, `--accent-light`, `--accent-dark`, `--warn`, `--danger`, `--success`, `--manga-red`, `--manga-yellow`
- Typography: `--font-sans`, `--font-mono`, `--font-manga`
- Panel chrome: `--panel-border`, `--panel-shadow`, `--caption-bg`, `--caption-text`

**Always use custom properties for colors.** Never use hex literals in rule declarations; define new tokens in `:root` if a new color is needed.

**Reset:**
Universal box-sizing reset on line 26: `*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }`

**Organization:**
The stylesheet is divided into named sections with block comments:
```css
/* ============================================================
   SECTION NAME
   ============================================================ */
```
Sections in order: root/reset, HEADER, MANGA MAIN (with subsections), FOOTER, DOCS PAGE, GLOSSARY PAGE, RESPONSIVE.

**Responsive breakpoints:**
- Mobile-first via `@media (min-width: 640px)` for show/hide of subtitle
- Collapse at `@media (max-width: 768px)` for docs sidebar
- Collapse at `@media (max-width: 600px)` for multi-column grids
- Grid columns use `repeat(auto-fit, minmax(..., 1fr))` for natural responsiveness without breakpoints

**Typography scale:**
- `clamp()` is used for responsive headings: `font-size: clamp(3rem, 10vw, 6rem)` (splash title), `font-size: clamp(1.5rem, 5vw, 2.5rem)` (chapter titles)
- Body text: 0.85–0.95rem range for content, 0.75–0.8rem for captions/labels

**Pseudo-elements:**
- Speech bubble tails are implemented with `::before` / `::after` pseudo-elements using border tricks (lines 391–425)
- List markers replaced with `::before` content (`'→ '`, `'✓'`, `'✗'`, `'★'`)

## Code Blocks

Code samples embedded in HTML use `<div class="code-block"><pre>...</pre></div>`. Syntax highlighting uses a single class: `<span class="code-comment">` for comments (renders as `#64748b` on dark background). No syntax highlighting library is used.

## Inline Styles

Inline `style` attributes are used only where the value is unique per element and cannot be expressed as a reusable class — specifically for trace bar widths and background colors in the Waterfall diagram in `index.html`. All other styling uses classes.

## Comments

- HTML section comments use uppercase labels: `<!-- HEADER -->`, `<!-- CHAPTER 1 -->`, `<!-- TRACES -->`
- CSS section comments use the full-width divider format shown above
- No inline rationale comments; structure is self-documenting

## Error Handling

Not applicable — static site with no runtime logic.

## Logging

Not applicable — no JavaScript or server-side code.

---

*Convention analysis: 2026-06-24*
