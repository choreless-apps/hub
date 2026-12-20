#!/usr/bin/env python3
"""Copy the brand stylesheet (static/brand.css) to the product sites, byte for byte.

    python3 tools/sync_brand.py            # write the copies
    python3 tools/sync_brand.py --check    # only report copies that differ (exit 1)

The product repositories are private and sit next to this one on the owner's PC; a site that
isn't there is skipped. Copying publishes nothing: each site is deployed from its own repository.
For a new product, add its site folder to SITES and a --wash tint to brand.css.
"""

import sys
from pathlib import Path

HUB = Path(__file__).resolve().parent.parent
SITES = [HUB.parent / "splitmark/site", HUB.parent.parent / "office-link-migrator/site"]

master = (HUB / "static/brand.css").read_bytes()
stale = 0
for site in SITES:
    copy = site / "style.css"
    if not site.is_dir():
        print(f"skipped, not on this PC: {site}")
    elif copy.is_file() and copy.read_bytes() == master:
        print(f"up to date: {copy}")
    elif "--check" in sys.argv:
        print(f"DIFFERS: {copy}")
        stale = 1
    else:
        copy.write_bytes(master)
        print(f"written: {copy}")
sys.exit(stale)
