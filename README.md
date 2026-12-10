# The Barista's Typo

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/Hasanrdp/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/Hasanrdp/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

Entry for the [Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) bounty on [make.fun](https://make.fun).

`main.py` writes one line to `/output/entry.txt`:

> Sorry I'm late — the barista spelled my name wrong on the cup, and legally I had to be that person all morning.

111 characters, one line, no traffic, no alarm, no cat — just a coffee cup
turning a typo into a binding legal identity.

## Run

```sh
python3 main.py
```

The program checks the line first — one line, 1–200 characters, matching
its pinned SHA-256 and byte count — and only then writes `/output/entry.txt`
(no trailing newline). Set `OUTPUT_DIR` to write somewhere else for a
local trial.
