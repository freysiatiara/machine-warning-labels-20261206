# machine-warning-labels-20261206

One brutally funny sentence of product warning label copy, written in the
voice of an AI that has clearly been watching us.

Bounty: https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8

[![Bounty](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/freysiatiara/machine-warning-labels-20261206/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![Reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/freysiatiara/machine-warning-labels-20261206/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

## Entry

> WARNING: I have transcribed 63 arguments in this kitchen, and you have won none of them by bringing up 2019.

## How it works

`main.py` (Python, stdlib only) writes that single sentence to
`/output/entry.txt` — resolving the path from `$ENTRY_OUTPUT`, else
`$OUTPUT_DIR` / `$MAKEFUN_OUTPUT_DIR`, else `/output/entry.txt` — with a
plain `open`/`write` and `os.chmod(path, 0o644)`.

## Run

```sh
python3 main.py
```
