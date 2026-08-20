# Marketing Assets Guide

How we produce ad creatives + copy for each ebook. Living document — we'll expand it.

---

## Meta (Facebook + Instagram) ad ratios — 2026
Aspect ratio is now a **delivery ranking signal** (Meta's Andromeda system, Oct 2025),
not just cosmetic. A wrong ratio isn't rejected — it gets **silently cropped** and
delivered worse. Build each concept in multiple ratios.

| Ratio | Pixels | Placement | File name we use |
|-------|--------|-----------|------------------|
| **4:5 vertical** | **1080×1350** (1440×1800 hi-DPI) | **Feed — recommended default** | `ad-feed-4x5.jpg` |
| 9:16 vertical | 1080×1920 | Stories & Reels | `ad-story-9x16.jpg` |
| 1:1 square | 1080×1080 | Carousel cards + universal fallback | `ad-square-1x1.jpg` |
| 1.91:1 landscape | 1200×628 | Old link/landscape format (Zernio's form hint); least mobile space | `ad-link-1.91x1.jpg` (optional) |

**Rules**
- Build every concept in **1:1, 4:5, 9:16**. If only one, make **1:1**.
- File type: **JPG or PNG**, max **30MB**. (HEIC/AVI/MKV fail.)
- Keep important content/text in the center safe zone (Stories/Reels crop top & bottom UI).
- Copy limits (Zernio Create Ad form): **primary text ≤125**, **headline ≤40**.

> Note: image generation may not output exact pixel dimensions — generate at the target
> ratio, then crop/export to the exact size before uploading.

## Creative direction (emotion + pain first)
Same voice as our covers: **name the pain, then offer the way through.** Lead with the
hard, real moment the reader lives (the exhaustion after the kids are asleep, the fear of
not being enough), then the hopeful turn and the concrete promise ("a 5-step plan").
- One raw, intimate human moment. Warm, low, tender light.
- Big legible text, minimal words, lots of clean space.
- **No fake logos, watermarks, or invented brand names** — leave space for the real brand.

## Emotional video reel — creative elements (9:16, presenter-led)
For the spoken reels (e.g. `video_single_mom`) the house rules, learned on the
single-mom build:
- **Focus on the isolated, suffering person — and lead with the pain.** The FIRST frame
  is the problem: the person alone, overwhelmed, in a **darker** tone. Do NOT open on a
  happy face. The emotional arc is **dark → quiet strength → gentle hope** (never giddy).
- **One consistent character all the way through.** Reuse the same person across every
  scene (via the xAI `file_id` of a base portrait), placed *inside* full-scene images —
  **not** as a green-screen cut-out floating over a background. The cut-out look was
  rejected; the character must live in the scene.
- **Keyword + icon chips (NO EMOJIS).** Each scene carries a short uppercase keyword in a
  pill with a **real line/SVG icon** (e.g. ALONE · moon, THE FEAR · alert, A NEW START ·
  sunrise, A REAL PLAN · checklist). Emojis are banned as the icon — use stroke SVGs.
  One chip per scene; don't clutter.
- **Captions must stay legible.** Avoid gradient text over bright areas (it washes out).
  Use a **solid warm-gold accent** on the key phrase + white body text, both on a soft
  dark rounded plate with a heavy text-shadow. Keep captions in the safe area (top third
  / above centre), never bottom-anchored on Reels.
- **CTA** is a gradient pill with an **SVG arrow** ("Get the guide tonight →"), lower
  third — no emoji.

## Product banner (Sellify listing) — the winning recipe
Approved on the single-mom build (`banner_emotional.png`). A weak, text-less stock-feel
image was rejected; the brief is **maximum emotion + pain, with big legible text.** Never
bake the headline into the AI image (it comes out garbled) — generate a textless emotional
photo, then overlay the title in CSS and screenshot it. Two-layer method:

**1 · Emotional base photo (xAI `grok-imagine-image-quality`, 16:9, 1280×720).**
- **Lead with the pain:** a large, raw close-up of the suffering parent — real tears,
  anguished brow — filling one side of the frame; the child softly blurred in the dim
  background (sleeping baby on a bed worked well). Moody **low-key** lighting, warm
  desaturated/amber + deep shadows.
- Leave a **dark empty negative-space half** on the opposite side for the text.
- End the prompt with: *No text, no words, no letters, no watermark, no logo.*
- Generate **two variants** (face-left vs face-right) and keep the one whose empty side is
  cleanest — avoid lamps/crib clutter behind the text.

**2 · CSS text overlay → headless-Chrome screenshot (render at 2× = 2560×1440 for crisp text).**
- Brand type: **Anton** (display title), **Inter** (kicker + value-prop), Fraunces italic
  optional. Colours: cream `#f3e9dd`, rose `#e0816c`/`#e89a86`, gold rule `#d9a441`.
- Put a **left→right dark gradient scrim** over the text side (`rgba(6,4,5,.86)→transparent`)
  plus heavy text-shadows so the title pops over any stray highlights.
- Hierarchy, top→bottom in the dark half: small rose **kicker** ("You don't have to do this
  alone") → **huge** title (`SURVIVAL GUIDE`) → rose **subtitle** (`FOR NEWLY SINGLE MOMS`)
  → gold rule → **value-prop** line (`A 5-STEP PLAN TO TAKE BACK YOUR MONEY, TIME & SANITY`).
- Keep all text clear of the face; bigger is better — the title should dominate.

**Files (per ebook):** `banner_baseA.jpg`/`banner_baseB.jpg` (raw options), `banner_overlay.html`
(composition), `banner_emotional.png` (final upload). Push live with
`POST /api/v1/products/:id/banner` (see `skills/sellify-product-api-workflow.md`).

## Ad copy structure (per ebook, in `ad-copy.md`)
Each ebook's `marketing/ad-copy.md` holds 2+ variants, each with: ad name, primary text
(≤125), headline (≤40), destination URL, goal, and which image file it pairs with —
plus suggested targeting and a budget starting point.

## Folder layout (per ebook)
```
categories/<category>/pdfs/<slug>/marketing/
├── ad-copy.md
├── ad-feed-4x5.jpg     (1080×1350 — feed, primary)
├── ad-story-9x16.jpg   (1080×1920 — stories/reels)
└── ad-square-1x1.jpg   (1080×1080 — carousel/fallback)
```

## Honesty guardrail
Pain-forward is fine; **manipulative is not.** Don't use fear/urgency to pressure people
in distress, and keep every promise ("5 steps," "take back control") truthful — the guide
must deliver it. This also keeps ads compliant with Meta's policies and avoids rejections.

## To-do (later)
- Add ratios beyond Meta (TikTok 9:16, Pinterest 2:3, Google).
- A/B copy testing notes per ebook.
- Brand logo overlay + safe-zone template.

## Sources
- Meta Business Help — Best practices for aspect ratios: https://www.facebook.com/business/help/103816146375741
- Facebook Ads Guide (official): https://www.facebook.com/business/ads-guide
- Meta Ad Sizes 2026 (TheOptimizer): https://theoptimizer.io/blog/every-meta-ad-size-you-need-in-2026-dimensions-formats-and-placements-complete-guide
- Meta ad sizes 2026 (Superscale): https://superscale.ai/learn/meta-ad-sizes
