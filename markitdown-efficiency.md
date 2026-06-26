# markitdown Token Efficiency

## Setup

- Tool: [microsoft/markitdown](https://github.com/microsoft/markitdown)
- Install: `pipx install 'markitdown[all]'`
- Hook: `UserPromptSubmit` — auto-fires when a supported file path appears in a prompt
- Skill: `/markitdown <path>` — manual conversion

---

## When it actually saves tokens

| Situation | Without markitdown | With markitdown | Savings |
|---|---|---|---|
| `.docx` / `.pptx` / `.xlsx` | Read tool fails — raw XML/binary noise | Clean markdown | **~80–95%** |
| Scanned or complex-layout PDF | Copy-paste produces column artifacts, scattered page numbers, repeated headers | Linearized clean text | **~20–40%** |
| Multi-column academic PDF | Text order scrambled by column layout | Correct reading order | **~10–30%** |
| Large PDF (>20 pages) | Read tool has a 20-page hard limit | No limit | **Unblocked** |
| Clean single-column PDF | Both produce similar output | Similar output | **~0–5%** |
| HTML page | Raw HTML with tags, scripts, boilerplate | Content only | **~50–70%** |
| `.csv` | Same as Read | Same as Read | **~0%** |

## Real measurement: `construct-validity.pdf`

A 23MB academic PDF (Oxford/NeurIPS 2025, 29 pages including appendix):

| Method | Characters | Est. tokens |
|---|---|---|
| `markitdown` | 83,004 | ~20,751 |
| `pdftotext` (copy-paste equivalent) | 82,690 | ~20,673 |
| Raw PDF binary | 24,117,952 | ~6,029,488 |

**Takeaway for clean academic PDFs:** markitdown ≈ copy-paste. The value is automation and correct reading order, not compression.

---

## Where the real gains are

### 1. Office formats (biggest win)
`.docx`, `.xlsx`, `.pptx` are ZIP archives of XML. Without markitdown, there is no clean path — you'd have to unzip and parse XML manually. markitdown produces clean markdown in one command.

### 2. The hook eliminates the workflow tax
Previously: open PDF → select all → copy → paste into terminal → token bloat from noise  
Now: paste the file path in your message → hook fires → clean markdown injected automatically

### 3. No 20-page limit
Claude Code's `Read` tool caps PDFs at 20 pages. markitdown has no limit.

---

## Supported formats

```
PDF   DOCX  XLSX  PPTX  HTML  CSV  EPUB
DOC   XLS   PPT   HTM        JSON  XML  ZIP
```

Audio (WAV, MP3) and images (JPG, PNG) require optional Azure/LLM backends.

---

## How the hook works

On every prompt submit, `~/.claude/hooks/markitdown-prompt.sh` scans the message for file paths ending in supported extensions. If a real file is found, it runs `markitdown` and injects the markdown as `additionalContext` before Claude sees the prompt.

No tool calls consumed. No Read tool used. The content arrives as pre-injected context.

---

## Bottom line

Use markitdown whenever you're working with:
- Any Office format (always — no alternative)
- PDFs with complex layouts, multiple columns, or >20 pages
- HTML pages where you want content without markup noise

For clean single-column PDFs, the token count is similar to copy-paste — but the hook removes the manual step entirely.
