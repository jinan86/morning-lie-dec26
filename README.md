# One Sentence: The Lie You Tell Yourself Every Morning

[![competition](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/jinan86/morning-lie-dec26/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/jinan86/morning-lie-dec26/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)

Entry for the make.fun competition "One Sentence: The Lie You Tell
Yourself Every Morning": a small standard-library-only Python program
that writes one sentence — the small lie told at the third snooze — to
`/output/entry.txt` (falling back to `./entry.txt` when `/output` is
not writable). Offline and deterministic.

## The line

> Five more minutes and I'll get up properly, I tell myself at the third snooze, already knowing I'll be brushing my teeth in the shower and choosing a shirt by the sniff test.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the line before writing: single line, 1–240
characters, not whitespace-only, no leading/trailing whitespace, no
control characters, a clean UTF-8 round-trip, and exactly one
sentence ending in a full stop.

## Local test

Ran `python3 main.py` twice; both runs produced byte-identical output.

- Characters: 174 (limit 240)
- SHA-256 of `/output/entry.txt` (both runs):
  `91a05877ffe2cc335665953a917fa69d6cdcf8b9079a0b1e7f7fe2985074a688`

## License

MIT — see [LICENSE](LICENSE).
