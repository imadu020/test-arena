# SAT Reading & Writing — Independent Key Verification (Blind Second Reader)

Bank: `assets/data/sat-reading-writing.json` — 54 questions
Method: bank copied to `/tmp/sat-rw-stripped.json` with `answer` and `explain` stripped; all 54 answered blind from passage + question alone; keys then compared; for every item the strongest WRONG option was actively argued as a hostile reader. Quantitative items recomputed independently. Grammar items checked for (a) only one option being standard written English and (b) the explanation naming the correct rule. No edits made to the bank JSON — report only.

## Per-question verdict table

| Q# | My (blind) answer | Bank key | Match? |
|---|---|---|---|
| 1 | A — striking | A (0) striking | ✅ |
| 2 | B — advocated for | B (1) advocated for | ✅ |
| 3 | C — speculative | C (2) speculative | ✅ |
| 4 | D — serious | D (3) serious | ✅ |
| 5 | B — incremental | B (1) incremental | ✅ |
| 6 | C — produce | C (2) produce | ✅ |
| 7 | A — problem → measure → result | A (0) | ✅ |
| 8 | C — introduce a researcher and her work | C (2) | ✅ |
| 9 | B — specific example illustrating sentence 1 | B (1) | ✅ |
| 10 | D — two explanations, evidence favors one | D (3) | ✅ |
| 11 | B — trial employees reported lower stress | B (1) | ✅ |
| 12 | C — practical limits; commuters keep driving | C (2) | ✅ |
| 13 | A — may create problems if species unsuited | A (0) | ✅ (stem typo — see §2) |
| 14 | D — distinguishes by length and timing | D (3) | ✅ |
| 15 | B — moldable | B (1) | ✅ |
| 16 | C — processing takes place in the arms | C (2) | ✅ |
| 17 | A — lightweight and bends instead of breaking | A (0) | ✅ |
| 18 | B — displaced water sends a wave | B (1) | ✅ |
| 19 | D — nostrils blocked fail / eyes covered normal | D (3) | ✅ |
| 20 | D — "Half the town is celebrating, and half is furious." | D (3) | ✅ |
| 21 | C — between 2020 and 2021 | C (2) | ✅ (recomputed) |
| 22 | A — 2010 | A (0) | ✅ (recomputed) |
| 23 | D — full sunlight taller than partial or full shade | D (3) | ✅ (recomputed) |
| 24 | B — attention on books, not herself | B (1) | ✅ |
| 25 | C — close its leaf pores at midday | C (2) | ✅ |
| 26 | A — broadcasts reviving interest in Quechua | A (0) | ✅ |
| 27 | D — stays visible in fog | D (3) | ✅ |
| 28 | C — declined at same rate where X banned | C (2) | ✅ |
| 29 | B — respond to how dish is developing | B (1) | ✅ |
| 30 | A — attracts | A (0) | ✅ |
| 31 | B — items: a notebook, | B (1) | ✅ |
| 32 | C — is | C (2) | ✅ |
| 33 | C — me | C (2) | ✅ |
| 34 | D — had waited | D (3) | ✅ (explanation nuance — see §2) |
| 35 | B — we were greeted by the smell of spices | B (1) | ✅ |
| 36 | A — its | A (0) | ✅ |
| 37 | D — university, will lead | D (3) | ✅ |
| 38 | C — consistency | C (2) | ✅ |
| 39 | A — long; however, | A (0) | ✅ |
| 40 | B — had chosen | B (1) | ✅ |
| 41 | D — has | D (3) | ✅ |
| 42 | B — were | B (1) | ✅ |
| 43 | A — the spiderweb glistened in the light | A (0) | ✅ |
| 44 | A — However, | A (0) | ✅ |
| 45 | B — In addition, | B (1) | ✅ |
| 46 | C — Despite | C (2) | ✅ |
| 47 | D — Consequently | D (3) | ✅ |
| 48 | B — For instance, | B (1) | ✅ |
| 49 | C — 1,400 species, 38 previously unknown | C (2) | ✅ |
| 50 | A — lagoon at Seabrook generating for ~15,000 homes | A (0) | ✅ |
| 51 | D — Whereas terraced… / sprinkler… | D (3) | ✅ |
| 52 | D — dams slowed flow, reducing downstream flooding | D (3) | ✅ |
| 53 | A — Eventually, | A (0) | ✅ |
| 54 | C — Maple Street garden supplies 60 families | C (2) | ✅ |

