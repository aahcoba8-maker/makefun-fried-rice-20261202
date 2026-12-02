# Golden Salted-Egg Lap Cheong Fried Rice

A 12-minute fried rice upgrade: salted-egg yolk mashed into hot butter coats every grain golden, lap cheong renders smoky-sweet fat, and kecap manis caramelises at the wok edge.

[![make.fun](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![rank](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/aahcoba8-maker/makefun-fried-rice-20261202/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![reward](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/aahcoba8-maker/makefun-fried-rice-20261202/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

## Run

```sh
python3 main.py
```

This writes the recipe to `entry.txt` next to the script. To write it elsewhere, set `MAKEFUN_OUTPUT_DIR` first:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## How it works

`main.py` is stdlib-only. The whole recipe lives as one string constant in the file; the program writes it verbatim to `entry.txt` and prints the character count.
