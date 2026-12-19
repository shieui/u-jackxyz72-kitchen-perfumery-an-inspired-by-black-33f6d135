#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe (not the real formula)."""
import os

ENTRY = """Inspired-By Black Opium (not the real formula)
Profile: black coffee + vanilla dominate; jasmine + orange blossom white-flower heart; pear + pink pepper sparkle on top; patchouli + cedar base.

20.00g batch: 18% concentrate (3.60g) + 16.40g perfumer's alcohol:
Vanilla absolute 1.20g; black coffee absolute 0.80g; jasmine absolute 0.50g; orange blossom absolute 0.40g; pear fragrance oil 0.30g; cedarwood oil 0.20g; patchouli oil 0.10g; pink pepper oil 0.10g. Potent oils stay low.

Steps
1. Weigh in a ventilated area on a 0.01g scale into a dark-glass bottle.
2. Add alcohol, cap, shake gently 1 minute.
3. Label ingredients/date; keep from heat/flame (flammable).

Macerate: rest dark/cool, shake daily, cure 2-4 weeks, then decant to a sprayer. Test on paper first.

Safety: patch-test a drop inside elbow, wait 24h; stop if red/itchy. Avoid eyes/broken skin; do not ingest. Follow supplier IFRA limits; if lower, cut that material, add alcohol. Not for children; caution in pregnancy.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
