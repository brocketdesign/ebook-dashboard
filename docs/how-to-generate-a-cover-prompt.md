# How to Generate a Cover Prompt

A repeatable process for turning a PDF title + pain point into an emotional book cover.
Works for any category or idea.

---

## What makes our covers work
1. **One human moment.** A single, recognizable emotional beat the reader has lived
   (a tearful hug, a hand on a window). Faces and people convert better than objects.
2. **Pain acknowledged + hope showing.** Soft/warm light, a turning point — never grim,
   never fake-cheerful. "I've been there, and there's a way through."
3. **Readable at thumbnail size.** Big bold title, high contrast, lots of clean space.
4. **Premium, not stock-cheesy.** Shallow depth of field, natural light, uncluttered.

## The prompt recipe (fill in the blanks)
> Portrait 2:3 book cover. Intimate, emotional photograph of **[the human moment that
> matches the pain point]**, **[lighting / mood]**, deeply personal and real, shallow
> depth of field. Clean space **[at top / bottom]** for title. Bold sans-serif title
> "**[TITLE]**" in **[color]**, large and legible, with a small letter-spaced tag
> "**[PROMISE TAG]**" beneath in **[accent color]**. At the very bottom, a small heartfelt
> italic byline: "**[EMPATHY BYLINE]**". Premium, tender, high contrast, professional.

### The four building blocks
| Block | Comes from | Example |
|-------|-----------|---------|
| Human moment | the pain point | "a young mother kneeling to hug her child, foreheads touching" |
| Title | `title.md` | "Survival Guide for Newly Single Moms" |
| Promise tag | `title.md` | "A 5-STEP GUIDE" |
| Empathy byline | "walked that road" voice | "From a mom who walked that road — and found her way through." |

## Typography defaults (keep consistent across the line)
- Title: large bold sans-serif (Montserrat / Poppins Bold feel), high contrast.
- Promise tag: small UPPERCASE, letter-spaced, muted accent color.
- Byline: small italic, bottom of cover.
- Ratio: portrait 2:3. Always ask for legible, non-garbled text.

## Generating the image (xAI)
Any text-to-image model works — the prompt is the portable part. This is the
call we use.

- **Model:** `grok-imagine-image-quality` (NOT `grok-2-image` — that 404s).
- **Endpoint:** `POST https://api.x.ai/v1/images/generations`
- **Key:** put `XAI_API_KEY` in a local `.env` that is **not** committed.

```bash
set -a; source .env; set +a
KEY="${XAI_API_KEY}"
curl -s https://api.x.ai/v1/images/generations \
  -H "Authorization: Bearer $KEY" -H "Content-Type: application/json" \
  -d '{"model":"grok-imagine-image-quality","prompt":"<PASTE PROMPT>","n":1}' \
  | python3 -c "import sys,json;print(json.load(sys.stdin)['data'][0]['url'])"
```
Then download the returned URL (temporary) to the PDF's folder as `cover.jpg`.

## Where things live (per PDF)
```
categories/<category>/pdfs/<pdf-slug>/
├── title.md         ← pain point, title, promise tag, byline, central focus
├── cover-prompt.md  ← the exact prompt used (+ version notes)
└── cover.jpg        ← the generated cover
```

## Iterate
Save the working prompt in `cover-prompt.md` and note what each version changed
(e.g. "v1 had no person → too cold; v2 added a face"). That history is how the
process stays repeatable and keeps improving.

## One honest guardrail
The "walked that road" byline implies real lived experience. Keep it truthful —
base it on a real contributor or soften to "written with moms who've been there."
Misleading authorship/endorsement claims can violate marketplace and FTC rules.
