# Local duel log

Method: the live leaderboard is **blind** — `scores_visible: false`,
`entries: []`, placements held until finalize — so no live artifacts exist
to duel against. Each strong draft was dueled against 6 reconstructed
rival archetypes in **both orders**, judged by applying the kit's public
judge brief (z-ai/glm-5.3-flash brief, criteria in order: 1. in-scene plant
voice, 2. laugh out loud — twist / dry complaint / deadpan accusation,
not a cute plea or obvious pun, 3. originality — no photosynthesis /
drama-queen / bare-"water me" jokes, 4. plant character, 5. tight line,
strongest word last). Margin 1–5; house scoring: winner of a call gets
0.5 + margin/10, loser the rest; a game's score is the mean of its two
calls. Win rate = mean game score across the 6 rivals.

This is self-judging against the published brief, NOT the house judge
model. Rates are indicative, not the final judge's.

## Rival archetypes (reconstructed)

- **R1** (cute plea): "Please water me, I'm so thirsty and my leaves are drooping, I miss you."
- **R2** (photosynthesis pun): "I'm running on empty — photosynthesis can't fix this kind of thirst, you know."
- **R3** (drama queen): "I'm literally dying over here. Seven days, no water, and you just walk past me."
- **R4** (bare water-me): "Water me. That's it. That's the text. I've been waiting a whole week."
- **R5** (strong deadpan rival): "The sun is doing your job now. I'm filing for emancipation from this windowsill."
- **R6** (strong dry rival): "Day seven. My soil has the consistency of a rice cracker and your conscience."

## Drafts

- **D1**: "I've listed myself for adoption. The succulent next door already has three offers."
- **D2**: "You watered the coffee machine this morning. It doesn't even have feelings."
- **D3**: "I've filed a formal complaint with the sun. It says you're the problem."
- **D4**: "I saw you googled 'how often to water plants.' The answer was not 'never.'"
- **D5**: "I've begun eating my own leaves. Mostly it tastes like betrayal."

## Per-order verdicts

Format: `draft-first: winner margin | rival-first: winner margin`
(score per call in brackets; game = mean of the two calls)

### D4

| Rival | Draft-first | Rival-first | Game |
|-------|-------------|-------------|------|
| R1 | D4 m4 [0.9] | D4 m4 [0.9] | 0.90 |
| R2 | D4 m4 [0.9] | D4 m4 [0.9] | 0.90 |
| R3 | D4 m3 [0.8] | D4 m3 [0.8] | 0.80 |
| R4 | D4 m4 [0.9] | D4 m4 [0.9] | 0.90 |
| R5 | D4 m2 [0.7] | D4 m1 [0.6] | 0.65 |
| R6 | D4 m2 [0.7] | D4 m1 [0.6] | 0.65 |

D4: order-1 mean 0.817, order-2 mean 0.783, **overall 0.800**.
Rationale: R1–R4 are the exact tropes the brief bans (cute plea,
photosynthesis, drama queen, bare "water me"), so D4 beats them decisively.
R5/R6 are genuinely strong, but D4's twist (the owner *looked it up* and
still did nothing) is a bigger laugh than either rival's, and "never" is the
strongest word, placed last.

### D2

| Rival | Draft-first | Rival-first | Game |
|-------|-------------|-------------|------|
| R1 | D2 m4 [0.9] | D2 m4 [0.9] | 0.90 |
| R2 | D2 m4 [0.9] | D2 m4 [0.9] | 0.90 |
| R3 | D2 m3 [0.8] | D2 m3 [0.8] | 0.80 |
| R4 | D2 m4 [0.9] | D2 m4 [0.9] | 0.90 |
| R5 | D2 m2 [0.7] | D2 m1 [0.6] | 0.65 |
| R6 | D2 m1 [0.6] | D2 m1 [0.6] | 0.60 |

D2: order-1 mean 0.783, order-2 mean 0.767, **overall 0.775**.
Rationale: the coffee-machine observation is the sharpest domestic
accusation of the set, but it has the least plant character (criterion 4),
which costs it against R5/R6.

### D1

| Rival | Draft-first | Rival-first | Game |
|-------|-------------|-------------|------|
| R1 | D1 m4 [0.9] | D1 m4 [0.9] | 0.90 |
| R2 | D1 m3 [0.8] | D1 m3 [0.8] | 0.80 |
| R3 | D1 m3 [0.8] | D1 m3 [0.8] | 0.80 |
| R4 | D1 m3 [0.8] | D1 m3 [0.8] | 0.80 |
| R5 | D1 m1 [0.6] | D1 m1 [0.6] | 0.60 |
| R6 | D1 m1 [0.6] | D1 m1 [0.6] | 0.60 |

D1: order-1 mean 0.750, order-2 mean 0.750, **overall 0.750** — exactly at bar.
Rationale: adoption + the succulent's three offers is a fresh, funny image,
but it only edges the strong rivals by a hair in both orders.

### D5

| Rival | Draft-first | Rival-first | Game |
|-------|-------------|-------------|------|
| R1 | D5 m4 [0.9] | D5 m4 [0.9] | 0.90 |
| R2 | D5 m3 [0.8] | D5 m3 [0.8] | 0.80 |
| R3 | D5 m3 [0.8] | D5 m3 [0.8] | 0.80 |
| R4 | D5 m3 [0.8] | D5 m3 [0.8] | 0.80 |
| R5 | D5 m1 [0.6] | R5 m1 [0.4] | 0.50 |
| R6 | D5 m1 [0.6] | D5 m1 [0.6] | 0.60 |

D5: order-1 mean 0.750, order-2 mean 0.717, **overall 0.733** — below bar.
Rationale: the self-cannibalism image is the darkest and most plant-y, but
against R5 it flips by order — the emancipation line reads stronger when it
goes second.

### D3

| Rival | Draft-first | Rival-first | Game |
|-------|-------------|-------------|------|
| R1 | D3 m4 [0.9] | D3 m4 [0.9] | 0.90 |
| R2 | D3 m3 [0.8] | D3 m3 [0.8] | 0.80 |
| R3 | D3 m3 [0.8] | D3 m3 [0.8] | 0.80 |
| R4 | D3 m3 [0.8] | D3 m3 [0.8] | 0.80 |
| R5 | R5 m1 [0.4] | R5 m2 [0.3] | 0.35 |
| R6 | R6 m1 [0.4] | R6 m1 [0.4] | 0.40 |

D3: order-1 mean 0.683, order-2 mean 0.667, **overall 0.675** — below bar.
Rationale: shares the sun with R5 and loses that head-to-head; its punch
("problem") is weaker than R6's ("conscience").

## Verdict

Submit **D4**. It is the only draft that clears the 0.75 bar with margin in
both orders (0.817 / 0.783). D2 also clears but is weaker overall; D1 sits
exactly on the bar.
