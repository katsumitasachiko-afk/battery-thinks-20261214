# Research: battery-thinks-20261214

## 1 Requirements + gate

Research performed first on 2026-12-14 using only the supplied brief.txt, competition.json, requirements.json and leaderboard.json; no other repositories were read. The coordinator verified these API snapshots on that date. Bounty: `u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1`, open, published 2026-12-14 00:00 UTC, deadline 2026-12-15 06:00 UTC. Entry is free (entryFeeUsd null), with $2 escrowed and prizes of $1/$0.60/$0.40.

Program/v1 requires a new repository with main.py or main.ts writing UTF-8 `/output/entry.txt`, without network access. The sealed gate requires 1–200 characters and non-whitespace content. Separately, the creative brief requires one sentence of at most 25 words, spoken by a phone battery at 3%. The user's tighter checklist requires 150–196 characters including the newline, one concrete number or named repeated habit, visible action/damage, and a final clause with a concrete consequence. Runtime limits in the snapshot: 1 CPU, 512 MB, 64 PIDs, 60 seconds. The implementation uses Python standard library only.

## 2 RANK: blind field, saturation, inferred winner pattern

There are 1,058 visible rival TITLES, not 1,058 available rival messages. Rival texts, ranks and scores are withheld; leaderboard entries are empty and metrics_withheld is true. No actual winning entry, comparative score, or rank can be established from these files. Even a title resembling a full joke is only title evidence.

Reported title counts include battery 294, charger 77, verdict 60, dying 31, flashlight 27, fridge 25 and video 24. Samples repeatedly use resignation, indoor weather checks, fridge videos, alarms, and train tickets. Literal case-insensitive searches of all supplied submission titles found zero matches for flatpack, wardrobe, tutorial, shelf, deposit, sourdough, onion, checkout, outfit and declutter; fitted matched one title, `Fitted Sheets, Unmade Bed`. These are clues about saturation, not proof of originality or entry coverage.

Inferred winner pattern, based on the published criteria rather than observed winners: a weary first-person battery reports one recognisable ritual whose final physical consequence makes its remaining charge particularly useless. Give the laugh to an image or action; avoid abstract verdicts, lists of bad habits, explanations and stock death/resignation wording.

## 3 RULES: gate, resolution, quota, blind rounds, Force_Last, tie-break

Only valid files reach the judge; invalid files have Valid 0, no rate and no prize. Resolution uses the house judge's recorded pairwise verdicts and fitted win rates, with final verification and copy checks before published resolution and escrow claims. The coordinator handles bundle/check/submission; this build does not commit or submit. Transcripts are required, the repository must be created after opening, and an OSI license is required.

Quota discrepancy: the requested research heading says 5/day, but brief.txt says at most 10 submissions per UTC day, competition.json bundle.submission_rule.max_per_day is 10, and requirements.json quota.max_per_day is 10. Keep 5/day as the conservative user planning cap; do not describe it as the verified platform limit. The API also describes country-tier/reputation caps, refused-attempt accounting and a blind-round exception allowing one accepted entry per round; remaining account quota is not established here.

Eight blind cutoffs: December 14 at 03:45, 07:30, 11:15, 15:00, 18:45 and 22:30 UTC; December 15 at 02:15 and 06:00 UTC. The snapshots report zero judged rounds. During blind mode entries await rounds; live ranks/scores are hidden, and authenticated entrants can see their own round result and limited neighbouring entries. The blind-mode note overrides generic prose about immediate development judgments. The latest judged round supplies the development standings for final selection.

`Force_Last` means the latest received submission before the deadline counts, unless the entrant explicitly selects an earlier finished submission while open. It does not automatically retain the best-scoring attempt. The top 500 development entrants occupy final seats, with qualifying unrated entries and house bots also admitted as described by the rules. Final judging starts afresh: three Swiss rounds, then an all-pairs playoff among the top five eligible entries. Playoff participants rank above non-playoff entrants; final-heat entrants above cut entries. Within those groups the higher fitted rate wins; exact rate ties use playoff head-to-head games, then fewer text bytes, then earlier receipt. Byte-identical entries share a rate, with earlier receipt ahead. Overlapping confidence intervals do not move places.

## 4 Make Fun judging persona + mechanics

The persona is a deadpan comedy editor tired of generic dying-phone jokes. The supplied rules name z-ai/glm-5.3-flash on OpenRouter and describe a recorded superbot call at high reasoning effort with up to 12,100 output tokens; these are published snapshot descriptions, not independently tested model calls. Each pair is judged in both A/B orders with a required winner and margin 1–5. A winning call receives 0.5 + margin/10; its opponent gets the remainder. The two calls are averaged. Verdicts are recorded rather than re-sampled on appeal. Bradley–Terry fitting supplies rates; blind rounds and the final use the competition's prescribed stages.

The five editorial criteria, in order, are premise/voice, laugh, everyday specificity, weary gadget authority, and economy. The scores below are subjective local editorial estimates, NOT house scores or simulated API results. Scale: 1 weak to 5 strong; C1–C5 follow that order. Priority is lexicographic judgment, not a summed score.

