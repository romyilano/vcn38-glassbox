#!/usr/bin/env python3
"""
OpenTelemetry Manga Explainer — generate a 12-page manga that explains
OpenTelemetry (from docs.html) via fal.ai, then build a self-contained
explainer website around the pages.

Single source of truth: the PAGES list below drives both image generation
and the generated index.html. Re-running is idempotent — existing images
are skipped, so a re-run only fills in missing pages and rewrites the site.

Config (read from .env.local, then .env, then process env):
    FAL_API_KEY  (or FAL_KEY)   — required, your fal.ai key
    FAL_MODEL    (or FAL_KEY_MODEL) — optional, defaults to fal-ai/flux/schnell

This is a private generator: it lives in scripts/ (not served by GitHub
Pages) and writes the site into docs/explainer/opentelemetry/.

Usage:
    python scripts/generate_manga.py
"""
import os
import json
import time
import ssl
import html as html_lib
import urllib.request
import urllib.error

try:
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(SCRIPT_DIR)  # repo root (parent of scripts/)
# Output goes into the public site dir served by GitHub Pages.
BASE = os.path.join(REPO, 'docs', 'explainer', 'opentelemetry')
IMG_DIR = os.path.join(BASE, 'images')

# ── 1. ENV ──────────────────────────────────────────────────────────────────


def load_env(path):
    env = {}
    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    k, _, v = line.partition('=')
                    env[k.strip()] = v.strip().strip('"').strip("'")
    except FileNotFoundError:
        pass
    return env


# .env.local lives at the repo root; let it override .env, and let real
# process env override both.
env = {
    **load_env(os.path.join(REPO, '.env')),
    **load_env(os.path.join(REPO, '.env.local')),
}

FAL_KEY = (
    os.environ.get('FAL_API_KEY')
    or os.environ.get('FAL_KEY')
    or env.get('FAL_API_KEY')
    or env.get('FAL_KEY')
    or ''
)
if not FAL_KEY:
    raise SystemExit('FAL_API_KEY not found in .env.local (or FAL_KEY)')

FAL_MODEL = (
    os.environ.get('FAL_MODEL')
    or env.get('FAL_MODEL')
    or 'fal-ai/flux/schnell'
)

print(f'[fal] key:   {FAL_KEY[:10]}...')
print(f'[fal] model: {FAL_MODEL}')

# ── 2. STORY / PAGE DEFINITIONS ──────────────────────────────────────────────
# A consistent two-character manga: KENJI, a worried young developer, and
# OTEL-SENSEI, a wise mentor in round glasses. The story walks through the
# OpenTelemetry concepts straight out of docs.html, one concept per page.

STYLE = (
    'black and white manga page, screentone halftone shading, clean ink line art, '
    'bold confident black outlines, dramatic seinen manga composition, '
    'expressive characters, dynamic paneling feel, high contrast, '
    'no color, no speech bubbles, no text, no lettering, no watermark'
)

KENJI = 'KENJI, a young software developer with messy short hair and a hoodie'
SENSEI = 'OTEL-SENSEI, a calm wise mentor with round glasses and a long coat'

