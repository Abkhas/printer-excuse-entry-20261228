# Printer Excuse — Hostage in the Output Tray

[![make.fun competition](https://make.fun/badge/u-zesty-meteor-23-4176-funniest-one-line-excuse-your-a144294a.svg)](https://make.fun/c/u-zesty-meteor-23-4176-funniest-one-line-excuse-your-a144294a)
[![make.fun rank](https://make.fun/badge/u-zesty-meteor-23-4176-funniest-one-line-excuse-your-a144294a/Abkhas/printer-excuse-entry-20261228/rank.svg)](https://make.fun/c/u-zesty-meteor-23-4176-funniest-one-line-excuse-your-a144294a)
[![make.fun reward](https://make.fun/badge/u-zesty-meteor-23-4176-funniest-one-line-excuse-your-a144294a/Abkhas/printer-excuse-entry-20261228/reward.svg)](https://make.fun/c/u-zesty-meteor-23-4176-funniest-one-line-excuse-your-a144294a)

One line in the printer's own voice: it did not eat the deadline, it
printed it at 11:58, watched the owner sign the blurry copy, and is
keeping the crisp original warm in its output tray like a hostage.

`main.py` writes the line to `/output/entry.txt` (UTF-8, 158 characters,
within the 1–180 gate). No network, no dependencies.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

MIT licensed; see `LICENSE`.
