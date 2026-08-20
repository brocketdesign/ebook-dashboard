# 📚 ebook-dashboard

A dead-simple, local dashboard for people who sell short PDF guides and ebooks.

Your products live in plain folders. One Python script scans them, and a single
HTML page shows you every guide, its cover, its prompt, its marketing assets —
and exactly which pieces are still missing.

**No database. No account. No dependencies. No build step.** Two files do the work.

```
./serve.sh          →  http://localhost:8000
```

---

## Why folders instead of an app

Notion, Airtable, and spreadsheets all break the same way: your cover art lives
in one place, your title copy in another, your ad copy in a third, and after
twenty products you can't answer "which ones still need a cover?" without
clicking through everything.

Here, one product = one folder holding everything about it. The folder *is* the
record. The dashboard is just a reader — delete it and you still have every file
in a format you can open, back up, and grep.

```
categories/relationship-and-family/pdfs/divorce/
├── title.md          ← pain point, title, promise, byline
├── cover-prompt.md   ← the exact prompt that made the cover
├── cover.jpg         ← the cover
└── marketing/        ← ad images + ad-copy.md
```

---

## Quick start

```bash
git clone https://github.com/brocketdesign/ebook-dashboard.git
cd ebook-dashboard
./serve.sh
```

That rebuilds `manifest.json`, serves on port 8000, and opens your browser.
Pass a different port if 8000 is taken: `./serve.sh 8080`.

Requires **Python 3** and nothing else. Ships with one example guide so the
dashboard isn't empty on first run — delete `categories/example-category/`
once you've added your own.

---

## What the dashboard gives you

| | |
|---|---|
| **Progress at a glance** | Counters for PDFs, covers done, covers to do, marketing done |
| **Status filters** | Has cover · Missing cover · Has marketing · Missing marketing |
| **Category filter** | Jump to one category when the grid gets long |
| **Cover grid** | Every product as a card with its cover, or a clear "No cover yet" |
| **Detail view** | Click a card for the full title fields, the cover prompt, ad images, and ad copy |
| **Folder path** | Each card shows its folder, so you know where to go to edit |

Because the dashboard reads the same files you edit, there's nothing to sync.
Change a `title.md`, re-run, see it.

---

## The folder convention

```
categories/
└── <category-slug>/
    ├── pain-points.md            ← the moments worth writing for
    ├── titles.md                 ← candidate titles for this category
    └── pdfs/
        └── <product-slug>/
            ├── title.md          ← required — the parsed record
            ├── cover-prompt.md   ← optional — the prompt that made the cover
            ├── cover.jpg         ← optional — .jpg specifically
            └── marketing/        ← optional
                ├── ad-copy.md
                └── *.jpg|png|webp
```

Slugs become display names automatically: `relationship-and-family` renders as
*Relationship & Family*, `single-mom` as *Single Mom*.

### `title.md`

Any line shaped `- **Key:** value` is parsed into the record. Unknown keys are
kept and shown, so add your own (price, SKU, launch date) freely.

```markdown
- **Category:** Relationship & Family
- **Pain point:** Rebuilding life and finances after a divorce.
- **Title:** **Rebuild Your Life After Divorce**
- **Promise tag:** IN 6 STEPS
- **Central focus:** A finite, step-by-step rebuild plan.
- **Empathy byline:** *Written by someone who walked that road.*
- **Status:** cover generated (v2)
```

### `cover-prompt.md`

The blockquote under a `## Prompt` heading is extracted and shown next to the
cover — so you can see the image and the words that produced it side by side,
and iterate on the prompt without hunting for it.

```markdown
## Prompt

> Portrait 2:3 book cover. Intimate photograph of…
```

---

## Adding a product

```bash
mkdir -p categories/health/pdfs/burnout
$EDITOR categories/health/pdfs/burnout/title.md   # fill in the fields
./serve.sh
```

There is no registration step. If the folder exists, it's on the dashboard.
A new category is the same move: make the directory, add a `pdfs/` inside it.

---

## Your content stays private

The `.gitignore` here ignores **all** of `categories/` except the example, plus
`manifest.json` and any `*.private.md`. Fork this, add your own products, and
`git status` stays clean — your titles, covers, and ad copy never land in a
commit by accident.

If you *want* your catalog versioned (private repo, or you're happy to publish
it), delete the `categories/*` lines from `.gitignore`.

---

## The method

The tool is folder-agnostic — it will happily track whatever you put in it. But
the fields exist because of a specific way of building these products, written
up in `docs/`:

| Guide | What it covers |
|---|---|
| [`docs/how-to-write-a-title.md`](docs/how-to-write-a-title.md) | Solution-first titles: lead with the fix, make the promise finite, keep it scannable |
| [`docs/how-to-generate-a-cover-prompt.md`](docs/how-to-generate-a-cover-prompt.md) | Building a cover prompt around one intimate human moment |
| [`docs/marketing-assets.md`](docs/marketing-assets.md) | Ad images and ad copy that match the cover's promise |

The short version: **pain point → solution-first title → emotional cover.** Name
the hard moment, promise a concrete finite plan, and put a real human face on it.

### One guardrail

These guides reach people in genuinely hard moments. Keep the promise truthful —
if the title says six steps, deliver six steps — and keep any "I walked this
road" authorship real or softened. Overclaiming invites refunds, bad reviews,
and consumer-protection trouble. Helping honestly is also what earns repeat buyers.

---

## Files

| File | Role |
|---|---|
| `build-manifest.py` | Scans `categories/`, writes `manifest.json` |
| `index.html` | The dashboard — plain HTML/CSS/JS, no framework |
| `serve.sh` | Rebuild + serve + open browser |

## License

MIT — see [LICENSE](LICENSE). Use it, sell what you make with it, no attribution needed.