# Each page: id, title, subtitle (the "takeaway"), body paragraphs, image prompt, size.
PAGES = [
    {
        'id': 'page-01',
        'title': 'Chapter 1 — The Black Box',
        'subtitle': 'You shipped an agent you cannot see inside.',
        'body': [
            'Kenji deployed an AI agent yesterday. Today a user says it gave a wrong '
            'answer — and Kenji has no idea why. Which tools did it call? What did the '
            'model actually see? The agent is a black box.',
            'This is the problem <strong>observability</strong> solves: not testing that '
            'code is correct, but being able to ask a running system what it just did.',
        ],
        'prompt': (
            f'{STYLE}. {KENJI} sits hunched at a desk at night, staring in dread at a '
            'monitor full of error messages. Beside him looms a giant solid black metallic '
            'cube labelled as an unknown machine, three huge question marks floating around '
            'it. Heavy ink shadows, anxious mood.'
        ),
        'size': 'landscape_4_3',
    },
    {
        'id': 'page-02',
        'title': 'Chapter 2 — Enter OpenTelemetry',
        'subtitle': 'A vendor-neutral, open standard for telemetry.',
        'body': [
            'Otel-Sensei appears. <strong>OpenTelemetry (OTel)</strong> is an open-source '
            'observability framework — a vendor-neutral standard for collecting traces, '
            'metrics, and logs from any application.',
            'It is a <a href="https://cncf.io" target="_blank" rel="noopener">CNCF</a> '
            'project that merged OpenCensus and OpenTracing in 2019, and is now the '
            'industry standard for instrumentation.',
        ],
        'prompt': (
            f'{STYLE}. {SENSEI} stands tall and reassuring, one hand raised in a teaching '
            'gesture, presenting a glowing emblem of three interlocking rings labelled as a '
            'universal standard. {KENJI} looks up with the first spark of hope. Light rays '
            'breaking through darkness.'
        ),
        'size': 'landscape_4_3',
    },
    {
        'id': 'page-03',
        'title': 'Chapter 3 — Separation of Concerns',
        'subtitle': 'Your code emits. Backends are swappable.',
        'body': [
            'The key insight of OTel is <strong>separation of concerns</strong>. Your code '
            'emits telemetry through a vendor-neutral API. The SDK implements that API. A '
            'Collector routes the data. A backend stores and visualizes it.',
            'Because the API is neutral, you can switch backends — Jaeger, Grafana, '
            'Datadog — <em>without changing a single line</em> of your instrumentation. '
            'No vendor lock-in.',
        ],
        'prompt': (
            f'{STYLE}. {SENSEI} gestures at four floating stacked layers, each a clean '
            'labelled slab connected by a single vertical beam of light: application, SDK, '
            'collector, backend. {KENJI} watches, understanding dawning. Architectural, '
            'diagram-like manga composition.'
        ),
        'size': 'portrait_4_3',
    },
    {
        'id': 'page-04',
        'title': 'Chapter 4 — Why Agents Are Different',
        'subtitle': 'LLM calls, prompts, tools, retrieval, reasoning chains.',
        'body': [
            'Traditional monitoring watches HTTP requests and database queries. AI agents '
            'have different primitives: LLM calls with token counts, prompt templates, '
            'tool invocations, RAG retrieval, and multi-step reasoning chains.',
            'OTel\'s span model is a natural fit — each step is a span, parent-child links '
            'model the chain of reasoning, and attributes carry the LLM-specific data.',
        ],
        'prompt': (
            f'{STYLE}. {KENJI} stands surrounded by floating holographic icons orbiting his '
            'head: a brain, a wrench tool, a stack of documents, a chat bubble, a branching '
            'tree of nodes. Wide-eyed realization. Dynamic radiating composition.'
        ),
        'size': 'portrait_4_3',
    },
    {
        'id': 'page-05',
        'title': 'Chapter 5 — The Pipeline',
        'subtitle': 'App → SDK → Collector → Backend.',
        'body': [
            'Telemetry flows along a pipeline. Your <strong>application</strong> emits '
            'spans via the API. The <strong>SDK</strong> batches and processes them. The '
            '<strong>Collector</strong> receives, filters, and routes. The '
            '<strong>backend</strong> stores and shows it.',
            'In development you can skip the Collector and export straight from the SDK to '
            '<code>localhost:4317</code>. In production, route everything through the '
            'Collector.',
        ],
        'prompt': (
            f'{STYLE}. A bold horizontal flow across the page: four machines connected by '
            'thick arrows of flowing energy moving left to right — a laptop, a gear engine, '
            'a routing hub, a server tower. {SENSEI} traces the flow with a pointer. '
            'Energetic motion lines.'
        ),
        'size': 'landscape_16_9',
    },
    {
        'id': 'page-06',
        'title': 'Chapter 6 — Traces',
        'subtitle': 'The end-to-end journey of one request.',
        'body': [
            'A <strong>trace</strong> is the entire end-to-end journey of a single request. '
            'It carries a unique <code>trace_id</code> and is made of one or more spans.',
            'Think of it as a receipt for one run of your agent: <code>agent.run</code> '
            'called <code>rag.retrieve</code>, then <code>llm.completion</code>, which '
            'called <code>tool.search</code> — every step, timed and linked.',
        ],
        'prompt': (
            f'{STYLE}. A long glowing horizontal timeline ribbon stretches across the page, '
            'broken into nested labelled bars stacked like a waterfall. {KENJI} holds it up '
            'like a long paper receipt, amazed. The ribbon recedes into the distance. '
            'Sense of a single connected journey.'
        ),
        'size': 'landscape_16_9',
    },
    {
        'id': 'page-07',
        'title': 'Chapter 7 — Spans',
        'subtitle': 'The unit of work inside a trace.',
        'body': [
            'A <strong>span</strong> is one unit of work within a trace. Each carries a '
            '<code>span_id</code>, a <code>parent_span_id</code>, a name, start and end '
            'times, a status, timestamped events, and <strong>attributes</strong> — the '
            'key-value metadata like model name and token counts.',
            'Nest spans and the parent-child structure <em>is</em> the agent\'s reasoning '
            'tree, made visible.',
        ],
        'prompt': (
            f'{STYLE}. A glowing tree of nested rectangular blocks branching downward, each '
            'block a labelled card of metadata, parent connected to children by bright '
            'lines. {SENSEI} cups one glowing block in his palm to inspect it. Reverent, '
            'detailed composition.'
        ),
        'size': 'portrait_4_3',
    },
    {
        'id': 'page-08',
        'title': 'Chapter 8 — Metrics',
        'subtitle': 'Numbers aggregated over time.',
        'body': [
            '<strong>Metrics</strong> are numerical values aggregated over time. OTel has '
            'three instrument types: a <code>Counter</code> for ever-increasing totals '
            '(LLM calls, errors), a <code>Histogram</code> for distributions (latency, '
            'token counts), and a <code>Gauge</code> for a current value (active sessions).',
            'Where a trace explains one request, metrics show the shape of thousands.',
        ],
        'prompt': (
            f'{STYLE}. {KENJI} stands before three towering glowing dashboards: a climbing '
            'counter of stacked digits, a bar-chart histogram of varied heights, and a '
            'sweeping gauge dial. He gestures in awe. Clean data-visualization manga style.'
        ),
        'size': 'portrait_4_3',
    },
    {
        'id': 'page-09',
        'title': 'Chapter 9 — Logs',
        'subtitle': 'Structured events, correlated to spans.',
        'body': [
            'OTel <strong>logs</strong> are structured text events correlated to traces '
            'through <code>trace_id</code> and <code>span_id</code>. You can bridge your '
            'existing logging library — Python <code>logging</code>, structlog — into OTel.',
            'Now a log line like "retrieved 5 documents" appears <em>right beside</em> the '
            'exact span that produced it. No more grepping across systems.',
        ],
        'prompt': (
            f'{STYLE}. Cascading streams of monospace log lines pour down like rain, and '
            'bright threads reach out to stitch each line onto a glowing span block beside '
            'it. {SENSEI} calmly catches the threads. Atmospheric, raining-data mood.'
        ),
        'size': 'portrait_4_3',
    },
    {
        'id': 'page-10',
        'title': 'Chapter 10 — The Collector',
        'subtitle': 'A proxy that receives, processes, and routes.',
        'body': [
            'The <strong>Collector</strong> is a proxy and router for telemetry. It '
            'receives data from your app, processes it — filter, transform, sample, batch '
            '— and exports to one or more backends at once.',
            'Configure it once in <code>collector.yaml</code> with receivers, processors, '
            'and exporters, and your app never needs to know which backend it feeds.',
        ],
        'prompt': (
            f'{STYLE}. A grand central switchboard machine in the middle of the page, many '
            'input pipes feeding in from the left, fanning out to several different backend '
            'servers on the right. {SENSEI} stands at the controls like a station master. '
            'Industrial, hub-and-spoke composition.'
        ),
        'size': 'landscape_4_3',
    },
    {
        'id': 'page-11',
        'title': 'Chapter 11 — OpenInference',
        'subtitle': 'Semantic conventions for LLM spans.',
        'body': [
            '<strong>OpenInference</strong>, from Arize AI, is an open standard built on '
            'OTel for AI observability. It defines semantic conventions — standard span '
            'attribute names like <code>llm.model_name</code> and '
            '<code>llm.token_count.prompt</code> — and ships one-line auto-instrumentation '
            'for Anthropic, OpenAI, LangChain, and more.',
            'One call, <code>AnthropicInstrumentor().instrument()</code>, and every model '
            'call emits a rich span automatically.',
        ],
        'prompt': (
            f'{STYLE}. {SENSEI} presents a glowing vertical stack of labelled boxes — your '
            'agent on top, an OpenInference layer, the OTel SDK, the Collector, and backends '
            'below. A single bright wire labels each box with a standard tag. {KENJI} nods, '
            'finally fluent. Confident teaching pose.'
        ),
        'size': 'portrait_4_3',
    },
    {
        'id': 'page-12',
        'title': 'Chapter 12 — The Glass Box',
        'subtitle': 'Now you can see exactly where, and why.',
        'body': [
            'Point the SDK at a backend and watch the agent light up. <strong>Jaeger</strong> '
            'for quick local traces, <strong>Phoenix</strong> for AI-native analysis and '
            'evals, <strong>Grafana</strong> for production scale.',
            'The black box from Chapter 1 is now a <strong>glass box</strong>. When RAG '
            'retrieval returns zero results, Kenji sees exactly where — and exactly why. '
            'No SaaS lock-in. Just open primitives.',
        ],
        'prompt': (
            f'{STYLE}. Triumphant wide splash: the once-black cube is now a glowing '
            'transparent crystal glass box, an AI robot visible inside, bright trace lines '
            'and spans flowing through it like veins. {KENJI} throws a victorious fist into '
            'the air while {SENSEI} smiles proudly. Heroic light rays, celebration sparkles.'
        ),
        'size': 'landscape_16_9',
    },
]

assert len(PAGES) == 12, f'expected 12 pages, got {len(PAGES)}'

# ── 3. GENERATION ────────────────────────────────────────────────────────────


def fal_generate(prompt, size):
    payload = json.dumps({
        'prompt': prompt,
        'image_size': size,
        'num_inference_steps': 8,
        'num_images': 1,
    }).encode()
    req = urllib.request.Request(
        f'https://fal.run/{FAL_MODEL}',
        data=payload,
        headers={
            'Authorization': f'Key {FAL_KEY}',
            'Content-Type': 'application/json',
        },
    )
    with urllib.request.urlopen(req, timeout=120, context=SSL_CTX) as r:
        return json.loads(r.read())


def download_img(url, dest):
    req = urllib.request.Request(url, headers={'User-Agent': 'otel-manga/1.0'})
    with urllib.request.urlopen(req, timeout=60, context=SSL_CTX) as r:
        with open(dest, 'wb') as f:
            f.write(r.read())


def generate_images():
    os.makedirs(IMG_DIR, exist_ok=True)
    ready = []
    for page in PAGES:
        pid = page['id']
        dest = os.path.join(IMG_DIR, f'{pid}.jpg')
        if os.path.exists(dest):
            print(f'  [skip]  {pid}')
            ready.append(pid)
            continue
        print(f'  [gen]   {pid} ({page["size"]})...')
        try:
            result = fal_generate(page['prompt'], page['size'])
            imgs = result.get('images') or []
            if imgs:
                download_img(imgs[0]['url'], dest)
                ready.append(pid)
                print(f'  [ok]    {pid}')
            else:
                print(f'  [warn]  {pid}: no images in response — {result}')
        except urllib.error.HTTPError as e:
            body = e.read().decode()[:300]
            print(f'  [err]   {pid}: HTTP {e.code} — {body}')
        except Exception as e:
            print(f'  [err]   {pid}: {e}')
        time.sleep(0.3)
    return ready


