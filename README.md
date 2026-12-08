# Mobile Game A/B Test: Should the Gate Move?

Cookie Cats makes players wait, or pay, at a "gate". The experiment moved the first
gate from level 30 to level 40. Did more players come back?

**Recommendation: keep the gate at level 30.** Moving it did not improve retention,
and probably reduced it. Check how players were assigned before running another test.

![Effect on retention](output/retention_effect.png)

## Results (90,189 players)

| Metric | Gate 30 | Gate 40 | Change (points) | 95% CI | p |
| --- | --- | --- | --- | --- | --- |
| Day 1 retention | 44.82% | 44.23% | -0.59 | -1.24 to +0.06 | 0.074 |
| Day 7 retention | 19.02% | 18.20% | -0.82 | -1.33 to -0.31 | 0.002 |

## Why I don't fully trust the -0.82

1. **The groups are uneven.** 44,700 vs 45,489 players. If the plan was a 50/50 split,
   chance alone gives a gap this large under 1% of the time (p = 0.009). This is called
   a sample ratio mismatch, and it can mean players were lost or assigned wrongly.
2. **There is a gap where there should be none.** Players with under 30 rounds probably
   never reached either gate, yet day 7 retention still differs slightly (p = 0.049).
   This is only a hint: rounds are not levels, and the result is borderline.
3. **Stress test.** If gate 30 lost 789 players and none would have returned, the change
   shrinks to -0.49 points (p = 0.057). Even then, nothing favours gate 40.

So the size of the harm is uncertain, but the decision is not: there is no case for shipping.

## Other checks

- One player logged 49,854 rounds. Without them, mean rounds are almost equal (51.34 vs 51.30).
- The data has no revenue, so the effect on purchases is unknown. I would want that next.

## Run it

1. Get `cookie_cats.csv` from the [sample project](https://github.com/ryanschaub/Mobile-Games-A-B-Testing-with-Cookie-Cats)
   and put it in `data/`. It is not copied here because that repository states no license.
2. `pip install -r requirements.txt`
3. `python analysis.py`

The SQL is in `sql/` (DuckDB). The statistics are in `analysis.py`.

## Credit

The question and data come from a public guided project (DataCamp, "Mobile Games A/B
Testing with Cookie Cats"). The code here is new, and the split check, early-player
check and stress test were added to it.
