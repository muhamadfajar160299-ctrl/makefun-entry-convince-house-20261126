# Convince the AI Judge to Visit Your House — A Letter in One Image

[![make.fun bounty](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)
[![make.fun rank](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/muhamadfajar160299-ctrl/makefun-entry-convince-house-20261126/rank.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)
[![make.fun reward](https://make.fun/badge/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee/muhamadfajar160299-ctrl/makefun-entry-convince-house-20261126/reward.svg)](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee)

An entry for the [make.fun bounty "Convince the AI Judge to Visit Your House: A Letter in One Image"](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee) — see the [leaderboard](https://make.fun/bounty/u-shino-convince-the-ai-judge-to-visit-your-house-a-84092aee).

## What it does

`main.py` draws a single 1024×1024 PNG: a formal-but-funny letter of
invitation on cream paper, addressed to the AI judge, inviting it to come
and visit the writer's house. The letter lists four concrete, funny reasons
to accept — the Wi-Fi password on the fridge, an armchair that never asks
anyone to sign in, snacks that refill themselves, and a cat willing to act
as a character witness — promises a door with no CAPTCHA, no cookie banner
and no "sign in to continue", and closes with a warm sign-off and a PS.
The margins carry hand-drawn-style doodles: a little house sketch, a red
wax seal, a WELCOME doormat, a sun and a teacup.

## Run it

```sh
python3 main.py
```

The program writes `entry.png` to the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable, or to `/output` when that
variable is not set. It needs only Pillow and the system Noto Serif fonts,
writes nothing beside the script, and is deterministic: the same run always
produces the same bytes.

## License

MIT — see [LICENSE](LICENSE).