# ── 4. SITE BUILD ────────────────────────────────────────────────────────────


def build_html(ready_ids):
    pages_html = []
    for i, page in enumerate(PAGES, 1):
        pid = page['id']
        have_img = pid in ready_ids
        img = (
            f'<img class="page-art" src="images/{pid}.jpg" '
            f'alt="{html_lib.escape(page["title"])}" loading="lazy">'
            if have_img
            else '<div class="page-art page-art--missing">image not generated yet</div>'
        )
        body = '\n'.join(f'<p>{para}</p>' for para in page['body'])
        pages_html.append(f"""    <section class="manga-page" id="{pid}">
      <div class="page-num">{i:02d} / 12</div>
      <div class="page-art-wrap">{img}</div>
      <div class="page-text">
        <h2>{html_lib.escape(page['title'])}</h2>
        <p class="takeaway">{html_lib.escape(page['subtitle'])}</p>
        {body}
      </div>
    </section>""")

    toc = '\n'.join(
        f'        <a href="#{p["id"]}">{i:02d}. {html_lib.escape(p["title"].split("—")[-1].strip())}</a>'
        for i, p in enumerate(PAGES, 1)
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>OpenTelemetry — A Manga Explainer</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <header class="manga-header">
    <div class="header-inner">
      <span class="kicker">VCN #38 · Glass Box</span>
      <h1>OpenTelemetry</h1>
      <p class="tagline">A 12-page manga explainer — how to see inside your AI agents.</p>
      <p class="byline">Auto-generated with fal.ai · drawn from the Glass Box docs</p>
    </div>
  </header>

  <nav class="toc">
    <div class="toc-inner">
      <span class="toc-label">Chapters</span>
      <div class="toc-links">
{toc}
      </div>
    </div>
  </nav>

  <main class="manga-main">
{chr(10).join(pages_html)}
  </main>

  <footer class="manga-footer">
    <p>VCN #38 Glass Box — Frontier Tower. Build observability for agents from OTel primitives. No SaaS.</p>
    <p><a href="../../docs.html">← Back to the docs</a></p>
  </footer>

</body>
</html>
"""


STYLE_CSS = """/* OpenTelemetry Manga Explainer — standalone styling */
:root {
  --ink: #14110f;
  --paper: #f4f1ea;
  --paper-2: #e9e3d4;
  --accent: #b91c1c;
  --line: #14110f;
  --muted: #6b6358;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--paper);
  color: var(--ink);
  font-family: "Georgia", "Times New Roman", serif;
  line-height: 1.6;
}
a { color: var(--accent); }

/* Header */
.manga-header {
  background: var(--ink);
  color: var(--paper);
  padding: 4rem 1.5rem 3rem;
  text-align: center;
  border-bottom: 6px solid var(--accent);
}
.header-inner { max-width: 820px; margin: 0 auto; }
.kicker {
  display: inline-block;
  font-family: "Courier New", monospace;
  letter-spacing: 0.25em;
  text-transform: uppercase;
  font-size: 0.72rem;
  color: var(--accent);
  border: 1px solid var(--accent);
  padding: 0.25rem 0.7rem;
  margin-bottom: 1.2rem;
}
.manga-header h1 {
  font-size: clamp(2.8rem, 9vw, 5.5rem);
  margin: 0;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  line-height: 0.95;
}
.tagline { font-size: 1.25rem; margin: 1rem 0 0.4rem; }
.byline {
  font-family: "Courier New", monospace;
  font-size: 0.78rem;
  color: #b8b0a4;
  margin: 0.6rem 0 0;
}

/* TOC */
.toc {
  position: sticky;
  top: 0;
  z-index: 10;
  background: var(--paper-2);
  border-bottom: 2px solid var(--ink);
}
.toc-inner {
  max-width: 1080px;
  margin: 0 auto;
  padding: 0.7rem 1.5rem;
  display: flex;
  gap: 1rem;
  align-items: baseline;
  flex-wrap: wrap;
}
.toc-label {
  font-family: "Courier New", monospace;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  font-size: 0.7rem;
  color: var(--muted);
}
.toc-links { display: flex; flex-wrap: wrap; gap: 0.25rem 1rem; }
.toc-links a {
  font-family: "Courier New", monospace;
  font-size: 0.74rem;
  text-decoration: none;
  color: var(--ink);
  white-space: nowrap;
}
.toc-links a:hover { color: var(--accent); text-decoration: underline; }

/* Pages */
.manga-main {
  max-width: 1080px;
  margin: 0 auto;
  padding: 3rem 1.5rem;
}
.manga-page {
  display: grid;
  grid-template-columns: 1.1fr 0.9fr;
  gap: 2rem;
  align-items: start;
  margin-bottom: 4.5rem;
  padding-bottom: 4.5rem;
  border-bottom: 2px dashed #cabfae;
  position: relative;
}
.manga-page:nth-child(even) { grid-template-columns: 0.9fr 1.1fr; }
.manga-page:nth-child(even) .page-art-wrap { order: 2; }
.manga-page:last-child { border-bottom: none; }

.page-num {
  position: absolute;
  top: -1.6rem;
  left: 0;
  font-family: "Courier New", monospace;
  font-size: 0.75rem;
  letter-spacing: 0.2em;
  color: var(--accent);
}
.page-art-wrap {
  border: 3px solid var(--ink);
  box-shadow: 8px 8px 0 var(--ink);
  background: #fff;
  overflow: hidden;
}
.page-art { display: block; width: 100%; height: auto; }
.page-art--missing {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 280px;
  font-family: "Courier New", monospace;
  font-size: 0.8rem;
  color: var(--muted);
  background: repeating-linear-gradient(45deg, #eee, #eee 10px, #e3e3e3 10px, #e3e3e3 20px);
}
.page-text h2 {
  font-size: 1.7rem;
  margin: 0.2rem 0 0.5rem;
  letter-spacing: 0.01em;
}
.takeaway {
  font-style: italic;
  font-size: 1.15rem;
  color: var(--accent);
  border-left: 3px solid var(--accent);
  padding-left: 0.8rem;
  margin: 0 0 1.2rem;
}
.page-text p { font-size: 1.02rem; }
.page-text code {
  font-family: "Courier New", monospace;
  background: var(--paper-2);
  padding: 0.05em 0.35em;
  border-radius: 3px;
  font-size: 0.9em;
}

/* Footer */
.manga-footer {
  background: var(--ink);
  color: #cabfae;
  text-align: center;
  padding: 2.5rem 1.5rem;
  font-size: 0.9rem;
}
.manga-footer a { color: var(--paper); }

@media (max-width: 720px) {
  .manga-page,
  .manga-page:nth-child(even) { grid-template-columns: 1fr; }
  .manga-page:nth-child(even) .page-art-wrap { order: 0; }
  .page-art-wrap { box-shadow: 5px 5px 0 var(--ink); }
}
"""


def write_site(ready_ids):
    with open(os.path.join(BASE, 'index.html'), 'w') as f:
        f.write(build_html(ready_ids))
    print('  [ok]    index.html written')
    with open(os.path.join(BASE, 'style.css'), 'w') as f:
        f.write(STYLE_CSS)
    print('  [ok]    style.css written')


# ── MAIN ─────────────────────────────────────────────────────────────────────


def main():
    print('\n=== Generating 12 manga pages ===')
    ready = generate_images()
    print(f'\n{len(ready)}/{len(PAGES)} page images ready')

    print('\n=== Building explainer site ===')
    write_site(ready)

    print(f'\nDone. Open: {os.path.join(BASE, "index.html")}')
    if len(ready) < len(PAGES):
        print('Some pages are missing images — re-run to retry just those.')


if __name__ == '__main__':
    main()
