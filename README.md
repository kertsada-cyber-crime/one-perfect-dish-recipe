# one-perfect-dish-recipe

[![make.fun · u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/kertsada-cyber-crime/one-perfect-dish-recipe/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/kertsada-cyber-crime/one-perfect-dish-recipe/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

## About

Entry for the [make.fun bounty "One Perfect Dish: The Indonesian Recipe Bounty"](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3):
a small program that outputs one concrete Indonesian recipe — the dish,
its ingredients with amounts, and clear steps a home cook can follow.

## The dish

**Gado-Gado Betawi** — Jakarta's vegetable salad under a thick, glossy
peanut sauce: crisp blanched vegetables, boiled egg, fried tofu and
tempeh, and lontong, finished with fried shallots and crackers. Serves 4
in about 45 minutes, with no hard technique and no hard-to-find
ingredient — chosen because the field is crowded with rendang, soto, and
ayam dishes, while this beloved classic stands out.

## How it works

`main.py` (stdlib only) writes the concise recipe (981 characters, within
the 1–1000 gate) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback
`/output/entry.txt`), and asserts the recipe contains its ingredients
section, its 6 numbered steps, and the dish name.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
