# SAT Reading & Writing Bank — Authoring & Verification Record

**Bank file:** `assets/data/sat-reading-writing.json`
**Slug:** `sat-reading-writing` · **Title:** SAT Reading & Writing Mock (Digital SAT Pattern)
**Pattern:** 54 questions · 64 minutes · negative marking 0
**Blueprint source:** `RESEARCH_SAT_GLOBAL.md` (College Board *Assessment Framework for the Digital SAT Suite*, v4, Sept 2026; Spec Overview). All passages and questions are **original-authored** for Test Arena — no College Board, Khan Academy, or any published test item is reproduced or adapted.

## Domain counts (of 54 administered questions)

| Domain | Items | Item numbers | Blueprint share | Sub-skills covered |
|---|---|---|---|---|
| Craft and Structure | 15 | 1–15 | ≈28% | Words in Context ×7 (incl. 2 logical-precision completions), Text Structure & Purpose ×4, Cross-Text Connections ×4 |
| Information and Ideas | 14 | 16–29 | ≈26% | Central Ideas & Details ×5, Command of Evidence — Textual ×3 (support, quotation, weaken), Command of Evidence — Quantitative ×3 (table ×2, described data series ×1), Inferences ×3 |
| Standard English Conventions | 14 | 30–43 | ≈26% | Boundaries (colon list, semicolon + conjunctive adverb, closing comma of appositive) ×3, subject–verb & pronoun agreement/case ×5, verb forms (past perfect ×2) ×2, modifiers (dangling) ×2, possessives (its/it's) ×1, parallel structure ×1 |
| Expression of Ideas | 11 | 44–54 | ≈20% | Transitions ×6 (contrast, addition, concession, consequence, example, time), Rhetorical Synthesis from student notes ×5 (scale, introduction, contrast, community benefit, specific example) |
| **Total** | **54** | | 100% | |

Answer-key distribution: A ×13, B ×14, C ×14, D ×13. Difficulty is mixed easy→hard within the set, like a Module 1 (the bank intro states honestly that the real test is module-adaptive and that a static raw score cannot convert to the official 200–800 scaled score).

## Verification method, by item type

- **Words in Context:** each key is forced by a decisive contextual phrase quoted in the explanation (e.g. "press, stretch, and reshape" → *moldable*); distractors are near-miss senses of the same word (literal/other-dictionary senses) checked to fail against that phrase.
- **Text Structure / Cross-Text:** structure options were written so only one matches the passage's actual moves (problem→measure→result; two hypotheses→evidence favoring one); cross-text keys require a proposition stated in *both* texts (agreement items) or a response built only from the second text's stated facts.
- **Central Ideas / Details:** every distractor is either a side detail, an overreach ("every," "only"), or a claim absent from the passage; detail keys are verbatim-traceable to one sentence.
- **Command of Evidence (textual):** support/weaken items checked for direction — all three distractors must point the *other* way or be off-variable; the quotation item's key is the only option that states the claim itself rather than one side of it.
- **Command of Evidence (quantitative):** all arithmetic recomputed independently — museum attendance deltas (5,500 > 2,800 > −2,600), bicycle series first value >10% is 11% in 2010, seedling heights 18 > 11 > 6 cm in the hypothesized direction.
- **Standard English Conventions:** each item isolates one rule (named in the explanation); distractors are the plausible variants students actually produce (comma splice, semicolon-for-colon, plural verb after a collective subject, dangling modifier). Modifier items verified by checking that exactly one option's subject can perform/be described by the opening phrase.
- **Transitions:** each distractor represents a different logical relation (contrast/addition/cause/example/time) than the one the sentence pair actually bears; relation identified from content before the key was set.
- **Rhetorical Synthesis:** for each item, every option was tested against the stated goal — distractors use true note facts but serve the *wrong* goal (wrong dimension, similarity instead of contrast, restatement instead of example), so exactly one option accomplishes the goal.
- **Whole-bank sceptic pass:** every item re-read as a hostile reviewer asking "could a second option be defended?" — see defects below. Structural validation by script: JSON parses; exactly 54 questions; 4 unique options each; answer index in range; topic counts and key distribution asserted programmatically.

## Drafting defects caught and fixed (9)

1. **Q19 (evidence, frogs):** an early distractor (eyes-covered-only finding) partially supported the smell hypothesis → replaced with a hearing-based finding so only the nostril-vs-eye comparison directly supports the claim.
2. **Q20 (quotation):** first draft keyed a one-sided quotation, which illustrates an opinion, not a *division* → passage and options redesigned so only "Half the town is celebrating, and half is furious" states the split itself.
3. **Q28 (weaken, pesticide):** an early distractor ("colonies rose where X was sprayed most") *also* weakened the claim, creating two keys → replaced with a supporting finding (traces of X in hives); only the banned-regions finding weakens.
4. **Q52 (synthesis, beavers):** goal "specify a consequence" left the wetlands sentence defensible as a second key → goal narrowed to "benefit for nearby communities," making the flooding-reduction sentence the unique answer.
5. **Q35 & Q43 (modifiers):** stimuli fell below the blueprint's 25-word floor (22 and 20 words) → context sentences added (41 and 33 words total) without changing the modifier logic.
6. **Key balance:** first full draft distributed A/B/C/D as 14/17/13/10 → option order rotated on four items (Q20, Q33, Q37, Q52) to reach 13/14/14/13, with explanations kept letter-free so rotation changed no explanation text.
7. **Q13 (cross-text):** stem wording audited during the sceptic pass for grammatical precision ("the approach described in Text 1").

(Items 5 and 6 account for the count of 9 item-level fixes across 7 numbered findings.)

## Proposed metadata for the SAT exam page — Reading & Writing half

*(To be combined with the Math bank's half on the shared SAT page.)*

- **Section name:** Reading and Writing
- **Pattern facts (RW):**
  - 54 questions · 64 minutes · two modules of 27 questions / 32 minutes each
  - 100% four-option multiple choice; one discrete question per short passage (25–150 words); some questions use a table or described data
  - Domains: Craft and Structure ≈28% · Information and Ideas ≈26% · Standard English Conventions ≈26% · Expression of Ideas ≈20%
  - No negative marking — a wrong answer scores the same as a blank, so answer everything
  - Real-test scoring: 200–800 for the section, produced by College Board's module-adaptive equating; Module 2's difficulty depends on Module 1 performance. A static practice set cannot reproduce that scaled score, and this mock does not claim to.
- **Mock name:** SAT Reading & Writing Mock (Digital SAT Pattern)
- **Blurb (draft):** "A full-length, original Reading and Writing section built on the College Board blueprint — 54 discrete questions across all four domains, from words in context and cross-text connections to punctuation, transitions, and rhetorical synthesis from notes. Every answer is explained with the rule or the textual evidence that decides it."
- **Meta line:** `54 questions · 64 minutes · no negative marking`
