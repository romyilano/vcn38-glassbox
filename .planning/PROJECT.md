# VCN #38 Glass Box — Manga Explainer Site

## What This Is

A static educational manga site explaining observability for AI agents (OTel, OpenInference, tracing), built for VCN meetup #38 at Frontier Tower. Three pages: a manga story explainer with 6 chapters, a reference docs page, and a searchable glossary. Deployed as a GitHub Pages site.

## Core Value

Make the Glass Box concept instantly graspable for developers at VCN #38 — the manga story is the entry point that turns a dense technical topic into something you read in 5 minutes.

## Current Milestone: v1.0 — GitHub Pages + AI Panel Generation

**Goal:** Move site to `docs/` for GitHub Pages deployment and replace CSS-drawn manga panels with New Yorker-style AI-generated cartoons via fal.ai.

**Target features:**
- Restructure all web files under `docs/` for GitHub Pages serve-from-folder deployment
- Python script that reads panel text from `index.html`, generates New Yorker-style cartoons via fal.ai, and rewrites panel HTML with generated images
- Local project skill `manga-panels-update` for rerunning image generation

## Requirements

### Validated

- ✓ Manga story page (`index.html`) — 6 chapters: black box problem, observability, OTel primitives, SaaS vs. self-hosted, OpenInference, Glass Box
- ✓ Reference docs page (`docs.html`) — full OTel concepts, quickstart, backend options (Jaeger, Phoenix, Grafana)
- ✓ Searchable glossary page (`glossary.html`) — A–Z terms with client-side JavaScript search
- ✓ Shared CSS design system (`style.css`) — manga panels, speech bubbles, code blocks, responsive grid, CSS custom properties

### Active

- [ ] All HTML/CSS files live under `docs/` for GitHub Pages deployment
- [ ] Navigation and asset links work correctly after the restructure
- [ ] `scripts/generate_panels.py` extracts panel text, calls fal.ai, saves images, rewrites panel HTML
- [ ] Local skill `.claude/skills/manga-panels-update/SKILL.md` documents how to regenerate panels

### Out of Scope

- Server-side logic — this is a static site, all generation happens locally before deploy
- Modifying the global `educational-manga-generator` skill — local project skill only
- CSS/layout changes — the HTML chapter/panel structure stays intact; only `.panel-scene` content changes
- Automating GitHub Pages configuration — manual step in GitHub settings

## Context

- Deployed as GitHub Pages static site; GitHub Pages can serve from a `docs/` folder on the main branch
- `FAL_API_KEY` and `FAL_MODEL` are in `.env.local` (gitignored, never committed)
- The existing CSS has a complete manga panel design system — structure stays, only the inner `.panel-scene` divs get replaced with `<img>` tags
- New Yorker cartoon style: single-panel ink cartoons, caption-driven humor, black-and-white line art
- `fal-client` Python package is the standard SDK for fal.ai model calls
- `python-dotenv` reads `.env.local`; `beautifulsoup4` parses the HTML

## Constraints

- **Static only**: No server runtime — generation script runs locally before deploy
- **No framework**: Vanilla HTML/CSS/JS, no build step
- **Secret management**: `FAL_API_KEY` stays in `.env.local`, never committed
- **Idempotent script**: Rerunning `generate_panels.py` must not break panel HTML structure

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Python for generator script | `fal-client` + `python-dotenv` + `beautifulsoup4` — mature, minimal | — Pending |
| Local project skill only | Don't modify global `educational-manga-generator` skill | ✓ Good |
| New Yorker cartoon style | Single-panel ink style fits small panel sizes; caption-driven matches the existing caption structure | — Pending |
| `docs/` folder structure | GitHub Pages can serve from `/docs` on main branch — no separate branch needed | — Pending |

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition** (via `/gsd-transition`):
1. Requirements invalidated? → Move to Out of Scope with reason
2. Requirements validated? → Move to Validated with phase reference
3. New requirements emerged? → Add to Active
4. Decisions to log? → Add to Key Decisions
5. "What This Is" still accurate? → Update if drifted

**After each milestone** (via `/gsd-complete-milestone`):
1. Full review of all sections
2. Core Value check — still the right priority?
3. Audit Out of Scope — reasons still valid?
4. Update Context with current state

---
*Last updated: 2026-06-24 after v1.0 initialization*
