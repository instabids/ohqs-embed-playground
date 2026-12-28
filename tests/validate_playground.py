#!/usr/bin/env python3
"""Validate ohqs-embed-playground catalog.json, index.html, attribution defaults, and link hygiene."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    catalog_path = ROOT / "site/catalog.json"
    html_path = ROOT / "site/index.html"
    assert catalog_path.is_file(), "Missing site/catalog.json"
    assert html_path.is_file(), "Missing site/index.html"

    raw_catalog = catalog_path.read_text(encoding="utf-8")
    catalog = json.loads(raw_catalog)
    calcs = catalog["calculators"]
    shadcn = catalog["shadcnItems"]
    cats = catalog["categories"]

    assert len(calcs) == 217, f"Expected 217 calculators, got {len(calcs)}"
    assert len({c["slug"] for c in calcs}) == 217, "Duplicate calculator slugs"
    assert len(cats) == 11, f"Expected 11 categories, got {len(cats)}"
    assert len(shadcn) == 11, f"Expected 11 shadcn items, got {len(shadcn)}"
    assert catalog["registryUrl"] == "https://instabids.ai/us/r/registry.json"
    assert catalog["embedScriptUrl"] == "https://instabids.ai/us/embed/w.js"

    html = html_path.read_text(encoding="utf-8")
    assert 'value="off" selected' in html or "credit: \"off\"" in html or 'credit = "off"' in html, "credit=off must be default"
    assert "https://instabids.ai/us/embed/w.js" in html
    assert "https://instabids.ai/us/r/" in html
    assert "@instabids/ohqs-react" in html
    assert "@instabids/ohqs-vue" in html
    assert "@instabids/ohqs-svelte" in html
    assert "instabids-calc-embed" in html

    # Check every static <a> linking to instabids.ai has rel="nofollow noopener noreferrer"
    for m in re.finditer(r"<a\b[^>]*href=[\"']https://instabids\.ai[^\"']*[\"'][^>]*>", html, flags=re.I):
        tag = m.group(0)
        assert 'rel="nofollow noopener noreferrer"' in tag, f"Missing rel=nofollow noopener noreferrer on: {tag}"

    # Zero dollar figures and zero prohibited terms across both files
    for label, text in [("catalog.json", raw_catalog), ("index.html", html)]:
        assert not re.findall(r"\$\d[\d,\.]*", text), f"Dollar figure found in {label}"
        assert "cornell" not in text.lower(), f"Cornell found in {label}"
        assert not re.search(r"\b(verified|approved|vetted|screened|licensed|guaranteed|backed by)\b", text, flags=re.I), f"Prohibited word in {label}"

    print(f"PLAYGROUND_VALIDATED calculators={len(calcs)} categories={len(cats)} shadcn_items={len(shadcn)} frameworks=6")
    return 0


if __name__ == "__main__":
    sys.exit(main())
