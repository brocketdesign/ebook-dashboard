#!/usr/bin/env python3
"""Scan the guide-listings repo and emit manifest.json for the dashboard.

Run this whenever you add/change a PDF or generate a cover:
    python3 build-manifest.py
"""
import json
import re
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATEGORIES = ROOT / "categories"

FIELD_RE = re.compile(r"-\s*\*\*(.+?):\*\*\s*(.*)")


def prettify(slug: str) -> str:
    words = slug.replace("-", " ").split()
    name = " ".join(w.capitalize() for w in words)
    return name.replace(" And ", " & ")


def parse_title_md(path: Path) -> dict:
    fields = {}
    if not path.exists():
        return fields
    for line in path.read_text(encoding="utf-8").splitlines():
        m = FIELD_RE.match(line.strip())
        if m:
            key = m.group(1).strip()
            val = m.group(2).strip().strip("*").strip()
            fields[key] = val
    return fields


IMG_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def scan_marketing(pdf_dir: Path) -> dict:
    """Collect marketing images and ad-copy for a PDF, if a marketing/ folder exists."""
    mdir = pdf_dir / "marketing"
    if not mdir.exists():
        return {"images": [], "copy": "", "hasCopy": False}
    images = sorted(
        str(p.relative_to(ROOT))
        for p in mdir.iterdir()
        if p.suffix.lower() in IMG_EXTS
    )
    copy_path = mdir / "ad-copy.md"
    copy = copy_path.read_text(encoding="utf-8") if copy_path.exists() else ""
    return {"images": images, "copy": copy, "hasCopy": bool(copy)}


def parse_prompt_md(path: Path) -> str:
    """Pull the blockquote text under the '## Prompt' heading."""
    if not path.exists():
        return ""
    lines = path.read_text(encoding="utf-8").splitlines()
    out, capturing = [], False
    for line in lines:
        if line.strip().lower().startswith("## prompt"):
            capturing = True
            continue
        if capturing:
            if line.startswith("##"):
                break
            if line.strip().startswith(">"):
                out.append(line.strip()[1:].strip())
    return " ".join(out).strip()


def build():
    categories = []
    if CATEGORIES.exists():
        for cat_dir in sorted(p for p in CATEGORIES.iterdir() if p.is_dir()):
            pdfs_dir = cat_dir / "pdfs"
            pdfs = []
            if pdfs_dir.exists():
                for pdf_dir in sorted(p for p in pdfs_dir.iterdir() if p.is_dir()):
                    fields = parse_title_md(pdf_dir / "title.md")
                    prompt = parse_prompt_md(pdf_dir / "cover-prompt.md")
                    cover = pdf_dir / "cover.jpg"
                    cover_rel = (
                        str(cover.relative_to(ROOT)) if cover.exists() else None
                    )
                    marketing = scan_marketing(pdf_dir)
                    steps = {
                        "painPoint": bool(fields.get("Pain point")),
                        "title": bool(fields.get("Title")),
                        "prompt": bool(prompt),
                        "cover": cover_rel is not None,
                        "marketing": bool(marketing["images"] or marketing["hasCopy"]),
                    }
                    pdfs.append(
                        {
                            "slug": pdf_dir.name,
                            "fields": fields,
                            "title": fields.get("Title", prettify(pdf_dir.name)),
                            "cover": cover_rel,
                            "coverPrompt": prompt,
                            "marketing": marketing,
                            "steps": steps,
                        }
                    )
            categories.append(
                {
                    "slug": cat_dir.name,
                    "name": prettify(cat_dir.name),
                    "pdfs": pdfs,
                }
            )

    total = sum(len(c["pdfs"]) for c in categories)
    with_cover = sum(
        1 for c in categories for p in c["pdfs"] if p["steps"]["cover"]
    )
    with_marketing = sum(
        1 for c in categories for p in c["pdfs"] if p["steps"]["marketing"]
    )
    manifest = {
        "generated": datetime.datetime.now().isoformat(timespec="seconds"),
        "totals": {
            "categories": len(categories),
            "pdfs": total,
            "covers": with_cover,
            "marketing": with_marketing,
        },
        "categories": categories,
    }
    (ROOT / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(
        f"manifest.json written: {len(categories)} categories, "
        f"{total} PDFs, {with_cover} covers, {with_marketing} with marketing"
    )


if __name__ == "__main__":
    build()
