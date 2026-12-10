#!/usr/bin/env python3
"""Sauvage at Home: one DIY recipe recreating the Dior Sauvage scent.

Writes exactly one short DIY recipe to /output/entry.txt (UTF-8,
1-1000 characters). Standard library only, deterministic, no network.
Honours $MAKEFUN_OUTPUT_DIR and --output.
"""

import argparse
import os
import sys

RECIPE = """DIY Dior Sauvage at Home \u2014 Eau de Parfum (30 ml, 20%)
TOP: Calabrian bergamot essential oil 12 drops (0.6 ml) \u2014 the bright citrus opening.
HEART: Sichuan pepper CO2 extract 4 drops, lavender essential oil 10 drops, star anise essential oil 3 drops \u2014 warm spice over clean floral.
BASE: ambroxan 0.15 g, vanilla absolute 6 drops (0.3 ml) \u2014 the musky-sweet drydown.
METHOD: 1) Dissolve the ambroxan in 6 ml perfumer's alcohol. 2) Add all oils, stir 30 seconds. 3) Macerate 14 days in a dark cupboard at 18\u201322 \u00b0C, shaking daily. 4) Dilute to 20% EDP: add 24 ml perfumer's alcohol, rest 48 hours, filter, bottle in amber glass.
SAFETY: Patch-test 1 drop on your inner forearm, wait 24 hours. Perfumer's alcohol is flammable \u2014 no flame, mix in a ventilated room. Store cool and dark; use within 12 months."""


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the Sauvage DIY recipe.")
    parser.add_argument("--output", default=None,
                        help="output directory (default: $MAKEFUN_OUTPUT_DIR or /output)")
    args = parser.parse_args(argv)
    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