**Score: 54/54 blind/key matches. Zero key discrepancies. Zero items with a second defensible answer.**

## §1 — Hostile challenges: strongest wrong option argued, and why it fails

Every item was challenged. The challenges with any surface plausibility are documented in full; the rest failed trivially (noted in one line).

- **Q1 (arresting → striking).** Challenge: "halting" — the orchid makes visitors stop "mid-step." Fails: "halting" describes faltering *movement*; the blank modifies a *sight* ("an arresting sight"). A sight cannot halt; it can strike/seize attention. Unique.
- **Q4 (grave → serious).** Challenge: "somber" — *grave* can mean solemn. Fails: the text grounds the word in stakes ("risk a structural failure that could flood the valley"), not mood. A *decision* is grave = weighty/consequential = "serious"; "somber" describes demeanour/atmosphere. Unique.
- **Q10 (frog structure → D).** Challenge: A ("controversy… declares it unresolved"). Fails: the text never declares anything unresolved; the reserve evidence ("declines inside protected reserves, where wetlands remain intact") actively undermines the habitat explanation, i.e. favors the fungus explanation. D is the only structure that accounts for the final sentence. Unique.
- **Q19 (frog smell vs sight → D).** Challenge: A (more insects caught at night) could hint at non-visual hunting. Fails: night success is confounded (prey activity, hearing) and never isolates smell against sight. Only D manipulates the two senses independently (nostrils blocked → fail; eyes covered → normal). Unique.
- **Q20 (divided town quotation → D).** Challenge: A or B each voice one side, so either "illustrates" division in context. Fails under SAT quotation-item convention: the quotation itself must illustrate the claim. Only D states the split itself ("Half… celebrating, and half is furious"); A/B alone state a position, not a division. Unique.
- **Q34 (had waited → D).** Challenge: A "waited" — a competent speaker might write "By the time the train pulled in, the passengers waited for more than an hour." Fails as Standard English for this construction: "by the time + past event" with a duration reaching back from that event requires the past perfect ("had waited" / "had been waiting"); simple past locates the waiting *at* the reference time and breaks the sequence. Under SAT conventions — the standard this bank explicitly tests — D is the only defensible answer. Not defective. (Explanation wording nuance in §2.)
- **Q36 (its → A).** Challenge: C "their" — British-style plural agreement for a collective noun ("the orchestra announced their programme") is attested. Fails: the bank tests US Standard English Conventions (digital SAT), where "orchestra" acting as a unit takes singular "its," and the singular framing ("announced ___ program… on Monday") treats it as one body. SAT-unique. Not defective.
- **Q49 (Nair scale → C).** Challenge: A (guide "used by forest departments in three states") also conveys scale — of adoption. Fails the stated goal, which is scale of *contribution to science*: only C quantifies the scientific output itself ("1,400 plant species, 38 of them previously unknown to science"). D (22 years) conveys duration only. "Most effectively" is satisfied by C alone. Unique.
- **Q51 (farming contrast → D).** Challenge: B ("Terraced plots require little irrigation water, and sprinkler fields require very little manual labor") juxtaposes the two methods. Fails as a *contrast*: B gives each method a *different* single dimension and never opposes them on the same axis — a reader cannot tell which method uses more water or more labor overall. Only D opposes both methods on both dimensions under "Whereas." A contrasts only plot shape; C states a similarity. Unique.
- **Q52 (beaver community benefit → D).** Challenge: A (wetlands support frogs/dragonflies) is a benefit of reintroduction. Fails the goal's qualifier "for nearby communities": A benefits wildlife; only D names a community benefit (reduced "downstream flooding that once threatened nearby communities"). Unique.
- **All remaining items (Q2, 3, 5–9, 11, 12, 14–18, 21–33, 35, 37–48, 50, 53, 54):** strongest wrong option fails on direct textual evidence, idiom, or a single named convention (subject–verb agreement with intervening phrases Q30/32/41; colon-after-independent-clause Q31; object pronoun Q33; dangling modifier Q35/43; possessive vs contraction Q36; closing comma of an appositive Q37; noun parallelism Q38; semicolon + comma around conjunctive adverb Q39; counterfactual past perfect Q40; proximity agreement with "neither…nor" Q42; transition logic Q44–48/53; synthesis goals Q50/54). No second option survives a competent-reader defence.

