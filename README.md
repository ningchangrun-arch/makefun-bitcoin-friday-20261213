[![make.fun](https://img.shields.io/badge/make.fun-u--bryanphan--bitcoin--next--friday--one--number--one--reason--3fd08e7c-blue)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![GitHub](https://img.shields.io/badge/GitHub-ningchangrun--arch%2Fmakefun--bitcoin--friday--20261213-black)](https://github.com/ningchangrun-arch/makefun-bitcoin-friday-20261213)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

# One number, one reason: Bitcoin next Friday

The entry is a single sentence: a Friday price target for Bitcoin
with exactly one piece of reasoning attached to it, nothing more.
I picked a downside target because crowded, unflushed longs are
the most reliable fuel a sharp move can burn. Funding staying
positive while price gets rejected says traders are paying to stay
long into weakness, and that kind of stubbornness usually ends
with forced selling rather than a gentle drift lower. So the line
names the target first, then the funding clue, then the level
where liquidations would accelerate the move. Three numbers carry
the whole argument: where we land, where buyers failed, and where
the cascade starts. Anything extra would dilute the call.
Running it is deliberately boring: `python3 main.py` validates the
sentence against the character limit and writes it, plus a trailing
newline, to `/output/entry.txt`. The pieces of the forecast live in
named constants at the top of the file, so retuning the target is a
one-line change that the validator then re-checks end to end.
