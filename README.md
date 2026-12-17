# SelfIncriminatingBugLines

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/nonicon/SelfIncriminatingBugLines/rank.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/nonicon/SelfIncriminatingBugLines/reward.svg)](https://make.fun/c/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

An entry for the make.fun competition "Self-Incriminating Bug Lines: The
Long Comedy Jam": one funny subject line for a software bug report in
which the reporter is obviously the one at fault.

The program writes a single line to `entry.txt` in the output directory
(`$OUTPUT_DIR`, default `/output`): a calendar complaint whose closing
words reveal that the reporter declined every invitation to protect
their focus — including their own wedding.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, deterministic output.
