# Testing Patterns

**Analysis Date:** 2026-06-24

## Test Framework

**Runner:** None

No test framework, test runner, or assertion library is present in this project. There is no `package.json`, no `jest.config.*`, no `vitest.config.*`, no `*.test.*` files, and no `*.spec.*` files.

**Run Commands:**
```bash
# No test commands available
```

## Test File Organization

No test files exist. The project contains only:
- `index.html` — main manga story page
- `docs.html` — documentation page
- `glossary.html` — glossary page
- `style.css` — shared stylesheet

## Coverage

**Requirements:** None enforced

**Coverage tooling:** None

## Test Types

**Unit Tests:** Not used

**Integration Tests:** Not used

**E2E Tests:** Not used

**Visual/Manual Testing:**
The only testing approach in this project is manual browser inspection. The site is static HTML/CSS with no interactivity beyond the glossary search input (which relies on a `data-term` attribute pattern for filtering but has no accompanying script tag visible in the explored files).

## Adding Tests

If tests are introduced to this project, the most applicable patterns for a static HTML site would be:

**Visual regression testing:**
- Tool: Playwright or Cypress with screenshot comparison
- Config file location: project root
- Test file location: `tests/` or `__tests__/` at project root

**Accessibility testing:**
- Tool: axe-core with Playwright
- Validates semantic HTML structure and ARIA usage

**Link checking:**
- Tool: `lychee` or `broken-link-checker` CLI
- Validates internal links between `index.html`, `docs.html`, `glossary.html`

**HTML validation:**
- Tool: `html-validate` npm package
- Config: `.htmlvalidate.json` at project root

---

*Testing analysis: 2026-06-24*
