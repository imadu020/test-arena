# VERIFY — ACT English + ACT Reading (blind verification)

**Verifier:** independent blind pass, 8 Dec 2026. **Method:** both banks were stripped to
question + options only by script (`answer`/`explain` never read while solving). English was
solved under standard edited-American-English / ACT conventions (concise correct option wins);
Reading was solved from passage text only, deciding line quoted per item below. Keys were
compared only after all 75 blind answers were fixed. `ACT_AUTHOR.md` was read only after the
comparison. No bank JSON was edited.

## Verdict summary

| Bank | Keys confirmed | Defects | Verdict |
|---|---|---|---|
| act-english.json (40 Q) | **39/40** | **1** (Q38 — ambiguous relocation item, false explanation) | Ship after fixing Q38 |
| act-reading.json (35 Q) | **35/35** | **0 key defects** (1 cosmetic stem imprecision, Q25) | Ship |

---

## ACT English — 39/40 confirmed

Clean items (blind answer = key, hostile re-read found no second defensible answer):
Q1 B (smell … drifts — singular subject), Q2 B (semicolon cures comma splice), Q3 A (Instead —
contrast), Q4 A (Because admission is free — most concise), Q5 A (each vendor … his or her —
traditional ACT agreement; see observation 2), Q6 D (stalls → permanent restaurants supports
"helps small businesses grow"), Q7 A (children's), Q8 C (strangers have become neighbors —
community close), Q9 C (has … grown), Q10 D (Dana directly after introductory phrase),
Q11 D (hives pollinate … — only topical, specific opener), Q12 A (not without its difficulties,
however … winter), Q13 C (essential), Q14 B (delete — off-focus retail price), Q15 D
(inspect / record / harvest — parallel bare infinitives after "how to"), Q16 A (formal tone),
Q17 A (semicolon), Q18 D (its), Q19 B (Fresnel lens 1889 falls between the hand-tending era of
Sentence 1 and the 1931 generator of Sentence 2), Q20 B (group … meets), Q21 C (1906 stated
once), Q22 D (weeks without a visitor — isolation), Q23 B (paired commas around nonrestrictive
which-clause), Q24 A (visible for twenty miles — precise), Q25 C (planted to give students …
where food comes from), Q26 C (Beyond its beauty, … also changes — additive transition),
Q27 D (who — subject pronoun for a person), Q28 D (quickly — adverb), Q29 C (weekly watering
shift … even during exam week — specific support), Q30 B (harvest, gathered in September,
filled forty crates — no dangling modifier, no splice), Q31 B (invigorated), Q32 B (ending
looks backward, does not urge the board to act), Q33 C (paired dashes around the appositive),
Q34 A (began), Q35 C (patiently, explaining the chemistry — clear, straightforward style),
Q36 C (stirs the glaze bucket for a full minute — specific glazing detail), Q37 D
(Neither … nor the kiln **was** — proximity agreement with singular "kiln"), Q39 B (present
mastery connected to her beginnings), Q40 D (She plans to open … — "in the future" is redundant
with "plans").

### Disputed item — full table

