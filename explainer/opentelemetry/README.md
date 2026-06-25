# OpenTelemetry — A Manga Explainer

A 12-page black-and-white manga that explains [OpenTelemetry](../../docs.html) for AI
agents, drawn from the VCN #38 Glass Box docs. Two recurring characters — **Kenji**,
a worried developer, and **Otel-Sensei**, a wise mentor — walk through the concepts one
chapter per page.

| # | Chapter | # | Chapter |
|---|---------|---|---------|
| 01 | The Black Box | 07 | Spans |
| 02 | Enter OpenTelemetry | 08 | Metrics |
| 03 | Separation of Concerns | 09 | Logs |
| 04 | Why Agents Are Different | 10 | The Collector |
| 05 | The Pipeline | 11 | OpenInference |
| 06 | Traces | 12 | The Glass Box |

```
explainer/opentelemetry/
├── generate_manga.py   # generates the 12 pages AND builds the site
├── index.html          # the explainer site (generated)
├── style.css           # standalone styling (generated)
└── images/             # page-01.jpg … page-12.jpg
```

## View it locally

The site is plain static HTML — no build step. Either open the file directly:

```bash
open explainer/opentelemetry/index.html
```

…or serve the folder (recommended, so lazy-loaded images resolve cleanly):

```bash
cd explainer/opentelemetry
python3 -m http.server 8000
# then open http://localhost:8000
```

## Regenerate the pages

The committed images are ready to view as-is. To regenerate them (or fill in any
missing page), run the script from the repo root:

```bash
python explainer/opentelemetry/generate_manga.py
```

It needs two values, read from `.env.local` at the repo root (gitignored):

| Variable | Required | Default |
|----------|----------|---------|
| `FAL_API_KEY` | yes | — (falls back to `FAL_KEY`) |
| `FAL_MODEL` | no | `fal-ai/flux/schnell` |

```bash
# .env.local  (repo root)
FAL_API_KEY=your-fal-key-here
FAL_MODEL=fal-ai/flux/schnell
```

The script is **idempotent**: existing images in `images/` are skipped, so a re-run only
generates missing pages and then rewrites `index.html` / `style.css`. To force a single
page to regenerate, delete its file (e.g. `rm images/page-11.jpg`) and re-run.

> The `PAGES` list in `generate_manga.py` is the single source of truth — it drives both
> image generation and the generated HTML. Edit a chapter's prompt or body text there and
> re-run to rebuild.
