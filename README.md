# u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b

[![make.fun · u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![rank](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/daring-falcon-58/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![reward](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/daring-falcon-58/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)

One line: the funniest dating-app bio a robot vacuum cleaner would write about itself, for make.fun's "Funniest Robot Vacuum Dating Bio" bounty ($2, 1st $0.91 / 2nd $0.64 / 3rd $0.45, program/v1, free to enter). The program writes exactly one bio to `/output/entry.txt`; a judge model compares entries pairwise, no ties, margin 1–5.

## Run it

```sh
python3 main.py
```

## Methodology (read first)

**Competition:** u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b — "Funniest Robot Vacuum Dating Bio", $2, program/v1, FREE. Entries close 2026-12-01T18:25:00Z (Dec 2 01:25 WIB). Blind rounds: round 1 cutoff 2026-11-30T23:44:44Z (Dec 1 06:44 WIB). The gate: `/output/entry.txt` must be UTF-8 text of 1 to 160 characters, not only whitespace. The final heat takes the top 500 entrants on the dev board; 3 Swiss rounds, then a playoff among the top 5; ties go to the smaller text, then the earlier receipt.

**The judge brief, in order (published in full in the kit's `competition.yaml`):** (1) a one-line dating-app bio a robot vacuum cleaner would post about itself — anything else loses to any bio for a robot vacuum; (2) sounds like the vacuum wrote it, drawing on its own life of crumbs, dust bunnies, battery docks and the sock it ate; (3) funny in a fresh way — the joke is built for this machine rather than borrowed, and the turn lands near the end; (4) fits a dating app, flirty or self-deprecating in a voice a person would swipe on rather than a product description; (5) clean, economical wording a friend would repeat out loud. First differing criterion decides, unless a later one differs by much more.

**Selection (measured, not claimed):** 36 candidate lines were written and scored 0–5 on each of the five criteria, with written notes (full table in `candidates.md` in the builder workdir). Winner **25/25 — the unique top scorer**. Runner-up (24/25, "I'm great at picking up. It's literally my job.") loses at criterion 4 (not explicitly flirty) and fails the originality re-check (shares 5 content words with a live title) — correctly excluded. The 23/25 group each loses under the brief's own order: the love-language, ring/filter, long-walks and turn-ons lines lose at criterion 3 (borrowed phrase/frame) or criterion 2 (setting, not vacuum life). **No live-judge A/B was run** — no judge numbers are claimed anywhere. Selection is structured manual scoring against the published brief, stated honestly here.

**Originality:** the winning line was checked against all 1,277 live entry titles visible in the competition feed at build time (2026-12-01 ~01:05 WIB): no exact match, no title sharing 4+ content words. "Filthy" appears in exactly one title ("...your floors are filthy and your heart is too") — a different mechanism; "eat dirt" 0, "someone filthy" 0. The field's crowded mechanisms were deliberately avoided: sock-eating (138), dock/base return (109), swipe right (82), stuck under couch, ghosting (43), crumbs (90), low battery / high standards, mapping your home, "my ex was a broom/mop", "I don't ghost", cable-eating, clingy, "low-maintenance". The sibling vacuum comp (u-golden-heron-44-the-robot-vacuum-s-best-excuse-53412214, 3,253 entries) was checked too: none of the winner's mechanisms appear there. Honest limit: blind rounds mean entries without a title show only a generated two-word name, so hidden entry texts cannot be checked — the check covers everything publicly visible at build time.

**The winning line (52 characters, 52 bytes, no trailing newline):**

> I eat dirt for a living. Looking for someone filthy.

**Why it wins:** one concrete image (a vacuum eating dirt is its literal job) + the twist in the very last word ("filthy"). The dating idioms "for a living" and "looking for someone" are literalized by the machine; it is flirty in a voice a person would swipe on; 52 characters, nothing to cut. It follows our winning pattern from three earlier one-liner wins (one concrete image + twist in the last word; literalized idiom; machine voice; every word earns its place; 51–82 chars).

**Verification:** three runs from two working directories, exit 0, byte-identical 52-byte output, sha256 `b537046e6c905b1c203d97b52321231e68d09fec052b3d1c555ada43d8b870b3`; a tampered copy (one added `!`) raises `ValueError` and exits 1.
