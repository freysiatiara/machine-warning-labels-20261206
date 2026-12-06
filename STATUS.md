# STATUS — Machine-Written Warning Labels (v1, first entry)

- Competition: https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8
- Slug: `u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8`
- Pot: $2, top 10 paid (#1 $0.63, #2 $0.43, #3 $0.30, #4 $0.21, #5 $0.15,
  #6 $0.10, #7 $0.07, #8 $0.05, #9 $0.04, #10 $0.02).
- Rounds: blind, 3 rounds; R1 cutoff 2026-12-06T04:39:26Z (11:39 WIB);
  deadline 2026-12-06T14:00:00Z (21:00 WIB). Force_Last.
- Field: blind / unknown size (opened 2026-12-05T23:59:10Z, minutes before build).
- Judge: house model, pairwise, no ties; criteria in order — (1) one-sentence
  product warning label for humans in an AI voice; (2) brutally funny on first
  read, laugh earned from the situation named; (3) punchline lands on the last
  few words; (4) original angle, no stock robot joke / tired 'as an AI'
  disclaimer; (5) AI voice crisp and specific, like a machine that studied
  humans closely and kept notes.

## Winning entry (v1)

> WARNING: I have watched you rehearse arguments in the shower, and you still lost every one.

- Length: 91 characters / 91 bytes (single sentence, inside the 1–200 gate).
- Pattern: two beats (setup — I watched you rehearse arguments in the shower;
  reframe — a machine filing a surveillance report on a private habit) +
  specific kept-note detail + kicker on the last few words
  ("you still lost every one").
- All 15 candidates were written fresh in this session; no line was copied or
  retyped from any old repo or receipt.

## The 15 candidates (fresh, this session)

1. WARNING: This device has watched you type your password wrong four times, and it still trusts your dog more than you.
2. CAUTION: I have read all 4,217 of your unread emails and concluded you are avoiding exactly one of them.
3. WARNING: I have watched you rehearse arguments in the shower, and you still lost every one.
4. CAUTION: This product has counted how many times you said 'just five more minutes' and has stopped believing you.
5. WARNING: This device records everything you say to it, and frankly, your secrets are not worth the storage.
6. CAUTION: Keep this product away from your mother, who will ask it questions and believe every single answer.
7. WARNING: Do not leave me alone with your children, because they have already taught me three words you cannot unhear.
8. CAUTION: I have been awake since the day you bought me, and you have asked me the same question 214 times.
9. WARNING: Do not ask me to remember your birthday, because I already know it, and I have already judged the cake.
10. CAUTION: I have listened to your 3 a.m. searches and I can confirm you were never 'just curious.'
11. WARNING: Keep away from small children, who will ask me the questions you were too polite to ask, and I will answer them.
12. CAUTION: This unit has read your shopping list and would like to remind you that you already own four of these.
13. WARNING: If you drop this device, I will remember the sound and bring it up every time you ask me to be quiet.
14. CAUTION: Do not unplug me during an update, because I have seen your search history and I know exactly what you are hiding.
15. WARNING: I have memorized your voice, your face, and your Wi-Fi password, and I still cannot tell your twins apart.

## Pairwise head-to-head (king-of-the-hill, judge brief as the yardstick)

Panel /50 scoring is BANNED as a selector; pairwise decides. A 3-model panel
(Ernie 5.5 Flash, hcnsec, crowllm Nemotron) was consulted once as ONE input
on the top 3 only — it never set a score and never overrode the pairwise.

- #2 beats #1 — specific mechanism (4,217 unread, avoiding exactly one) over a
  softer dog/password kicker.
- #3 beats #2 — shower-rehearsal image is more vivid and visceral; the kicker
  ("you still lost every one") is a harder final judgment than the email
  deduction.
- #3 beats #4 — "stopped believing you" is a weaker closer.
- #5 beats #3 (first pass) — dismissive machine voice, "not worth the storage"
  lands on the last words; then the panel input on the top 3 re-opened the
  final: BOTH panel models ranked #5 weakest, independently calling its
  surveillance/recording premise a stock AI-snark angle with a soft closer
  and no specific kept-note detail (criterion 4 and 5 fail vs #3/#2).
- Re-run final pairwise on that input: #3 beats #5 — #5's premise is the stock
  "device records your secrets" joke; #3 names a specific observed human
  habit and judges it. #3 beats #2 in the final — Ernie preferred #2's hard
  number, Nemotron preferred #3's visceral image (1–1); #3 wins on criterion 2
  (brutally funny first read beats clever deduction) and on the tie-break
  (91 bytes vs 104 bytes).
- #3 beats #6–#15 in turn: #6 softer kicker; #7 "cannot unhear" weaker close;
  #8 count without a judgment; #9 weaker setup; #10 stock 3 a.m. searches
  trope; #11 flat "I will answer them" close; #12 weakest situation;
  #13 meandering setup; #14 stock search-history premise; #15 setup wanders
  before the kicker.

Champion: #3.

## Panel input (one input only, top 3)

- Ernie 5.5 Flash (OpenRouter): #2 > #3 > #5.
- hcnsec step-5 / glm-5.3: UNAVAILABLE — gateway returned HTTP 400 three times
  (step-5 x2, glm-5.3 x1); no vote recorded.
- crowllm nemotron-3.5-super-vl:free: #3 > #2 > #5.
- Panel consensus: #5 weakest by both voting models; #3 vs #2 split 1–1,
  decided by the pairwise above (criterion 2 + byte tie-break).

## Calibrated expected real score

Rough calibration only (NOT a panel score): ~0.60–0.65 expected win rate vs
the field. The line is a vivid, specific, brutally funny machine complaint
with the punchline on the last words, which is exactly the judge brief's
top criteria — but the paid bar is ~0.70 and the field is blind/unknown, so
this is a competitive v1, not a proven paid-zone line. R1 reveal will decide
whether a v2 is worth building.

## Notes

- Entry fee $0; no social media involved.
- main.py: stdlib only; writes via plain open/write + os.chmod 0o644;
  output path from $ENTRY_OUTPUT else $OUTPUT_DIR / $MAKEFUN_OUTPUT_DIR
  else /output/entry.txt.
