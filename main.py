#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Card.

Writes one recipe card (UTF-8 text) to entry.txt inside OUTPUT_DIR
(default: /output). Standard library only.
"""

import os

CARD = """MIDNIGHT GARLIC-CHILI SPAGHETTI
Crispy crumbs, glossy sauce, zero shopping.
Serves 1 | 12 minutes

100 g spaghetti
3 Tbsp olive oil, divided
1/3 cup stale breadcrumbs/crackers
4 garlic cloves, sliced
1/2 tsp chili flakes, plus extra
2 tsp bottled lemon juice
2 Tbsp grated cheese (if handy)
Salt, black pepper

1. Boil pasta in 2 L water + 1 Tbsp salt, 1 min shy of packet
time. Save 3/4 cup pasta water; drain.
2. Toast crumbs in 1 Tbsp oil, medium heat, 2 min to deep
gold. Set aside; salt lightly.
3. Low heat: remaining oil, garlic, chili, 2-3 min to pale
gold, never brown.
4. Pasta into skillet + 1/2 cup pasta water. Toss hard 60-90
seconds until glossy; splash in more if it tightens. That
starchy toss is the sauce.
5. Off heat: lemon, cheese, pepper. Taste for salt, shower
with crumbs and extra chili.

PRO TIP: Browned garlic is bitter garlic. If it colours fast,
splash in pasta water at once to stop it.
"""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CARD)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
