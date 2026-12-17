"""Write the vanilla-coffee room scent recipe to /output/entry.txt."""

import hashlib
import os

EXPECTED_BYTES = 793
EXPECTED_SHA256 = "e1f20e2a5f6f6818672bb685c0d0a15d91f792750451a4996dcf03327d766ff7"

TEXT = """Velvet Vanilla Espresso Room Simmer

Ingredients: 750 ml water, 18 g coffee beans coarsely cracked, 1 vanilla pod (3 g) split/scraped or 2 tsp extract, 1 tsp cocoa, 2 green cardamom pods crushed, 1 strip orange peel (5 g), pith removed, 1 tsp brown sugar, 1 cinnamon stick (2 g).

1. Add all but extract to a small pan; heat to 80-85 C, steaming, never boiling, so coffee stays smooth, not bitter.
2. Hold at barest simmer 45-60 min, topping up with hot water; stir extract in for last 10 min if using it.
3. Rest 5 min; set warm pan in room, away from children/pets. Reheat once next day; discard after 48 h.

Scent: espresso in creamy vanilla, cocoa bridging them, cardamom/orange lifting the top, cinnamon sugar beneath - plush, never cloying. Room scent only: do not drink or put on skin.
"""


def main() -> None:
    data = TEXT.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(TEXT) <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
