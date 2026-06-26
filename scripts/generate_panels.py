#!/usr/bin/env python3
"""VCN #38 Glass Box — Generate AI manga panel images via fal.ai and patch docs/index.html.

Private generator (lives in scripts/, not served by GitHub Pages). Reads
credentials from .env.local at the repo root and writes all output into the
public docs/ site directory.
"""
import os, json, time, ssl
import urllib.request, urllib.error

try:
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(SCRIPT_DIR)        # repo root (parent of scripts/)
BASE = os.path.join(REPO, 'docs')         # public site served by GitHub Pages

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

env = {**load_env(f'{REPO}/.env'), **load_env(f'{REPO}/.env.local')}
FAL_KEY = env.get('FAL_KEY') or env.get('FAL_API_KEY') or os.environ.get('FAL_KEY', '')
if not FAL_KEY:
    raise SystemExit('FAL_KEY not found in .env.local')
print(f'[fal] key: {FAL_KEY[:12]}...')

# ── 2. PANEL DEFINITIONS ───────────────────────────────────────────────────
# Swap MODEL to fal-ai/flux-pro or fal-ai/anime-art-diffusion-xl for higher quality.
MODEL = 'fal-ai/flux/schnell'
STYLE = (
    'black and white manga panel, N-screen halftone dot shading, '
    'clean ink line art, bold black outlines, dramatic manga composition, '
    'Japanese seinen manga aesthetic, no color, no text overlay'
)

# (id, prompt, image_size, unique_anchor_inside_or_near_the_panel)
PANELS = [
    ('ch1-dev-worried',
     f'{STYLE}. Worried young software developer sitting at a desk, staring at a monitor with error messages. Nervous expression, small sweat bead. Simple manga character.',
     'portrait_4_3',
     'I deployed the agent yesterday'),

    ('ch1-black-box',
     f'{STYLE}. Dark ominous panel. A solid black metallic cube labeled AGENT floating in pitch darkness. Three large question marks surround it. Heavy ink shadows, eerie mood.',
     'landscape_4_3',
     '??? ??? ???'),

    ('ch1-dev-sweat',
     f'{STYLE}. Close-up manga face: developer with large classic sweat drops, wide panicked eyes, confusion marks floating around the head. Panic expression.',
     'portrait_4_3',
     'Did it call the right tools'),

    ('ch1-logs-panic',
     f'{STYLE}. Dramatic panel with large stylized PANIC as manga sound effect, impact speed lines radiating outward. Background filled with cascading monospace log lines.',
     'portrait_4_3',
     'INFO: agent started'),

    ('ch2-sensei-qa',
     f'{STYLE}. Wise academic mentor with round thick glasses, pointing one finger upward authoritatively. Stern professional expression. Standing pose.',
     'portrait_4_3',
     'Observability is not QA'),

    ('ch2-sensei-explain',
     f'{STYLE}. Wise mentor with round glasses, arms spread wide in broad explanation. Warm teaching expression, confident lecture stance.',
     'portrait_4_3',
     'QA tests that your code is correct'),

    ('ch2-dev-lightbulb',
     f'{STYLE}. Young developer with a lightbulb floating above head. Wide eyes of sudden realization. Manga sparkle star effects. Classic aha moment face.',
     'portrait_4_3',
     "seeing the model"),

    ('ch2-sensei-trace',
     f'{STYLE}. Wise mentor with round glasses nodding with a calm approving smile. Serene confident expression. Abstract timeline diagram lines in background.',
     'portrait_4_3',
     'A trace is a receipt'),

    ('ch3-sensei-otel',
     f'{STYLE}. Wide panel. Wise mentor gesturing at four floating concept icons: a thread spool, a box, a bar chart, a scroll. Enthusiastic lecture pose.',
     'landscape_4_3',
     'four primitives. Think of them'),

    ('ch3-dev-summary',
     f'{STYLE}. Developer counting on fingers, thoughtful connecting-ideas expression. Floating text labels near head reading: TRACES METRICS LOGS SPANS.',
     'portrait_4_3',
     'traces for debugging one request'),

    ('ch3-sensei-pillars',
     f'{STYLE}. Wise mentor nodding proudly with satisfied expression. Three stone Greek columns visible in background. Academic approval pose.',
     'portrait_4_3',
     'three pillars'),

    ('ch4-saas-dark',
     f'{STYLE}. Dark atmospheric panel. Glowing neon vendor signs float in darkness: LangSmith, Braintrust, Helicone, Datadog. Dystopian marketplace mood, heavy shadows.',
     'landscape_4_3',
     'saas-logo">LangSmith'),

    ('ch4-dev-langsmith',
     f'{STYLE}. Developer looking conflicted and tempted. Holding a credit card, eyes drawn to a glowing beautiful UI dashboard on a screen. Dollar signs and temptation swirls.',
     'portrait_4_3',
     'Why not just use LangSmith'),

    ('ch4-sensei-strong',
     f'{STYLE}. Wide panel. Wise mentor pointing directly at viewer with strong authority. Dramatic speed lines radiating behind character. Powerful declaration pose.',
     'landscape_4_3',
     "can't debug a system"),

    ('ch5-sensei-openinf',
     f'{STYLE}. Wise mentor gesturing at a floating vertical stack diagram with labeled boxes: Your Agent, OpenInference, OTel SDK, OTel Collector, Jaeger Phoenix Grafana. Proud explanation.',
     'portrait_4_3',
     'GenAI semantic conventions'),

    ('ch6-glass-box-splash',
     f'{STYLE}. Dramatic wide splash panel. A glowing transparent crystal glass box with an AI robot agent visible inside. Glowing trace lines as spans within the box. Revelation light rays, heroic composition.',
     'landscape_16_9',
     'span: rag.retrieve'),

    ('ch6-dev-happy',
     f'{STYLE}. Developer with triumphant fist pump in the air. Huge bright smile, victory expression. Stars and sparkles radiating all around. Problem solved celebration.',
     'portrait_4_3',
     'RAG retrieval returned 0 results'),

    ('ch6-sensei-final',
     f'{STYLE}. Wise mentor with a warm proud final smile. Peaceful serene expression. Soft light background. A teacher seeing their student succeed.',
     'portrait_4_3',
     'exactly where and why'),
]

