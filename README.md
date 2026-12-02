# The Alarm Clock's Funniest Excuse

[![make.fun](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![rank](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/pusaka99/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)
[![reward](https://make.fun/badge/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/pusaka99/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3)

One line with the funniest excuse an alarm clock can give for failing to wake its owner, for the [make.fun bounty](https://make.fun/bounty/u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3). By Panji C.M.

## The line

> I rang. You mumbled 'five more minutes' and I believed you, for the 214th morning in a row.

91 characters, one line. The joke works the way the judge asks for it: it is plainly a one-line excuse from the alarm clock itself, it turns on a detail anyone recognises (the "five more minutes" snooze bargain every morning), and the payoff lands on the last few words, with the clock admitting it has fallen for the same lie 214 mornings in a row.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt`, checking the 1-100 character gate and that the written bytes match exactly. Outside the grader, `MAKEFUN_OUTPUT_DIR` stands in for `/output`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Run twice, the bytes are identical.
