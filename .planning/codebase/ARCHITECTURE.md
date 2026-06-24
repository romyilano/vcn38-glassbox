<!-- refreshed: 2026-06-24 -->
# Architecture

**Analysis Date:** 2026-06-24

## System Overview

```text
┌─────────────────────────────────────────────────────────────┐
│                     Browser (no server)                      │
├──────────────────┬──────────────────┬───────────────────────┤
│   index.html     │   docs.html      │   glossary.html       │
│  (manga story)   │  (reference doc) │  (searchable terms)   │
└────────┬─────────┴────────┬─────────┴──────────┬────────────┘
         │                  │                     │
         └──────────────────┼─────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                      style.css                               │
│         Shared stylesheet — all visual presentation          │
└─────────────────────────────────────────────────────────────┘
```

## Component Responsibilities

| Component | Responsibility | File |
|-----------|----------------|------|
| Story page | 6-chapter manga explainer — the narrative entry point for the event | `index.html` |
| Docs page | Reference documentation for OTel and OpenInference concepts | `docs.html` |
| Glossary page | Searchable A–Z term definitions; contains the only JavaScript | `glossary.html` |
| Stylesheet | All layout, typography, manga panel styles, responsive CSS | `style.css` |

## Pattern Overview

**Overall:** Static multi-page site (MPA) — no framework, no build step, no server.

**Key Characteristics:**
- Three HTML pages share one stylesheet via `<link rel="stylesheet" href="style.css">`
- Navigation is plain `<a href="...">` links between sibling HTML files
- The only JavaScript is an inline `<script>` in `glossary.html` for client-side search filtering
- No JavaScript framework, bundler, or transpiler
- No external CSS framework — all styles are bespoke in `style.css`

## Layers

**Presentation (HTML):**
- Purpose: Structure and content for each page
- Location: `index.html`, `docs.html`, `glossary.html`
- Contains: Semantic HTML, BEM-style class names, inline SVG-equivalent CSS visuals
- Depends on: `style.css`
- Used by: Browsers directly (file:// or static host)

**Styling (CSS):**
- Purpose: All visual presentation including manga panel layout, speech bubbles, code blocks, responsive grid
- Location: `style.css`
- Contains: CSS custom properties (`:root` variables), component styles, layout utilities
- Depends on: Nothing
- Used by: All three HTML files

**Behaviour (Inline JS):**
- Purpose: Live search filtering on the glossary page
- Location: `glossary.html` lines 378–395
- Contains: Single `input` event listener that filters `.glossary-entry` elements by `data-term` and text content
- Depends on: DOM elements `#glossary-search`, `.glossary-entry`, `.alpha-section`
- Used by: Glossary page only

## Data Flow

### Page Navigation

1. User opens `index.html` (manga story entry point)
2. Header `<nav>` links navigate to `docs.html` or `glossary.html`
3. Each page is a full HTML document load — no client-side routing

### Glossary Search

1. User types in `#glossary-search` input (`glossary.html:379`)
2. `input` event fires inline handler (`glossary.html:383`)
3. Each `.glossary-entry` shown/hidden based on `data-term` or `textContent` match (`glossary.html:385–389`)
4. Each `.alpha-section` shown/hidden if it contains any visible entries (`glossary.html:390–393`)

**State Management:**
- No persistent state. No localStorage, cookies, or server state. Glossary filter resets on page reload.

## Key Abstractions

**Manga Panel System:**
- Purpose: Visual grid of styled `<div>` panels mimicking manga comic layout
- Examples: `.panel`, `.panel-grid.grid-2`, `.panel-tall`, `.panel-wide` in `index.html`
- Pattern: CSS Grid-based layout defined in `style.css`; panels are plain `<div>` blocks

**CSS Custom Properties:**
- Purpose: Design token system for colors, fonts, and spacing
- Examples: `--ink`, `--paper`, `--accent`, `--font-manga` defined in `style.css:1–20`
- Pattern: All colors and fonts referenced via `var(--token)` throughout `style.css`

**Semantic Document Sections:**
- Purpose: Self-contained page sections (chapters, doc sections, glossary alphabet sections)
- Examples: `<section class="chapter">` in `index.html`, `<section id="what-is-otel" class="doc-section">` in `docs.html`
- Pattern: Each section is independently styled and ID-anchored for in-page navigation

## Entry Points

**Story (primary):**
- Location: `index.html`
- Triggers: Direct browser open or link from event materials
- Responsibilities: Six-chapter manga explainer covering black-box problem, observability, OTel primitives, SaaS vs. self-hosted, OpenInference, and the Glass Box concept

**Docs:**
- Location: `docs.html`
- Triggers: Nav link from any page
- Responsibilities: Reference documentation with sidebar nav; covers OTel architecture, primitives, collector, OpenInference, quickstart, and backend options (Jaeger, Phoenix, Grafana)

**Glossary:**
- Location: `glossary.html`
- Triggers: Nav link from any page
- Responsibilities: Searchable term definitions; all JavaScript lives here

## Architectural Constraints

- **Threading:** Single-threaded browser JS; one event listener, no async operations
- **Global state:** None — no module-level singletons, no shared mutable state across pages
- **Circular imports:** Not applicable (no module system)
- **No build step:** Files are served as-is; no compilation, bundling, or transpilation required
- **No external dependencies:** No CDN links, no npm packages, no web fonts loaded from remote (system fonts only)

## Anti-Patterns

### Inline Script in HTML

**What happens:** The glossary search logic is in a `<script>` block at the bottom of `glossary.html` (lines 378–395) rather than a separate `.js` file.
**Why it's wrong:** Makes JavaScript harder to find, test, or reuse; couples behaviour to markup.
**Do this instead:** Extract to `glossary.js` and reference with `<script src="glossary.js"></script>`.

## Error Handling

**Strategy:** None — static site with no server requests or async operations. The only failure mode is a missing file (404), handled by the browser.

**Patterns:**
- No try/catch blocks
- No error boundaries

## Cross-Cutting Concerns

**Linking:** All inter-page links are relative hrefs (`href="docs.html"`, `href="glossary.html"`)
**Active nav state:** Each page manually sets `class="nav-link active"` on its own nav item
**Responsive design:** Handled entirely in `style.css` via media queries and CSS Grid

---

*Architecture analysis: 2026-06-24*
