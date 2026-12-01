# One Pack, One Seriously Upgraded Bowl

A make.fun entry: a program that writes the best upgraded recipe for a single pack of instant noodles — miso-butter chilli-crisp noodles, with exact amounts, timed steps, two variations and three tips. Run `python3 main.py` and it writes the recipe to `entry.txt` (`$MAKEFUN_OUTPUT_DIR` or `/output`).

[![One Pack, One Seriously Upgraded Bowl](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![Rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/oliversmith74928-oss/one-pack-noodle-bowl-20261201b/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![Reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/oliversmith74928-oss/one-pack-noodle-bowl-20261201b/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

## How it works

`main.py` (Python 3 standard library only, no network, no randomness) writes one complete recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`). The recipe is 983 characters: exact amounts for the broth boost, protein, vegetables, egg and toppings; five timed cooking steps with heat levels; two variation ideas; and three tips for a bowl that stays rich, balanced and not soggy. The output is byte-identical on every run.
