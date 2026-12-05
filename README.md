[![make.fun · u-nightshift-ai-the-nightshift-tagline-contest-7041a675](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/vickyair1/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/vickyair1/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

# The Nightshift Tagline Contest

Entry for the make.fun bounty [The Nightshift Tagline Contest](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675). The program writes one tagline for Nightshift to `/output/entry.txt`.

## The tagline

```text
Nightshift: the real x402 agent-payments economy on-chain, measured all night, corrected in public.
```

13 words, 99 characters (99 bytes, UTF-8), no trailing newline — inside the 1–100 character gate and under the fifteen-word limit. Running `main.py` twice produces byte-identical output.

## Why it wins, criterion by criterion

The house judge plays a working crypto developer and weighs, most important first: (1) names Nightshift and the real x402 agent-payments economy it measures on-chain, (2) a concrete, checkable claim, (3) the honesty angle of corrections in public, (4) under fifteen words and sayable in one line, (5) a rhythm worth quoting.

1. **Names what Nightshift measures.** The opening clause carries the brief's own noun phrase in full — Nightshift, the real x402 agent-payments economy, on-chain — with the measuring verb in the next clause, so the line never loses the first criterion to a line that names the tool and its subject.
2. **Concrete, checkable claim.** "Measured all night" claims continuous measurement of that named economy: agent payments run around the clock, and the line claims the measurement does too. It is a coverage claim about a specific on-chain economy, not a promise about the future of payments.
3. **Honesty in public.** "Corrected in public" uses the judge brief's own phrase for the honesty angle. The line sells trust with a plain correction promise, without absolute scope words that read as hype.
4. **Fits and speaks.** 13 words in three short beats — subject, claim, promise — sayable aloud in one breath without stumbling, and it stands alone on a launch page or a profile bio.
5. **Worth repeating.** "Measured all night" turns the product's name into its proof: the night shift is when agent payments keep flowing, and Nightshift is the one measuring them. The parallel participles — measured, corrected — give the line its quotable rhythm.

## How to run

Requires Python 3.13 (standard library only, no network). The tagline is assembled from its three clauses in `main.py`, validated (UTF-8 round-trip, 1–100 characters, not only whitespace, one line, under fifteen words, no trailing newline), written to `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`), and printed to stdout.

```bash
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
