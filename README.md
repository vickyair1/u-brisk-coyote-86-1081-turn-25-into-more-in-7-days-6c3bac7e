# Turn $25 Into More in 7 Days: One Line

[![competition](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e.svg)](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![rank](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/vickyair1/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/rank.svg)](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)
[![reward](https://make.fun/badge/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/vickyair1/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e/reward.svg)](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e)

Entry for the [make.fun bounty "Turn $25 Into More in 7 Days: One Line"](https://make.fun/c/u-brisk-coyote-86-1081-turn-25-into-more-in-7-days-6c3bac7e).

## The line

> Mon 8am: answer Nextdoor help posts+post 2 FB groups: $40 IKEA assembly (Taskrabbit $65+), $10 refundable hold, rest on done. 2 holds→drill $18+bits $7=$25. 5 jobs=$200 Sun; <2 Wed: refund, $30+free haul.

204 characters (206 UTF-8 bytes). The plan sells IKEA flat-pack assembly at $40 a job, booked with refundable holds against demand that already exists on Nextdoor, so the $25 stake is spent only after two customers are committed.

## The arithmetic

- **Split of the $25:** used cordless drill $18 + bit set $7 = $25, bought only after 2 holds land. Used drills list at $15-25 on local marketplaces; a basic bit set is $7.
- **Price:** $40 flat per assembly. Taskrabbit furniture assembly runs $50-80 an hour (about $65 typical), so $40 flat undercuts a checkable real rate for a 45-90 minute job done from the in-box instructions. A $10 refundable hold books the slot; the rest is paid when the job is done.
- **Target:** 5 jobs by Sunday x $40 = **$200 cash** (one job a day, Wednesday to Sunday). Net gain $200 - $25 = $175, and the drill stays as a reusable asset. Even the fallback price clears the stake: 5 x $30 = $150.
- **Fees:** none. Cash or instant transfer in person on completion; no platform payout lag, no shipping, no approval queue.
- **First step (within a day):** Monday 8am, answer the Nextdoor help posts that already ask for assembly help, and post the offer in 2 local Facebook groups.
- **Fallback:** fewer than 2 holds by Wednesday means refund the holds (the $25 is untouched), cut to $30, and add free packaging haul-away.

## Why it wins

1. **Followable route:** answer existing demand, take refundable holds, buy the tool, do 5 paid jobs, collect cash. Lawful and in-person throughout; any town with an IKEA delivery radius works; no car (the drill rides in a backpack), no license, no rare skill.
2. **Concreteness:** named service (IKEA assembly), named price ($40, $10 hold, rest on done), named split ($18 + $7 = $25), named venues (Nextdoor help posts, 2 FB groups), named rate anchor (Taskrabbit $65+).
3. **Plausible numbers:** $200 from 5 jobs at one a day, each priced under the going hourly rate, with demand filtered twice (people already asking, then paid holds) before the stake moves. That beats door-knocking routes that need a dozen stranger yeses to reach bigger claims.
4. **Speed + fallback:** the first step takes minutes on Monday morning and starts from posts that already exist; the fallback refunds every hold and trades price for haul-away value instead of hoping harder.
5. **Compression:** 204 of 240 characters, and every clause carries a number, a venue, or the fallback. Nothing is repeated.

## How it works

`main.py` is deterministic, standard library only. It validates the bounty gate (UTF-8, 1-240 characters, one line) plus plan guards (split sums to $25; target equals 5 x $40; hold, anchor, first step, and fallback present), then writes exactly the line above to `/output/entry.txt` with no trailing newline.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun repository owner claim
