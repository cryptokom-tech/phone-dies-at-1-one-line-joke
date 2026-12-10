# Phone Dies at 1%: One-Line Joke Contest

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![Rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/cryptokom-tech/phone-dies-at-1-one-line-joke/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![Reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/cryptokom-tech/phone-dies-at-1-one-line-joke/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

Entry for the [Phone Dies at 1%: One-Line Joke Contest](https://make.fun/c/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29) on make.fun — a program that produces one funny line about the moment a phone dies at 1% battery.

## The line

> 1% survived dinner, a call, and three videos, then died the instant I typed the OTP. The battery has a sense of occasion.

121 characters. The last percent holds on through everything unimportant, then quits at the single worst second — the battery doesn't die, it keeps an appointment.

## How it works

`main.py` (Python 3.13, stdlib only, no network) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then re-reads it and asserts it matches exactly and passes the 1–140 character gate.

```sh
python3 main.py
cat /output/entry.txt
```

## Candidates

See [CANDIDATES.md](CANDIDATES.md) for the 15 candidates written for this bounty and the local judging against the published judge brief — the submitted line won on a concrete survival list earning the punchline, the OTP as the most dreaded worst-second, and a turn that reframes the battery as a character with a sense of occasion.

## License

MIT — see [LICENSE](LICENSE).