| Item | Blind answer | Bank key | Finding |
|---|---|---|---|
| **Eng Q38** (Marta's weekly routine; "Sentence 1 should be placed:") | B — after Sentence 4 | A — after Sentence 3 | **DEFECT: two defensible answers; the item as constructed has no placement of Sentence 1 alone that yields chronological order, and the keyed explanation is false.** Sentences: [1] sells Saturday, [2] mixes glazes Monday, [3] fired Thursday, [4] wedges/throws Tuesday. True order is 2-4-3-1. Moving **only** Sentence 1: after S3 gives Mon–Thu–**Sat–Tue** (sale before throwing — absurd); after S4 gives Mon–Thu–Tue–Sat (Sentence 1 correctly last, though S3/S4 remain swapped — a fault not caused by Sentence 1). The keyed explanation claims "Sentence 1 belongs last — after Sentence 3. Every other placement puts the Saturday sale before steps that must precede it." That is false for option B: placing Sentence 1 after Sentence 4 puts it last, after every step. The key A is defensible only under a "final-paragraph adjacency" reading (in the fully reordered 2-4-3-1 paragraph, S1 follows S3) — but that ordering cannot be reached by moving Sentence 1 alone, so a student applying the standard single-move reading is marked wrong for the most literal correct answer. **Fix:** rewrite so only one sentence is out of place (e.g., renumber so the Tuesday/Thursday pair is already in order and Sentence 1 is the sole displaced sentence, keyed "after Sentence 4"/at the end), or reword the stem to ask for Sentence 1's neighbours in the correctly ordered paragraph. Do not ship as-is. |

### Observations (not counted as defects)

1. **Q38 is the only English key failure.** All 39 other keys survived a hostile re-read,
   including the usual traps (Q37 proximity agreement, Q19 chronology, Q15 parallelism).
2. **Q5 (each vendor … his or her):** keyed to the traditional ACT agreement rule. Singular
   "they" is now widely accepted in edited English, so a modern student may find B defensible
   in the wild — but under ACT's own published conventions the key A is the expected answer.
   Recorded as a style risk, not a defect.

---

## ACT Reading — 35/35 confirmed

Every blind answer matched the key, and every key is supported by the passage text. Deciding
evidence (quoted from the passage embedded in each item):

| Q | Key | Deciding line / basis |
|---|---|---|
| 1 | C | "took the envelope, **unsigned**, and put it back in her bag" after arriving to sign — intention reversed by reconnection |
| 2 | C | "she had not visited in four years, **not since the winter her grandmother's letters had stopped** because her hands could no longer hold a pen" (temporal anchor; no quarrel/sale/fare is mentioned) |
| 3 | C | "'Your gran never missed the first boat of the season'" — a reminder of the grandmother's attachment, spoken to the granddaughter who stayed away |
| 4 | B | "its blue paint **weathered to the color of the sea** in November" — worn by exposure |
| 5 | B | "everything was **as her grandmother had left it** … as if its owner had only stepped out for air" — presence filling the space |
| 6 | B | "the penciled initials M.E. … **Mara's own**, carved the summer she turned nine" — her history inscribed in the building |
| 7 | B | "Mara took the envelope, **unsigned**, and put it back in her bag" |
| 8 | D | "Some decisions … should be made the way her grandmother mended: **slowly, and in full view of the tear**" |
| 9 | A | Third-person narration reporting Mara's thoughts ("she thought"); Abernathy's interiority is never given |
| 10 | B | Whole passage: experiment described, results and limits examined; no universal prescription ("caution against treating Millbrook as a universal recipe") |
| 11 | D | "weekly output **fell by only 2 percent in the first month and had fully recovered by the fourth**" |
| 12 | D | "the plant's turnover rate … **fell from 18 percent a year to 11 percent**" |
| 13 | A | "the fifth day had quietly served as a buffer: … **Friday absorbed the delay**" |
| 14 | D | "buffer" in context = the reserve day that absorbs a breakdown's delay |
| 15 | B | "the same schedule **might fail in a hospital**, where demand arrives unscheduled, or in a small shop where one absence closes the doors" |
| 16 | A | "rest itself can function as a form of compensation — one that, in this case, **cost the company almost nothing in lost production**" |
| 17 | B | "the plant **had to add a second break and rotate** the most physical jobs more often" — adjustments responding to revealed problems |
| 18 | A | recovery "attributed to **fewer errors and less time lost to mid-shift fatigue**" |
| 19 | D | "a thing's value lies not in its perfection but in its continuity"; "skill accumulates in people" — value beyond saving money |
| 20 | A | "The break is **not celebrated**; it is acknowledged, and **the labor of joining is what is honored**" |
| 21 | D | "To fix a bicycle is **to learn how it works** in a way that riding it never teaches" |
| 22 | C | "by the narrow measure of minutes per object, **they are right. But efficiency is not the only measure**" |
| 23 | C | Value lies in "continuity" — the mended object "carries its history in a visible seam," past connected to present |
| 24 | C | "None of this requires **romanticizing the past** … The point is not that our grandparents were nobler" — pre-empts the nostalgia objection |
| 25 | A | "broken things — and **perhaps broken arrangements, broken plans, broken promises**" extends the habit of mind beyond objects (see cosmetic note) |
| 26 | A | Claim → kintsugi/bicycle examples → efficiency objection answered → scope broadened at the end |
| 27 | D | Repair "was often not a choice but a **necessity imposed by poverty**" — conceded complication, argument continues regardless |
| 28 | B | "What is not in dispute is the existence of the networks … **What remains unsettled** … is how much the tree-to-tree traffic matters" |
| 29 | B | Mesh "blocked the fungi but **allowed water and nutrients in the soil to pass**" — isolates the fungal pathway |
| 30 | D | "labeled carbon appeared in the tissues of the partner seedlings that shared the network, **in amounts well above what appeared across the mesh**" |
| 31 | A | "The amounts transferred are also **small compared with what a seedling makes for itself**" |
| 32 | C | Pots are "a poor model of a forest" — inadequate representation of real conditions |
| 33 | A | "The fungus … is **not a charity**: it may move carbon toward whichever tree offers it the best return" — self-interested alternative |
| 34 | C | Final paragraph verbatim: existence/trade "not in dispute"; significance of tree-to-tree traffic "remains unsettled" |
| 35 | C | "the trees **supply sugars made in photosynthesis**, and the fungi … return water and minerals such as phosphorus and nitrogen" (B and D reverse the trade direction) |

**Cosmetic note (not a key defect):** Q25's stem says the "final sentence" extends the
discussion to "broken arrangements, broken plans, broken promises" — that phrase actually sits
in the final paragraph's second-to-last sentence (the final sentence begins "Some of them are
simply waiting…"). The intended answer is unaffected; the stem wording should be corrected to
"final paragraph" in a future pass.

**Hostile checks that failed to break any Reading key:** Q2's keyed option phrases the
letters' stopping as the reason Mara stopped coming; the passage states it temporally ("not
since…"), but no competing option is supported at all, so C stands as the only defensible
answer. Q35's distractors B/D are exact reversals of the trade direction — correctly wrong.
Millbrook figures in the keys (−2% → recovered; 18% → 11%; absences −⅓) all match the passage
verbatim.

---

## ACT_AUTHOR.md — post-comparison check

Read only after key comparison, as required. Assessment of its claims against these findings:

- **Counts/minutes/blueprint tables:** not re-audited here (outside this task's scope), but the
  two banks' question counts (40 / 35) and 4-options-per-item format match the files.
- **Key balance claim** (English 10/10/10/10; Reading 9/9/9/8): **verified true** by direct
  count of the shipped files.
- **"Reading/English keys: each item was written with one defensible key"** — **false for
  English Q38** (two defensible placements; keyed explanation factually wrong about option B,
  see table above). True for the other 74 items in these two banks.
- **"dates, figures, and sequences are internally consistent"** — figures/dates verified
  consistent throughout Reading; the one sequence the claim covers in English (Marta's weekly
  routine, Q38) is precisely where the inconsistency lives: the author's own stated true order
  (Mon 2, Tue 4, Thu 3, Sat 1) cannot be produced by the single relocation the item asks for.
- The author's "Known limitation" (English Production of Writing 37.5% vs 38–43% blueprint
  range) is honestly disclosed and is unrelated to the Q38 defect, which the author record does
  not mention.

## Bottom line

- **ACT Reading: 35/35 keys confirmed, 0 defects — clear to ship** (fix Q25's "final sentence"
  wording when convenient).
- **ACT English: 39/40 keys confirmed, 1 defect — Q38 must be rewritten before shipping**;
  the remaining 39 items are clean.
