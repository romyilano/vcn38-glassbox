# Requirements — v1.0: GitHub Pages + AI Panel Generation

## v1 Requirements

### Site Structure (GitHub Pages)

- [ ] **SITE-01**: All HTML and CSS files (`index.html`, `docs.html`, `glossary.html`, `style.css`) are moved to a `docs/` directory
- [ ] **SITE-02**: All intra-site navigation links and asset references (`href`, `src`) use correct relative paths after the move
- [ ] **SITE-03**: The site serves correctly from `docs/` (no broken links, no 404s on any page)

### Panel Image Generation

- [ ] **GEN-01**: `scripts/generate_panels.py` loads `FAL_API_KEY` and `FAL_MODEL` from `.env.local` in the project root
- [ ] **GEN-02**: Script parses each `.panel` div in `docs/index.html` and extracts text content from `.bubble`, `.caption`, `.sfx`, `.char-torso`, and scene-description elements
- [ ] **GEN-03**: Script crafts a New Yorker-style image prompt from each panel's extracted text (single-panel ink cartoon, black-and-white line art, caption-driven)
- [ ] **GEN-04**: Script calls the fal.ai API using `FAL_MODEL` and saves each generated image to `docs/panels/panel-<N>.png`
- [ ] **GEN-05**: Script rewrites each `.panel-scene` in `docs/index.html` to contain an `<img>` tag pointing to the saved panel image, preserving elements outside `.panel-scene` (captions, SFX, bubbles outside the scene)
- [ ] **GEN-06**: Script is idempotent — re-running it regenerates images and updates the HTML without leaving orphaned markup or broken references

### Local Project Skill

- [ ] **SKILL-01**: `.claude/skills/manga-panels-update/SKILL.md` exists and documents when and how to invoke the generation script
- [ ] **SKILL-02**: Skill describes the New Yorker prompt style used, the expected fal.ai output, and how to tune results (model choice, prompt additions)

## Future Requirements (deferred)

- Automated GitHub Actions workflow to regenerate panels on push
- Dark mode support for generated images
- Per-chapter style variation (different cartoon styles per chapter)
- PDF export of the generated manga

## Out of Scope

- Server-side generation — the script is a local pre-deploy step only
- Modifying the global `educational-manga-generator` skill
- Changing the HTML chapter structure, CSS design system, or non-panel content
- Automating GitHub Pages configuration (done once in GitHub Settings UI)
- `docs.html` and `glossary.html` panel generation (they have no `.panel` manga panels)

## Traceability

| REQ-ID | Phase | Status |
|--------|-------|--------|
| SITE-01 | Phase 1 | pending |
| SITE-02 | Phase 1 | pending |
| SITE-03 | Phase 1 | pending |
| GEN-01 | Phase 2 | pending |
| GEN-02 | Phase 2 | pending |
| GEN-03 | Phase 2 | pending |
| GEN-04 | Phase 2 | pending |
| GEN-05 | Phase 2 | pending |
| GEN-06 | Phase 2 | pending |
| SKILL-01 | Phase 2 | pending |
| SKILL-02 | Phase 2 | pending |
