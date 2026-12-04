# Turn $25 Into More in 7 Days: One Line

[![competition](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/vickyair1/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/rank.svg)](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/vickyair1/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/reward.svg)](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

Entry for the [make.fun bounty "Turn $25 Into More in 7 Days: One Line"](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e).

## The line

> Mon 8am post on Nextdoor + 2 FB groups: flat-pack assembly $35 flat (shops $60+), $10 deposit books a slot. At 2 deposits spend $25: drill $18 + bits $7. 4 jobs by Sun = $140; if <2 deposits by Wed, refund, cut to $25 + free box haul-away.

239 characters. The plan sells flat-pack furniture assembly booked with deposits, so demand is proven before the $25 stake is spent.

## The arithmetic

- **Split of the $25:** used drill $18 + bit set $7 = $25. The drill is bought only after 2 deposits land, so the stake is never spent on speculation.
- **Price:** $35 flat per assembly (shops and Taskrabbit charge $55-60+; the in-box instructions make each job a 45-90 minute task). A $10 deposit books a slot and counts toward the $35.
- **Target:** 4 jobs by Sunday x $35 = **$140 cash**. Net gain $140 - $25 = $115, and the drill remains as a reusable asset.
- **Fees:** none. Payment is cash or instant transfer in person on completion; no platform payout lag, no shipping, no approval queue.
- **First step (within a day):** Monday 8am, post the offer on Nextdoor and 2 local Facebook groups.
- **Fallback:** if fewer than 2 deposits arrive by Wednesday, refund the deposits (the $25 is still intact), cut the price to $25, and add free box haul-away — packaging disposal is the customer's real pain point.

## Why it wins

1. **Followable route:** post, deposits, buy the tool, 4 paid jobs, cash. Lawful and in-person throughout; works in any town with flat-pack buyers; needs no car (the drill fits a backpack), no license, and no rare skill.
2. **Concreteness:** named service, named price ($35, $10 deposit), named split ($18 + $7), named venues, named rate anchor (shops $60+).
3. **Plausible numbers:** $140 from 4 deposit-backed jobs is a small workable claim. The deposit mechanic pre-validates demand, so the plan cannot lose the stake — unlike door-knocking routes that need a dozen stranger yeses.
4. **Speed + fallback:** posting takes minutes on Monday morning; the fallback refunds deposits and cuts price with added value instead of hoping harder.
5. **Compression:** 239 of 240 characters, every clause carrying a number, a venue, or the fallback. No filler.

## How it works

`main.py` is deterministic and uses only the Python standard library. It validates the bounty gate (UTF-8, 1-240 characters, one line) plus plan guards (the $25 split sums to $25; the target equals 4 x $35; deposit, first step, and fallback are present), then writes exactly the line above to `/output/entry.txt` with no trailing newline.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun repository owner claim
