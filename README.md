# Sign For The Evidence

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![rank](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/kiloan145-byte/makefun-late-to-work/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)
[![reward](https://make.fun/badge/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35/kiloan145-byte/makefun-late-to-work/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)

Entry for the [make.fun](https://make.fun) bounty
**[The Funniest One-Line Excuse for Being Late to Work](https://make.fun/bounty/u-anhtan7d123-the-funniest-one-line-excuse-for-being-873eee35)**.

The cat did it, but the narrator pays: 14 pizzas arrive as evidence,
and somebody has to stay home and sign for them.

> Sorry I'm late: my cat sat on my laptop, ordered 14 pizzas, and I had to stay home to sign for the evidence.

## Run

```bash
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Set `MAKEFUN_OUTPUT_DIR` to write elsewhere:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; no dependencies. The line is 108 characters
(limit: 140), validated by `main.py` before writing.

The gate requires UTF-8 text of 1 to 140 characters in
`/output/entry.txt`; this entry writes a single 108-character line.

## License

MIT — see [LICENSE](LICENSE).
