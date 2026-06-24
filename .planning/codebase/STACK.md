# Technology Stack

**Analysis Date:** 2026-06-24

## Languages

**Primary:**
- HTML5 - Page structure for all three site pages (`index.html`, `docs.html`, `glossary.html`)
- CSS3 - All styling via custom properties and layout (`style.css`)

**Secondary:**
- None detected

## Runtime

**Environment:**
- Static files — no server runtime required
- Served directly from the filesystem or any static file host

**Package Manager:**
- None — no package.json, requirements.txt, or other manifest detected
- Lockfile: Not applicable

## Frameworks

**Core:**
- None — vanilla HTML and CSS only, no JavaScript framework

**Testing:**
- None detected

**Build/Dev:**
- None — no build step required; files are served as-is

## Key Dependencies

**Critical:**
- None — zero external dependencies
- System fonts only: `'Segoe UI'`, `system-ui`, `-apple-system` (sans-serif stack defined in `style.css`)
- Monospace stack: `'JetBrains Mono'`, `'Fira Code'`, `Consolas` (referenced in `style.css`, loaded from system)
- Display/manga stack: `'Impact'`, `'Arial Black'` (referenced in `style.css`, loaded from system)

**Infrastructure:**
- None

## Configuration

**Environment:**
- `.env.local` file present — gitignored; contents not read
- No runtime configuration consumed by the static site itself

**Build:**
- No build config files

## Platform Requirements

**Development:**
- Any text editor
- Any browser for preview

**Production:**
- Any static file host (e.g., GitHub Pages, Netlify, S3)
- No server-side processing required

---

*Stack analysis: 2026-06-24*
