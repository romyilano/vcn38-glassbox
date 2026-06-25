# Roadmap: VCN #38 Glass Box — Manga Explainer Site

## Overview

Two phases deliver the v1.0 milestone: first restructure the site under `docs/` so GitHub Pages can serve it, then build and document the Python script that generates New Yorker-style AI panel images via fal.ai and replaces the CSS placeholders in the HTML.

## Phases

**Phase Numbering:**
- Integer phases (1, 2, 3): Planned milestone work
- Decimal phases (2.1, 2.2): Urgent insertions (marked with INSERTED)

Decimal phases appear between their surrounding integers in numeric order.

- [ ] **Phase 1: Site Restructure** - Move all web files into `docs/` and verify GitHub Pages compatibility
- [ ] **Phase 2: Panel Generator** - Build the fal.ai generation script and document it as a local project skill

## Phase Details

### Phase 1: Site Restructure
**Goal**: The site lives under `docs/` and GitHub Pages can serve it without broken links
**Depends on**: Nothing (first phase)
**Requirements**: SITE-01, SITE-02, SITE-03
**Success Criteria** (what must be TRUE):
  1. `docs/index.html`, `docs/docs.html`, `docs/glossary.html`, and `docs/style.css` exist and the root no longer holds the old copies
  2. Navigating between all three pages produces no broken links or missing assets
  3. Opening the site from `docs/` in a local browser shows the manga, reference, and glossary pages rendering correctly
**Plans**: TBD

### Phase 2: Panel Generator
**Goal**: Running `scripts/generate_panels.py` replaces every manga panel's placeholder content with a fal.ai-generated New Yorker-style image, and the project skill documents how to invoke and tune it
**Depends on**: Phase 1
**Requirements**: GEN-01, GEN-02, GEN-03, GEN-04, GEN-05, GEN-06, SKILL-01, SKILL-02
**Success Criteria** (what must be TRUE):
  1. Running `python scripts/generate_panels.py` (with `.env.local` present) saves panel images to `docs/panels/panel-<N>.png` and updates each `.panel-scene` in `docs/index.html` with the corresponding `<img>` tag
  2. Re-running the script produces fresh images without leaving orphaned markup or broken `src` references
  3. `.claude/skills/manga-panels-update/SKILL.md` exists and a developer can follow it to rerun generation, change the model, and tweak the prompt style without reading the script source
**UI hint**: yes

## Progress

**Execution Order:**
Phases execute in numeric order: 1 → 2

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Site Restructure | 0/TBD | Not started | - |
| 2. Panel Generator | 0/TBD | Not started | - |
