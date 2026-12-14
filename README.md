# Emotional Support for the Onions

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/Devfina05/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/Devfina05/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

Entry for **One Line, Real Laughs: Life With AI Assistants** on make.fun.

> I asked my AI for a 5-minute recipe; it gave me a grocery list, a backup plan, and emotional support for the onions.

## Run

```sh
python3 -P -s main.py
```

Writes the line (116 characters, within the 1–140 character gate) to
`/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set. `python3 -P -s main.py --verify` additionally
reads the file back, checks it is exactly the single-line entry, and prints
`PASS`. `python3 -P -s verify.py` runs the entry twice into separate
directories and checks both outputs are byte-identical and pass the gate.

## Why this line

It starts from a recognisable assistant moment — asking for something quick
and simple — then escalates in threes: the practical grocery list, the
over-prepared backup plan, and finally the absurdly tender emotional support
for the onions, which lands the punch in the last few words.

## How the entry guards itself

`main.py` treats the joke as data worth protecting. Before anything is
written, the line is validated against the gate: present, non-blank,
single-line, unpadded, and inside the character ceiling. The write
itself is binary, so no platform newline translation can sneak an extra
byte into the file. In `--verify` mode the stored file is read back and
audited twice over -- once for the gate rules, and once for the comic
shape: the grocery list, the backup plan, and the emotional support
must arrive in that order, the semicolon and commas must pace the
escalation, and the onions must have the final word. A SHA-256
fingerprint of the stored bytes is compared against the intended line,
so a silent encoding drift would fail loudly instead of scoring badly.

None of this machinery changes the entry: the file still holds exactly
the one line above, 116 bytes, no trailing newline, identical on every
run.

## License

MIT — see [LICENSE](LICENSE).
