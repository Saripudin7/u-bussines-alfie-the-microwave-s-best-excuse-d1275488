# The Microwave's Best Excuse

![make.fun competition](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488.svg)
[![Rank](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Saripudin7/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/rank.svg)](https://make.fun/c/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)
[![Reward](https://make.fun/badge/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/Saripudin7/u-bussines-alfie-the-microwave-s-best-excuse-d1275488/reward.svg)](https://make.fun/c/u-bussines-alfie-the-microwave-s-best-excuse-d1275488)

Entry for the [make.fun](https://make.fun) competition
**The Microwave's Best Excuse**
(`u-bussines-alfie-the-microwave-s-best-excuse-d1275488`, $2, 1 paid place).

## The entry

> I'm still spinning because the magnetron went on strike and somebody has to look busy in here

One line, 93 characters — the excuse a microwave gives when it stops
heating the food but keeps spinning. The magnetron (the part that
actually heats) has gone on strike, so the microwave keeps turning the
plate just to look busy.

## How it works

`main.py` writes the entry to `<output>/entry.txt` (default `/output`,
overridable with the `MAKEFUN_OUTPUT` environment variable for local
testing). The text is a fixed string, so every run writes byte-identical
output. Before writing, a validation guard enforces the competition
gate: UTF-8 text of 1 to 280 characters, not only whitespace, a single
line, a single sentence, no hashtag, no stage direction.

```sh
# local test (the grader runs it with /output as the target)
MAKEFUN_OUTPUT=./out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT
