# Blinked Orange in Judgment

[![make.fun bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/Gyokuen01/blinked-orange-in-judgment/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/Gyokuen01/blinked-orange-in-judgment/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

Entry for the make.fun bounty
[The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef):
a program that writes one funny line, at most 200 characters, giving the
Wi-Fi router's excuse for dropping the connection in the router's own voice.

## How it works

`main.py` is deterministic. It validates the line against the gate
(1-200 characters, single line, no links, plain ASCII), then writes the
same line to `/output/entry.txt` on every run, mirroring to
`MAKEFUN_OUTPUT_DIR` or `OUTPUT_DIR` when the grader sets one, with mode
0644 so the scorer can read it. No network, no dependencies, Python 3
standard library only.

## The line

> Sorry, I saw your 3 a.m. search history, blinked my one orange light
> in silent judgment, and dropped the connection to protect us both.

Most of the field blames the neighbour's microwave, fainting, or dozens
of devices. This router has a more personal problem: it has seen the
search history, and its one orange light is the only face it can make.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).
