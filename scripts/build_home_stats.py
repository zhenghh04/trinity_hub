#!/usr/bin/env python3
"""Refresh the home page's no-JavaScript statistics from committed JSON data."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = ROOT / "docs" / "index.md"
SOFTWARE = ROOT / "docs" / "software" / "software.json"
CAMPAIGNS = ROOT / "docs" / "campaigns" / "campaigns.json"


def statistics() -> dict[str, str]:
    software = json.loads(SOFTWARE.read_text())
    campaigns = json.loads(CAMPAIGNS.read_text())["campaigns"]
    smokes = software["smokes"]
    return {
        "apps": str(len(software["apps"])),
        "systems": str(len(software["systems"])),
        "recipes": str(sum(len(app.get("systems", {})) for app in software["apps"])),
        "smoke": f"{sum(row.get('state') == 'pass' for row in smokes)}/{len(smokes)}",
        "campaigns": str(len(campaigns)),
    }


def main() -> int:
    content = HOME.read_text()
    for key, value in statistics().items():
        pattern = rf'(<span class="tx-stat__n" data-stat="{key}">)[^<]*(</span>)'
        content, count = re.subn(pattern, rf"\g<1>{value}\g<2>", content)
        if count != 1:
            raise SystemExit(f"expected exactly one home statistic {key!r}, found {count}")
    HOME.write_text(content)
    print("refreshed home statistics from software.json and campaigns.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
