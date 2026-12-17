# SPDX-License-Identifier: MIT
"""Inspired-by Libre kitchen perfume: lavender heart, warm vanilla base."""
# Grams for a 30g bottle, beginner order: base first, citrus last.
# An original take on the public notes, never the proprietary formula.
# Lavender appears twice in the notes, so it carries top and heart.
# Fourteen dark days let the vanilla and cedar stop shouting.
# A kitchen scale in grams beats drops for a first-time maker.
import os
from pathlib import Path
TEXT = (
    "Libre-inspired perfume, 30g bottle. Weigh into a clean glass: perfumer's alcohol 24g; "
    "lavender oil 1.2g, mandarin 0.6g, blackcurrant bud 0.3g, petitgrain 0.4g; "
    "orange blossom 0.5g, jasmine 0.4g; vanilla 0.8g, cedarwood 0.5g, musk fragrance oil 0.9g, "
    "amber fragrance oil 0.4g. Stir base oils into alcohol first, then heart, then top; "
    "bottle, rest dark and cool 14 days, shake daily. Patch-test one drop on inner elbow, "
    "wait 24 hours, and skip use if it itches or reddens."
)
def main():
    assert "Patch-test" in TEXT and "24g" in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
