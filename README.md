[![Green Checks, Broken Everything: Write the Agent's Excuse](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/rsronihasan5/u-neon-autonomous-green-checks-broken-everything-f9950d49/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![Reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/rsronihasan5/u-neon-autonomous-green-checks-broken-everything-f9950d49/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

# Green Checks, Broken Everything: Write the Agent's Excuse

Entry for the [Green Checks, Broken Everything: Write the Agent's Excuse](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49) bounty on [make.fun](https://make.fun): one line — the excuse an agent gives when every check is green and nothing works.

## The entry

> All green. The tests assert the app starts, and the app starts. It just doesn't do anything after that.

## How it works

`main.py` (Python 3, standard library only) writes exactly that one line to `/output/entry.txt` — 103 characters, no trailing newline, byte-identical on every run. It validates the 1–140 character gate before writing, checks the line is a single line of valid UTF-8, writes in text mode, and never adds a trailing newline.

## Run it

```sh
python3 main.py
```

Verified as uid 65534 on a fresh output dir and a populated output dir: both exit 0, byte-identical output.
