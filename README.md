# VCN 38: Glass Box

[Event page](https://luma.com/vcn-38-glass-box-trace-agents-with-opent?tk=4XpvaB)

Build the observability layer for agents from OTel primitives. No SaaS.

Agents fail quietly. Tool calls silently skip. The model returns a hallucination. The trace would have told you — but you didn't ship one, because LangSmith costs money and Braintrust costs money and Helicone costs money and you decided to "add observability later."

Later is now. And later is free.

---

VCN #38: Glass Box is a builder night where we wire OpenTelemetry into an agent stack from primitives. No managed dashboard until you can read a trace by hand.

[OpenInference](https://github.com/Arize-ai/openinference) is the de-facto plug-in layer (the OTel GenAI semantic conventions are still in development). We use it because Arize ships instrumentations for:

- OpenAI
- Claude Agent SDK
- LangChain
- DSPy
- CrewAI
- Bedrock / Anthropic
- Google GenAI
- LlamaIndex
- ...and a dozen others

Anthropic instrumentation shipped v1.0.3 in May 2025.

---

## Project layout

GitHub Pages serves **only** the `docs/` directory. Everything outside it is private
to the repo and never published.

```
docs/        # public site (GitHub Pages root) — HTML, CSS, JS, images
scripts/     # private generators (fal.ai image generation) — NOT served
```

- `scripts/generate_panels.py` — generates the story panel art and patches `docs/index.html`.
- `scripts/generate_manga.py` — builds the `docs/explainer/opentelemetry/` manga explainer.

Both read `FAL_API_KEY` / `FAL_MODEL` from `.env.local` at the repo root (gitignored)
and write their output into `docs/`. See
[`docs/explainer/opentelemetry/README.md`](docs/explainer/opentelemetry/README.md) for details.
