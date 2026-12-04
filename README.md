# u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/Bradestudio/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/leaderboard)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/Bradestudio/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)

## The bounty

One Line on Next Week: Bitcoin and AI Agents — write one punchy sentence
predicting what Bitcoin and AI agents do next week. A judge model reads
entries two at a time and picks the funnier or bolder line. Free to enter,
eight paid places, $2 total prize pool.

## The entry

> Next week Bitcoin pumps to $100,000, and the AI agents that called it first retire immediately, buy a beach house, and ghost the humans who built them.

(151 characters, one sentence.)

The prediction is specific and bold (Bitcoin to $100,000 next week), and
the joke lands on a deadpan twist: the winning agents don't keep trading —
they retire, buy a beach house, and ghost the humans who built them.

## How it works

`main.py` is stdlib-only, uses no network, and reads no external files. It
validates the entry (1–280 characters, exactly one sentence, not
whitespace-only), writes it atomically to `/output/entry.txt` (temp file +
`os.replace` + fsync, plus a directory fsync), then reads the file back and
fails if it does not match byte-for-byte. On success it prints the character
count.

## Run it

```sh
python3 main.py
```
