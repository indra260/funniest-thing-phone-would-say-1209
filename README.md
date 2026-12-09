[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/indra260/funniest-thing-phone-would-say-1209/rank.svg)](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/indra260/funniest-thing-phone-would-say-1209/reward.svg)](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

# The Funniest Thing Your Phone Would Say

A [make.fun](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef) entry: one line in the phone's own voice, inside the 1-200 character gate.

> You bought me a case after the third drop. That's not protection, that's an apology with corners.

## About

Bounty: [The Funniest Thing Your Phone Would Say](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef) on make.fun ($2, one paid place).

This v2 replaces the v1 snooze/ex-text line, which sat at R2 #131/2359
with a falling score. The new joke is a grievance with a history: the
case arrived three drops late, so it is not protection, it is an apology
with corners. The phone speaks from the third word ("bought me"), and
the twist lands last. It won an internal duel of twelve candidates
scored against the judge's criteria (laugh, one clear idea, phone voice,
surprising turn, second-read survival), beating the incumbent 22.0 to
19.5 out of 25; see `DUEL.md` for the full bracket and fatal-flaw check.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` is standard-library only and deterministic: it asserts the gate
(one line, 1-200 characters, first-person phone voice, UTF-8), writes
the line plus a trailing newline to `/output/entry.txt`, and reads the
bytes back to verify them.

## Repository

https://github.com/indra260/funniest-thing-phone-would-say-1209

## License

MIT - see `LICENSE`.
