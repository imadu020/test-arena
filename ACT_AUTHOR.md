# ACT_AUTHOR.md — ACT practice banks (authoring record)

Four original banks in the site's bank JSON format. No build.py changes, no commit.

## Files and counts

| File | Questions | Minutes | Basis for minutes |
|---|---|---|---|
| assets/data/act-english.json | 40 | 28 | Real pace 35 min / 50 Q ≈ 42 s per Q × 40 |
| assets/data/act-math.json | 40 | 44 | Real pace 50 min / 45 Q ≈ 67 s per Q × 40 |
| assets/data/act-reading.json | 35 | 39 | Real pace 40 min / 36 Q ≈ 67 s per Q × 35 |
| assets/data/act-science.json | 35 | 35 | Real pace 40 min / 40 Q = 60 s per Q × 35 |

All banks: `"negative": 0`, 4 options per question, exactly one keyed answer per item.
Every intro honestly states: original questions written to the official ACT blueprint,
static non-adaptive set, and that a raw score cannot be converted to the official
1–36 scale (that requires ACT's own equating across forms).

## Blueprint verification (act.org, checked 8 Dec 2026)

The brief's legacy figures were corrected against ACT's own pages before authoring:
the **Enhanced ACT** (in force for all national/international administrations since
Sep 2025) is English 50 Q / 35 min, **Math 45 Q / 50 min** (not 60), **Reading 36 Q /
40 min** (not 40), Science (now optional, not in the Composite) 40 Q / 40 min, and
**Math now has 4 answer choices** (reduced from 5). Authoring counts (40/40/35/35)
and the four passage types / three Science passage types follow the brief; minutes
were scaled to the verified real per-question pace above.

Sources verified:
- https://site.act.org/find-your-way-forward — ACT's own Enhanced ACT FAQ page:
  per-section question counts, minutes, and reporting-category percentage ranges
  for all four sections.
- https://studentblog.act.org/the-new-act-test — ACT student blog, "The Enhanced
  ACT Explained": "Questions in the math section now have four answer choices
  instead of five."
- https://www.act.org/content/act/en/products-and-services/state-and-district-solutions/act-info-for-examinees.html
  — ACT "Information for Examinees": Math 45 questions / 50 minutes; math section
  now has 4 answer choices instead of 5.

## Counts by topic

### ACT English (40) — 5 short passages × 8
- Conventions of Standard English: 16 (40%; blueprint 38–43%)
- Production of Writing: 15 (37.5%; blueprint 38–43% of scored items — within
  rounding of the range once the real test's 20% unscored field-test items are
  accounted for)
- Knowledge of Language: 9 (22.5%; blueprint 18–23%)

### ACT Math (40)
- Number & Quantity: 4 (10%; blueprint 10–12%)
- Algebra: 8 (20%; blueprint 17–20%)
- Functions: 8 (20%; blueprint 17–20%)
- Geometry: 7 (17.5%; blueprint 17–20%)
- Statistics & Probability: 5 (12.5%; blueprint 12–15%)
- Integrating Essential Skills: 8 (20%; blueprint 20%)
- Preparing for Higher Math subtotal: 32/40 = 80% (blueprint 80%)

### ACT Reading (35) — 4 passages
- Literary narrative ("The Last Ferry," original fiction): 9
- Social science (Millbrook four-day-week study): 9
- Humanities (essay on repair and kintsugi): 9
- Natural science (mycorrhizal networks): 8
- Key Ideas and Details: 18 (51%; blueprint 44–52%)
- Craft and Structure: 10 (29%; blueprint 26–33%)
- Integration of Knowledge and Ideas: 7 (20%; blueprint 19–26%)

### ACT Science (35) — 6 passage sets
- Data Representation: light color & seedlings (6), solubility curves (6),
  boiling point vs. pressure (4) = 16
- Research Summaries: pendulum studies (6), catalase/pH–temperature studies (6) = 12
- Conflicting Viewpoints: Lake Sorrel perch decline, two scientists (7)
- Interpretation of Data: 16 (46%; blueprint 36–47%)
- Scientific Investigation: 7 (20%; blueprint 17–31%)
- Evaluation of Models, Inferences, and Experimental Results: 12 (34%;
  blueprint 22–36%)

## Self-check notes

- **Originality:** every passage, data set, and question was written for these
  banks (invented studies, invented lake/fish data, original fiction). Nothing is
  copied or paraphrased from ACT's published practice items; only the format,
  style, and blueprint were modeled.
- **Math recomputation:** every numerical answer in act-math.json was computed in
  code at authoring time (assert-checked in the generator: equation solutions,
  means/medians, dice-probability enumeration 6/36, percent and interest
  calculations, Pythagorean diagonal, sequence terms, function evaluations).
  After key-balancing, an independent spot-check script re-derived 12 math keys
  and 6 science data keys from the shipped files; all matched.
- **Science data consistency:** all table values were cross-checked in code
  (e.g., KNO3 step increases 19/32/46/59; solubility differences 78 and 191;
  88% of 50 seeds = 44; white-vs-green height difference 10.3 cm). Every science
  answer is derivable solely from the data printed in its passage.
- **Reading/English keys:** each item was written with one defensible key; every
  explanation cites the deciding rule or the exact passage evidence and states
  why the strongest distractor fails. Passage-dependent answers were checked
  against the passage text as written (dates, figures, and sequences are
  internally consistent — e.g., Millbrook output −2% then recovered, turnover
  18% → 11%; pendulum periods 1.00/1.42/2.01/2.46 s).
- **Key balance:** after a seeded option-permutation pass, key positions are
  English 10/10/10/10, Math 10/10/10/10, Reading 9/9/9/8, Science 9/9/9/8 —
  no position above 35% in any bank.
- **Format validation:** a validator confirmed each file has exactly the keys
  {slug, title, intro, minutes, negative, questions}; each question exactly
  {q, options, answer, explain, topic}; 4 unique options per question; answer
  index in range; no duplicate question texts; explanations present throughout.
- **Stimulus convention:** Reading and Science follow the site convention seen in
  sat-reading-writing.json / css-english.json — the full passage (with tables as
  text) is embedded at the start of each question's `q`, followed by the stem.
  English questions embed the relevant passage excerpt plus the stem, matching
  ACT English's passage-based item style.
- **Known limitation:** English Production of Writing is 15/40 = 37.5% vs. the
  blueprint's 38–43% scored-item range — one item inside rounding distance;
  noted here rather than silently padded.
