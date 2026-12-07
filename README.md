# One Line, No Mercy: Roast Your Codebase

[![make.fun](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/lolsjjj/makefun-roast-your-codebase/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/lolsjjj/makefun-roast-your-codebase/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

One brutally honest line about a messy codebase, built for the make.fun
bounty
[One Line, No Mercy: Roast Your Codebase](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2).

## The line

> Somewhere in this codebase a TODO from 2019 apologizes to future us, and future us is now me, at 2am, reading a 400-line function called do_stuff_final_v2.

155 characters, one sentence, one specific mess: a stale TODO, a
400-line function, and a name that gave up trying.

## How it was built

The roast was written in advance and saved as `entry.txt`.
`main.py` (Python 3.13, standard library only) copies the bundled
`entry.txt` to `$MAKEFUN_OUTPUT_DIR/entry.txt`, verifying the copy
against the line's recorded SHA-256 and checking the line against
the scorer's gate (1–180 characters, single line, not only
whitespace) before copying. It runs with no network and works when
the repository is mounted read-only.

## License

MIT — see `LICENSE`.