## §2 — Non-key defects / editorial notes (do NOT block the key verdict)

1. **Q13 stem typo (editorial, fix recommended):** the stem reads "the approach **advocate** in Text 1" — missing the final *-d* ("advocated"). In a bank that itself tests Standard English Conventions this ungrammatical stem should be corrected. It does not create a second defensible answer: key A remains uniquely correct.
2. **Q34 explanation overstatement (minor):** the explanation says simple past "waited" "would wrongly place the waiting at the same time as the arrival." The key and the rule (past perfect for the earlier of two past actions with "by the time") are correct for SAT; the semantic gloss is slightly loose — the real defect of "waited" is failure to mark anteriority over the stated duration, not literal simultaneity. Recommend a one-line wording tidy; key unaffected.
3. **Q31 explanation phrasing (minor):** "a comma alone is too weak to set off the list formally" is informal wording for the correct rule (a colon follows a complete independent clause to introduce a list; a comma cannot do this job here). Rule and key correct; wording could be tightened.

No wrong-rule explanations were found. In particular: Q39 correctly requires semicolon before + comma after "however" joining two independent clauses; Q40 correctly requires past perfect in the if-clause of a past counterfactual ("would have reached"); Q42 correctly applies nearer-subject agreement ("players" → "were"); Q37 correctly requires the closing comma of the nonrestrictive appositive.

## §3 — Quantitative-evidence audit (recomputed)

- **Q21 (museum table):** 2019→2020 = 9,800 − 12,400 = **−2,600** (a decrease); 2020→2021 = 15,300 − 9,800 = **+5,500**; 2021→2022 = 18,100 − 15,300 = **+2,800**. Largest increase = 2020→2021 = key C ✅. Distractor D (2019→2021) is correctly excluded — not consecutive years, and its net change (+2,900) is smaller anyway.
- **Q22 (bicycle series):** 4% (2000), 7% (2005), **11% (2010)** — first value exceeding 10%; 2015 is exactly 10% (does not "exceed"); 2020 (16%) is later. Key A (2010) ✅.
- **Q23 (seedlings):** full sunlight 18 cm > partial shade 11 cm > full shade 6 cm — data run in exactly the hypothesised direction; only key D reports it correctly ✅.

## §4 — Explanation audit

All 54 explanations were read against their items. Each identifies the decisive evidence or rule and lands on the keyed answer: vocabulary items quote the disambiguating context (Q1, 2, 4, 6, 15); structure/purpose items map each text segment (Q7, 10); cross-text items quote the shared/conceded point (Q11–14); evidence items name why the key isolates/supports/undermines the claim and why rivals do not (Q19, 28); conventions items name the governing rule (agreement, colon, case, tense sequence, modifier attachment, parallelism, punctuation of "however," counterfactual form, proximity agreement); transition items name the logical relation (contrast/addition/concession/consequence/example/time); synthesis items tie the keyed choice to the stated goal and state why each rival misses that goal. Exceptions are only the two minor wording notes in §2 (Q31, Q34) — neither misstates the rule in a way that would mis-teach the key, and neither changes any answer.

## Final verdict

VERIFIED 54/54 — all 54 keys are the uniquely defensible answer; explanations audit passed with two minor wording notes (Q31, Q34) and one stem typo to fix editorially (Q13: "advocate" → "advocated"). No bank-JSON key changes required.
