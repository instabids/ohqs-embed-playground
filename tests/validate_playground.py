#!/usr/bin/env python3
"""Validate ohqs-embed-playground 305-embed catalog.json, index.html, zero-innerHTML, attribution defaults, and link hygiene."""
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
    items = catalog["items"]
    shadcn = catalog["shadcnItems"]

    calcs = [x for x in items if x["kind"] == "calculator"]
    refs = [x for x in items if x["kind"] == "reference_widget"]

    assert len(items) == 305, f"Expected 305 live embeds, got {len(items)}"
    assert len(calcs) == 229, f"Expected 229 calculators, got {len(calcs)}"
    assert len(refs) == 76, f"Expected 76 reference widgets, got {len(refs)}"
    assert len({x["slug"] for x in items}) == 305, "Duplicate embed slugs"
    assert len(shadcn) == 11, f"Expected 11 shadcn items, got {len(shadcn)}"
    shadcn_names = {s["name"] for s in shadcn}
    dedicated_names = {n for n in shadcn_names if n.endswith("-calculator") and n != "home-calculator"}
    assert len(dedicated_names) == 9, f"Expected 9 dedicated shadcn calculator items, got {len(dedicated_names)}"
    linked_shadcn = set()
    assert catalog["registryUrl"] == "https://instabids.ai/us/r/registry.json"
    assert catalog["embedScriptUrl"] == "https://instabids.ai/us/embed/w.js"
    for x in items:
        assert x["embedUrl"].startswith("https://instabids.ai/us/embed/"), f"Bad embedUrl: {x['embedUrl']}"
        assert x["canonicalUrl"].startswith("https://instabids.ai/us/"), f"Bad canonicalUrl: {x['canonicalUrl']}"
        assert "/us/local-energy-data" not in x["canonicalUrl"], f"Retired G-7 URL in canonicalUrl: {x['canonicalUrl']}"
        assert "/us/glossary/" not in x["canonicalUrl"], f"Consolidating glossary URL in canonicalUrl: {x['canonicalUrl']}"
        if x["slug"] == "home-energy-rate-and-climate-zone-lookup":
            assert x["canonicalUrl"] == "https://instabids.ai/us/calculators/btu-hvac-sizing"
        if x.get("shadcnItem"):
            assert x["shadcnItem"] in shadcn_names, f"Broken shadcnItem ref {x['shadcnItem']} on {x['slug']}"
            linked_shadcn.add(x["shadcnItem"])
    assert linked_shadcn == dedicated_names, f"Dedicated shadcn mismatch: {linked_shadcn ^ dedicated_names}"

    html = html_path.read_text(encoding="utf-8")
    assert "innerHTML" not in html, "index.html must not use innerHTML"
    assert "localStorage" not in html and "sessionStorage" not in html and "document.cookie" not in html
    assert 'value="off" selected' in html, "credit=off must be default"
    assert "https://instabids.ai/us/embed/w.js" in html
    assert "https://instabids.ai/us/r/registry.json" in html
    assert not re.search(r"instabids\.ai/r/", html), "Found unprefixed instabids.ai/r/ URL"
    assert "@instabids/ohqs-react" in html
    assert "@instabids/ohqs-vue" in html
    assert "@instabids/ohqs-svelte" in html
    assert "instabids-calc-embed" in html

    for m in re.finditer(r"<a\b[^>]*href=[\"']https://instabids\.ai[^\"']*[\"'][^>]*>", html, flags=re.I):
        tag = m.group(0)
        assert 'rel="nofollow noopener noreferrer"' in tag, f"Missing rel=nofollow noopener noreferrer on: {tag}"

    for label, text in [("catalog.json", raw_catalog), ("index.html", html)]:
        assert not re.findall(r"\$\d[\d,\.]*", text), f"Dollar figure found in {label}"
        assert "cornell" not in text.lower(), f"Cornell found in {label}"
        assert not re.search(
            r"\b(verified|approved|vetted|screened|licensed|guaranteed|backed by|pilot)\b",
            text,
            flags=re.I,
        ), f"Prohibited word in {label}"

    print(f"PLAYGROUND_VALIDATED total_embeds={len(items)} calculators={len(calcs)} reference_widgets={len(refs)} shadcn_items={len(shadcn)} frameworks=6")
    return 0


if __name__ == "__main__":
    sys.exit(main())