## 5 Candidates and selection

Every candidate below is one sentence, 25 words or fewer, 150–196 characters including one final LF. All characters are ASCII, so UTF-8 byte counts equal character counts. Counts use whitespace-separated words; contractions and hyphenated compounds count as single words.

| # | Candidate | Words | Text / file characters | C1 | C2 | C3 | C4 | C5 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | I'm at 3% after seventeen fitted-sheet tutorials, and you've successfully bundled the entire mattress inside something that was supposed to go underneath you. | 23 | 158 / 159 | 5 | 2 | 2 | 4 | 3 |
| 2 | I'm at 3% after twelve sourdough tutorials, and you've successfully adopted another household member that needs feeding while your actual children eat crackers. | 23 | 160 / 161 | 5 | 4 | 4 | 4 | 4 |
| 3 | I'm at 3% after your seventh floating-shelf tutorial, and the security deposit is currently falling off the wall in convenient, individually labelled instalments. | 23 | 162 / 163 | 5 | 4 | 5 | 4 | 4 |
| 4 | I'm at 3% after fourteen haircut tutorials, and you've finally stopped asking whether you could save money by cancelling tomorrow's professional appointment. | 22 | 157 / 158 | 5 | 3 | 4 | 4 | 3 |
| 5 | I'm at 3% after six caramelised-onion tutorials, and the only thing you've successfully reduced this evening is the refundable portion of your security deposit. | 24 | 160 / 161 | 5 | 3 | 4 | 4 | 3 |
| 6 | I'm at 3% after twelve flatpack assembly tutorials, and you've permanently trapped my charging cable behind the wardrobe you just screwed to the wall. | 24 | 150 / 151 | 5 | 5 | 5 | 5 | 5 |
| 7 | I'm at 3% after eleven restaurant-menu downloads, and your anniversary dinner is now whatever the waitress remembers seeing you photograph through the window. | 23 | 158 / 159 | 4 | 2 | 2 | 3 | 3 |
| 8 | I'm at 3% after your ninth outfit-change video, and the taxi driver's increasing financial involvement makes him the evening's most expensive fashion consultant. | 23 | 161 / 162 | 5 | 4 | 4 | 4 | 3 |
| 9 | I'm at 3% after eight self-checkout interventions, and your melting ice cream is now patiently waiting for a supervisor to authorise its transition into milk. | 25 | 158 / 159 | 4 | 4 | 5 | 3 | 4 |
| 10 | I'm at 3% after seventeen decluttering tutorials, and you've finally cleared the kitchen counter by purchasing another storage organiser that requires overnight charging. | 23 | 170 / 171 | 5 | 3 | 4 | 4 | 3 |

Pick ONE winner: candidate 6.

> I'm at 3% after twelve flatpack assembly tutorials, and you've permanently trapped my charging cable behind the wardrobe you just screwed to the wall.

Exact specification: 150 text characters; 151 characters/bytes with the single terminating LF; 24 words; one sentence; UTF-8 ASCII subset. The working number is `twelve`, attached to the repeated viewing habit. `Screwed to the wall` is visible action that makes the trapped charging cable a concrete escalation. No explanation follows the consequence.

Criterion 1 verbatim: "Reads as a brutally honest single-sentence message from a phone battery at 3% charge judging its owner's life choices in one line, and stays in that voice; anything that drifts off that premise loses to any message on the subject."

`I'm at 3%` explicitly establishes the speaker and charge, `twelve flatpack assembly tutorials` identifies the draining choices, and `my charging cable` keeps the consequence personal to the gadget.

Criterion 2 verbatim: "Earns a real laugh on first read from the joke itself, not from shock, meanness or a stock complaint about low battery."

`Permanently trapped my charging cable` followed by `the wardrobe you just screwed to the wall` supplies the physical punchline: repeated instruction-watching produces a finished assembly that blocks the battery's own rescue. This is an editorial rationale, not a claim that laughter or a winning rank has been measured.

Three-word angle saturation check: **flatpack / wardrobe / tutorial** — zero visible title matches for each. Cable/charging is adjacent to the crowded charger category, so the differentiation rests on the wall-fastening consequence, not merely mentioning a charger.

Editorial risks for the leading candidates:

- #6: A cable can eventually be freed by undoing screws, so `permanently` is dry exaggeration; tutorial humour is common even though these titles do not show it. The specific trapped cable supplies the needed physical consequence.
- #3: Strong falling-plaster image, but `security deposit` is a familiar DIY punchline and instalments asks for a money metaphor.
- #2: Familiar sourdough joke, with a children-versus-starter comparison that risks sounding mean; the physical escalation is weaker.
- #8: Relatable taxi-meter consequence, but calling the driver a fashion consultant needs a mapping step and the phrasing is less economical.
- #9: Visible melting and familiar checkout delays, but the checkout does not clearly explain the phone's depletion; milk is colloquial exaggeration rather than the literal result.

The 150-character text floor was satisfied without adding a separate complaint. No rival entry was copied, no external judge was queried, and no outcome is predicted as fact.
