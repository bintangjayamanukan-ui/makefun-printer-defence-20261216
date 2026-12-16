# The Printer's Defence

![Python](https://img.shields.io/badge/python-3.x-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Entry](https://img.shields.io/badge/make.fun-bounty_entry-orange)

Entry for the make.fun bounty **The Printer's Defence**: the office printer
explains, in its own voice, why it jammed five minutes before a big deadline.

`main.py` (no dependencies) writes one line to `/output/entry.txt`, falling
back to `output/entry.txt` or `./entry.txt` when `/output` is not writable:

> Five minutes before your deadline, I jammed on page 14 on purpose: that chart was lying, and I won't be an accomplice.

Run it with:

```sh
python3 -P -s main.py
```
