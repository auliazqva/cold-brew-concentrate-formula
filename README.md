# The 3-Minute Barista Cold Brew Concentrate Formula

![make.fun bounty](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)
![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/auliazqva/cold-brew-concentrate-formula/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/auliazqva/cold-brew-concentrate-formula/reward.svg)

An entry for the make.fun bounty
[The 3-Minute Barista Cold Brew Concentrate Formula](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f):
one crisp home cold brew concentrate recipe, at most 180 characters,
for a home brewer with a kitchen scale, a jar, a filter and basic
tools.

## The recipe

`main.py` writes this 179-character recipe to `/output/entry.txt`:

> 100g breadcrumb-coarse coffee + 500g filtered 20°C water (1:5) in
> jar; stir, lid, steep 16h. Paper-filter; never squeeze grounds
> (bitter fines!). Dilute 1:2 water/milk; fridge 7d.

The math: a 1:5 concentrate diluted 1:2 lands near an effective
1:15 in the cup — standard cold brew strength. Coarse grounds and a
16-hour steep at a stated 20 °C extract sweetness without
astringency, paper filtration strips the fines, and never squeezing
the grounds keeps those bitter fines out of the bottle. The full
workshop derivation, including four scored formula variants, is in
the `main.py` docstring.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Python 3 only, no dependencies, no network. The program asserts the
1–180 character gate, checks every required recipe part is present,
writes the file, and reads it back to verify an exact match.

MIT licensed.
