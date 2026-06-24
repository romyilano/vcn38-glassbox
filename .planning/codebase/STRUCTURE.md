# Codebase Structure

**Analysis Date:** 2026-06-24

## Directory Layout

```
vcn38_glassbox/
├── index.html        # Manga story — primary entry point (584 lines)
├── docs.html         # OTel reference documentation (489 lines)
├── glossary.html     # Searchable term glossary (398 lines)
├── style.css         # Shared stylesheet for all pages (1419 lines)
├── README.md         # Project description and event links
├── .planning/
│   └── codebase/     # GSD codebase map documents
├── .claude/
│   └── settings.local.json
└── .gitignore
```

## Directory Purposes

**.planning/codebase/:**
- Purpose: GSD codebase map documents used by planning and execution agents
- Contains: ARCHITECTURE.md, STRUCTURE.md, and other analysis files
- Key files: `ARCHITECTURE.md`, `STRUCTURE.md`

**.claude/:**
- Purpose: Claude Code project configuration
- Contains: `settings.local.json`

## Key File Locations

**Entry Points:**
- `index.html`: Primary page — manga-style explainer covering the full Glass Box concept across 6 chapters
- `docs.html`: Reference documentation with sidebar navigation for OTel concepts
- `glossary.html`: Searchable glossary; the only page with JavaScript

**Styling:**
- `style.css`: Single shared stylesheet — all layout, component styles, manga panel system, CSS design tokens, and responsive rules live here

**JavaScript:**
- `glossary.html` lines 378–395: Inline `<script>` block — the only JavaScript in the project; implements live search filtering

**Project Documentation:**
- `README.md`: Event description, Luma event link, and project overview

## Naming Conventions

**Files:**
- Lowercase with `.html` extension for all pages
- Page names match their nav label: `index.html` (Story), `docs.html` (Docs), `glossary.html` (Glossary)

**CSS Classes:**
- BEM-influenced kebab-case: `.manga-main`, `.panel-grid`, `.chapter-title`, `.site-header`
- Grid variants use modifier suffix: `.grid-2`, `.grid-3`, `.grid-1`
- State classes use adjective suffix: `.panel-tall`, `.panel-wide`, `.panel-highlight`, `.chapter-alt`
- Character classes: `.character.dev`, `.character.mentor`

**CSS Custom Properties:**
- All tokens defined in `:root` in `style.css` lines 1–20
- Color tokens: `--ink`, `--paper`, `--accent`, `--accent-light`, `--accent-dark`, `--warn`, `--danger`, `--success`, `--manga-red`, `--manga-yellow`
- Font tokens: `--font-sans`, `--font-mono`, `--font-manga`

**HTML IDs:**
- Used for in-page anchor navigation on `docs.html` (e.g., `id="what-is-otel"`, `id="otel-architecture"`, `id="quickstart"`)
- Used for JS targeting on `glossary.html` (e.g., `id="glossary-search"`)

## Where to Add New Code

**New page:**
- Create as `[pagename].html` in the project root
- Add `<link rel="stylesheet" href="style.css">` in `<head>`
- Copy the shared `<header>` and `<footer>` markup from any existing page
- Add a nav link in all three existing pages' `<nav class="main-nav">` blocks

**New styles:**
- Add to `style.css` in a clearly commented section
- Define new color or font tokens in the `:root` block at the top of `style.css`
- Follow the existing kebab-case class naming

**New JavaScript:**
- For page-specific behaviour: add an inline `<script>` at the bottom of the relevant HTML file (following the pattern in `glossary.html`)
- For shared behaviour: create a new `[name].js` file and reference with `<script src="[name].js">` in each page that needs it

**New glossary terms:**
- Add `.glossary-entry` elements within the appropriate `.alpha-section` in `glossary.html`
- Set `data-term="[term]"` on each entry for search indexing

## Special Directories

**.planning/:**
- Purpose: GSD planning artifacts and codebase maps
- Generated: By GSD commands
- Committed: Yes (tracked in git)

**.git/:**
- Purpose: Git version control
- Generated: Yes
- Committed: N/A

---

*Structure analysis: 2026-06-24*
