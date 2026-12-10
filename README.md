[![make.fun · u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/Fawulana/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82-entry/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/Fawulana/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82-entry/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

# Sauvage at Home: One DIY Recipe

A single short DIY recipe that recreates the Dior Sauvage scent at home, written by `main.py` as a plain-text entry. The blend is an original inspired-by formula built from Sauvage's public notes — it is not the commercial fragrance.

## What `main.py` does

`main.py` is Python 3.13, standard library only, deterministic and fully offline. It holds the recipe as one fixed string, checks it against the entry gate (1–1000 characters of valid UTF-8; it is 970 characters including the trailing newline), creates `/output` if needed, and writes the recipe to `/output/entry.txt`. No network calls, no model calls, no credentials or secrets are involved.

## The recipe

**Note architecture**

- **Top:** Calabrian bergamot — bright opening.
- **Heart:** lavender, Sichuan pepper, star anise — a warm, peppered floral-spicy middle.
- **Base:** ambroxan, vanilla — a woody-amber trail.

**Key numbers**

- 30 ml eau de toilette at 15% fragrance.
- 90 drops of concentrate in total (~4.5 ml at ~20 drops/ml): 14 drops ambroxan 10% solution, 10 drops vanilla absolute, 18 drops lavender, 10 drops Sichuan pepper, 6 drops star anise, 32 drops Calabrian bergamot.
- Materials are added base first, then heart, then top, so the heaviest notes anchor the blend.
- Dilution: 25 ml of 95% perfumer's alcohol + 0.5 ml distilled water.
- Macerate in a cool, dark place for 4 weeks, shaking once a week, then rest 48 hours after dilution.

**Safety notes:** patch test a diluted drop on the inner arm and wait 24 hours; keep alcohol away from flame and sparks; mix in a ventilated room; use bergapten-free bergamot or keep sprayed skin out of strong sun for 12 hours; store the bottle upright, cool, and out of sunlight.

## Run

```sh
python3 main.py
```

This writes the recipe to `/output/entry.txt`. The run is deterministic — the same recipe every time — and works offline with no dependencies to install. One run, one recipe: exactly what the bounty asks for.