# ── 3. GENERATION ──────────────────────────────────────────────────────────

def fal_generate(prompt, size):
    payload = json.dumps({
        'prompt': prompt,
        'image_size': size,
        'num_inference_steps': 8,
        'num_images': 1,
    }).encode()
    req = urllib.request.Request(
        f'https://fal.run/{MODEL}',
        data=payload,
        headers={
            'Authorization': f'Key {FAL_KEY}',
            'Content-Type': 'application/json',
        },
    )
    with urllib.request.urlopen(req, timeout=90, context=SSL_CTX) as r:
        return json.loads(r.read())

def download_img(url, dest):
    req = urllib.request.Request(url, headers={'User-Agent': 'vcn38-panel-gen/1.0'})
    with urllib.request.urlopen(req, timeout=30, context=SSL_CTX) as r:
        with open(dest, 'wb') as f:
            f.write(r.read())

def generate_images():
    out_dir = os.path.join(BASE, 'images', 'panels')
    os.makedirs(out_dir, exist_ok=True)
    generated = []

    for pid, prompt, size, _ in PANELS:
        dest = os.path.join(out_dir, f'{pid}.jpg')
        if os.path.exists(dest):
            print(f'  [skip]  {pid}')
            generated.append(pid)
            continue
        print(f'  [gen]   {pid} ({size})...')
        try:
            result = fal_generate(prompt, size)
            imgs = result.get('images') or []
            if imgs:
                download_img(imgs[0]['url'], dest)
                generated.append(pid)
                print(f'  [ok]    {pid}')
            else:
                print(f'  [warn]  {pid}: no images in response — {result}')
        except urllib.error.HTTPError as e:
            body = e.read().decode()[:300]
            print(f'  [err]   {pid}: HTTP {e.code} — {body}')
        except Exception as e:
            print(f'  [err]   {pid}: {e}')
        time.sleep(0.2)

    return generated

# ── 4. HTML PATCH ──────────────────────────────────────────────────────────

def patch_panel_scene(html, anchor, panel_id):
    """
    Find the panel-scene div whose content contains (or is closest before) anchor,
    and add data-ai-panel="panel_id" to it.
    """
    idx = html.find(anchor)
    if idx == -1:
        print(f'  [warn]  anchor not found for {panel_id}: "{anchor[:50]}"')
        return html

    # Search backward up to 3000 chars to find the nearest panel-scene opening tag
    look_back = max(0, idx - 3000)
    segment = html[look_back:idx]
    ps_pos = segment.rfind('<div class="panel-scene')
    if ps_pos == -1:
        print(f'  [warn]  panel-scene not found near anchor for {panel_id}')
        return html

    abs_pos = look_back + ps_pos

    # Already patched?
    if f'data-ai-panel="{panel_id}"' in html[abs_pos:abs_pos + 200]:
        print(f'  [skip]  {panel_id} already patched')
        return html

    tag_end = html.index('>', abs_pos) + 1
    old_tag = html[abs_pos:tag_end]
    new_tag = old_tag[:-1] + f' data-ai-panel="{panel_id}">'
    html = html[:abs_pos] + new_tag + html[tag_end:]
    print(f'  [patch] {panel_id}')
    return html

def update_html(generated_ids):
    html_path = os.path.join(BASE, 'index.html')
    with open(html_path) as f:
        html = f.read()

    for pid, _, _, anchor in PANELS:
        if pid not in generated_ids:
            continue
        html = patch_panel_scene(html, anchor, pid)

    # Inject panels.js before </body> if not already present
    if 'panels.js' not in html:
        html = html.replace('</body>', '  <script src="panels.js"></script>\n</body>')
        print('  [patch] <script src="panels.js"> added')

    with open(html_path, 'w') as f:
        f.write(html)
    print('  [ok]    index.html updated')

# ── 5. panels.js ───────────────────────────────────────────────────────────

PANELS_JS = """\
/* VCN #38 Glass Box — inject AI manga panel images */
(function () {
  document.querySelectorAll('[data-ai-panel]').forEach(function (scene) {
    var id = scene.dataset.aiPanel;
    var img = document.createElement('img');
    img.src = 'images/panels/' + id + '.jpg';
    img.className = 'panel-ai-img';
    img.alt = id.replace(/-/g, ' ');
    img.loading = 'lazy';
    scene.prepend(img);
    scene.classList.add('has-ai');
  });
})();
"""

def write_panels_js():
    with open(os.path.join(BASE, 'panels.js'), 'w') as f:
        f.write(PANELS_JS)
    print('  [ok]    panels.js written')

# ── MAIN ───────────────────────────────────────────────────────────────────

def main():
    print('\n=== Generating panel images ===')
    generated = generate_images()
    print(f'\n{len(generated)}/{len(PANELS)} images ready')

    if not generated:
        print('No images generated — check FAL_KEY and model availability.')
        return

    print('\n=== Patching index.html ===')
    update_html(generated)

    print('\n=== Writing panels.js ===')
    write_panels_js()

    print('\nDone. Add .panel-ai-img CSS to style.css to style the injected images.')

if __name__ == '__main__':
    main()
