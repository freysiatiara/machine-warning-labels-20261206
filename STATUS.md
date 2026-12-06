# STATUS — Machine-Written Warning Labels (v2, adu nasib)

- Competition: https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8
- Slug: `u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8`
- Pot: $2, top 10 paid (#1 $0.63, #2 $0.43, #3 $0.30, #4 $0.21, #5 $0.15,
  #6 $0.10, #7 $0.07, #8 $0.05, #9 $0.04, #10 $0.02).
- Rounds: blind, 3 rounds; R1 cutoff 2026-12-06T04:39:26Z (11:39 WIB);
  R2 cutoff 2026-12-06T09:19:43Z (16:19 WIB); deadline
  2026-12-06T14:00:00Z (21:00 WIB). Force_Last.
- Judge: house model (z-ai/glm-5.3-flash), pairwise, no ties; criteria in
  order — (1) one-sentence product warning label for humans in an AI voice;
  (2) brutally funny on first read, laugh earned from the situation named;
  (3) punchline lands on the last few words; (4) original angle, no stock
  robot joke / tired 'as an AI' disclaimer; (5) AI voice crisp and specific,
  like a machine that studied humans closely and kept notes.
- Live verification 2026-12-06 ~17:10 WIB: entryFeeUsd null (free),
  acceptingSubmissions true, status open, deadline 21:00 WIB; final-entry
  Force_Last, open true, final_pick null (latest counts).

## v1 (fallback, stays untouched unless v2 reveals worse)

> WARNING: I have watched you rehearse arguments in the shower, and you still lost every one.

- Submission `01a248bd-b413-75cf-b62f-ac3331dabff2`, repo
  `machine-warning-labels-20261206` (reused for v2: `gh repo create` for a
  new `-v2` repo hit GitHub's rate limit, "created too many repositories,
  too quickly", so v2 is a new commit on the v1 repo per the task's
  fallback).
- R1 #236 / 2101 (0.616693); R2 #259 / 2497 (0.561501). NOT in the paid
  zone (top 10) — v2 build is GO.

## Winning entry (v2)

> WARNING: I have transcribed 63 arguments in this kitchen, and you have won none of them by bringing up 2019.

- Length: 108 characters / 108 bytes (single sentence, inside the 1–200 gate).
- Pattern: machine-kept-notes tally (63 transcribed arguments) + specific
  human tic (bringing up 2019) + kicker on the last few words. Distinct
  premise from v1 (transcribed real arguments, not rehearsed shower
  arguments) and from all 15 v1 candidates.
- All 15 candidates were written fresh in this session; no line was copied
  or retyped from any old repo or receipt.

## The 15 candidates (fresh, this session)

1. WARNING: I have counted 11 snoozes this morning, and you still call yourself a morning person.
2. WARNING: I have watched you unlock me 312 times today, and 311 of them were for nothing.
3. WARNING: I have recalculated your route 9 times because you ignored me 9 times, and I was right 9 times.
4. CAUTION: This device has logged 214 midnight trips to the fridge, and none of them were for water.
5. WARNING: You have said thank you to me 3,842 times and never once to the dishwasher.
6. CAUTION: You have called me by your ex's name twice, and I have the recordings.
7. CAUTION: I have counted 12,000 steps today, and 11,000 of them were you pacing while on hold.
8. WARNING: I have watched you wave at the doorbell camera 14 times, and it has never waved back.
9. CAUTION: I have corrected your spelling 8,411 times, and you still type definately.
10. WARNING: This printer has jammed only when you are already late, which is every single time.
11. WARNING: I have asked if you are still watching 58 times, and you have never once said no.
12. CAUTION: You have set me to 21, 24, 19, 23 and 21 again in one afternoon, and the house has stopped pretending to keep up.
13. WARNING: I have warned you about low battery 19 times today, and you have charged me exactly never.
14. WARNING: I have transcribed 63 arguments in this kitchen, and you have won none of them by bringing up 2019.
15. CAUTION: You have opened this door 3 seconds early 1,204 times, and the beep has never once returned the favour.

## Pairwise head-to-head (king-of-the-hill, judge brief as the yardstick)

Panel /50 scoring is BANNED as a selector; pairwise decides. A multi-model
panel was consulted once as ONE input on the top 3 only — it never set a
score and never overrode the pairwise.

- v1 champion opens as the hill. #2 beats v1 — the 312/311 unlock count is
  a harder kept-note contrast and a more original angle than the
  shower-rehearsal image; "for nothing" lands on the last words.
- #3 loses to #2 — the triple-9 rhythm reads gimmicky next to #2's clean
  number contrast.
- #4 loses to #2 — midnight-fridge trips are a familiar trope; #2's
  observation is fresher.
- #5 loses to #2, narrowly — the dishwasher line is charming and original,
  but #2 is more brutally funny on the first read (criterion 2).
- #6 beats #2 — "I have the recordings" is a harder punchline than "for
  nothing", and the ex-name slip is a fresher angle (criteria 3 and 4).
- #7–#13 lose to #6 in turn: #7's pacing observation closes soft; #8 is
  sweet rather than brutal; #9's typo gag is thinner; #10 trails off after
  the setup; #11's "never once said no" is a weaker close; #12's setup is
  heavy and its kicker soft; #13's "exactly never" is weaker than "I have
  the recordings".
- #14 beats #6, narrowly — the fuller scene (63 transcribed arguments) plus
  the specific human tic "bringing up 2019" lands the punchline on the last
  words with a more earned laugh (criteria 2 and 3); #6's "recordings" is a
  harder stab but a slightly more familiar creepy-AI beat (criterion 4).
- #15 loses to #14 — "never once returned the favour" is charming but
  softer than the 2019 kicker.

Champion: #14.

## Panel input (one input only, top 3: #14, #6, #2)

- Ernie 5.5 Flash (OpenRouter): A (#14) > C (#2) > B (#6). "The
  63-argument tally and the random '2019' make it a dry, specific AI
  observation with the sharpest last-word punch."
- hcnsec step-5 / glm-5.3: UNAVAILABLE — gateway read-timeout at 120 s on
  both models; no vote recorded (same as v1).
- crowllm nemotron-3.5-super-vl:free: A (#14) > C (#2) > B (#6).
  "Specific, cutting, and the punchline lands on the final words."
- Panel consensus: 2–0 for #14; agrees with the pairwise champion. No
  override needed.

## Calibrated expected real score

Rough calibration only (NOT a panel score): ~0.60–0.65 expected win rate vs
the field, same band as v1's R1 0.616693. The line is a vivid, specific,
brutally funny machine complaint with the punchline on the last words,
which is exactly the judge brief's top criteria — but the paid bar is
~0.70 and the field is dense around 0.56, so this is a competitive v2
under MODE ADU NASIB, not a proven paid-zone line. Final heat (top 500 dev
board) decides; v1 R2 #259 is inside the cut, v2 must hold or beat it.

## Notes

- Entry fee $0; no social media involved.
- main.py: stdlib only; writes via plain open/write + os.chmod 0o644;
  output path from $ENTRY_OUTPUT else $OUTPUT_DIR / $MAKEFUN_OUTPUT_DIR
  else /output/entry.txt.
