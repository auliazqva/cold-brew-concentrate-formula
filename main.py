#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula (make.fun entry).

Workshop notes -- how the recipe was derived
============================================

Ratio math
----------
Ready-to-drink cold brew sits near 1:12-1:16 coffee:water by weight.
A concentrate must be stronger, then diluted back into that zone:

  * Brew ratio R (water per gram of coffee) and dilution 1:D
    (1 part concentrate + D parts water/milk) give an effective
    drinking ratio of roughly R x (1 + D), ignoring the liquid the
    grounds retain (about 1.5-2 g water per gram of coffee, so
    100 g coffee in 500 g water yields roughly 320-380 g concentrate).
  * 1:5 brewed, diluted 1:2  -> effective ~1:15: classic cold brew
    strength, sweet and chocolatey, not watery over ice melt.
  * 1:4 diluted 1:3 -> ~1:16 but the steep itself is so concentrated
    that extraction stalls unevenly and the cup turns muddy/bitter.
  * 1:8 diluted 1:1 -> ~1:16 too, but it is barely a concentrate:
    it takes twice the fridge space per serving and stales faster.

Steep physics: cold water extracts slowly and selectively (fewer
bitter acids than hot brewing). Coarse, breadcrumb-size grounds keep
surface area low so 16 h at 20 C reaches full sweetness without the
astringent over-extraction fine grounds give; fridge-only steeps
need 24 h+ and often taste sour/under-extracted at 16 h. Paper
filtration strips the fine particles that keep extracting in the
bottle, and never squeezing the grounds avoids forcing those bitter
fines and excess oils into the concentrate -- that is the pro secret.
Filtered water at a stated 20 C removes the two biggest home
variables (chlorine taste, fridge-vs-counter temperature swing).
Storage: sealed in the fridge the concentrate keeps about 7 days.

Variants scored (accuracy / clarity / reproducibility, each /5)
-----------------------------------------------------------------
A) 125 g + 500 g (1:4), 24 h fridge, dilute 1:3 .... 3 / 4 / 3 = 10
   Strong, but muddy, wasteful, fridge timing is temperature-lottery.
B) 100 g + 500 g (1:5), 16 h at 20 C, dilute 1:2 ... 5 / 5 / 5 = 15
   Round numbers, 1-litre jar friendly, effective ~1:15 in the cup.
C)  80 g + 640 g (1:8), 18 h at 20 C, dilute 1:1 ... 4 / 4 / 4 = 12
   Tastes fine but is not really a concentrate; poor storage value.
D) 100 g + 600 g (1:6), 12 h at 20 C, dilute 1:1.5 . 4 / 3 / 3 = 10
   Fractional dilution confuses beginners; 12 h can taste thin/sour.

Winner: B. Every number is round, every step is ordered, and the
180-character cap still leaves room for grind cue, water temperature,
filtration, the anti-bitterness secret and fridge life.
"""

import os
from pathlib import Path

RECIPE = (
    "100g breadcrumb-coarse coffee + 500g filtered 20°C water (1:5) "
    "in jar; stir, lid, steep 16h. Paper-filter; never squeeze "
    "grounds (bitter fines!). Dilute 1:2 water/milk; fridge 7d."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 180


def check_gate(text):
    chars = len(text)
    nbytes = len(text.encode("utf-8"))
    assert GATE_MIN_CHARS <= chars <= GATE_MAX_CHARS, (
        f"recipe is {chars} characters, gate allows "
        f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
    )
    assert text.strip(), "recipe must not be only whitespace"
    assert not text.startswith("\n") and not text.endswith("\n"), (
        "recipe must not start or end with a newline"
    )
    # The brief's required parts, checked so an edit can never drop one:
    # exact grams, grind cue, steep time, dilution, anti-bitterness secret.
    for part in ("100g", "500g", "breadcrumb-coarse", "16h",
                 "Dilute 1:2", "never squeeze"):
        assert part in text, f"recipe is missing required part: {part}"
    return chars, nbytes


def main():
    # Ratio sanity: 100 g coffee x 5 = 500 g water; diluted 1:2 the
    # cup lands near an effective 1:15, standard cold brew strength.
    assert 100 * 5 == 500
    assert 5 * (1 + 2) == 15
    chars, nbytes = check_gate(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_file = out_dir / "entry.txt"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file.write_text(RECIPE, encoding="utf-8")
    on_disk = out_file.read_text(encoding="utf-8")
    assert on_disk == RECIPE, "entry.txt does not match the recipe"
    assert len(on_disk.encode("utf-8")) == nbytes
    print(f"wrote {out_file} ({chars} characters, {nbytes} bytes)")


if __name__ == "__main__":
    main()
